"""Tests for scripts/aggregate_gaps.py and the gaps: field (W-0040)."""

from __future__ import annotations

import json
import sys
import textwrap
from pathlib import Path

SCRIPT_DIR = Path(__file__).parent.parent / "scripts"
sys.path.insert(0, str(SCRIPT_DIR))

from aggregate_gaps import (  # noqa: E402
    PROMOTE_THRESHOLD,
    build_gap_registry,
    normalise_gap,
    write_gap_registry,
)

REPO_ROOT = Path(__file__).parent.parent


def _completed(root: Path, slug: str, frontmatter: str) -> None:
    folder = root / "Research" / "completed"
    folder.mkdir(parents=True, exist_ok=True)
    fm = textwrap.dedent(frontmatter).strip()
    (folder / f"{slug}.md").write_text(f"---\n{fm}\n---\n\n# Test\n", encoding="utf-8")


def test_template_has_gaps_field_defaulting_to_empty_list() -> None:
    text = (REPO_ROOT / "Research" / "_template.md").read_text(encoding="utf-8")
    frontmatter = text.split("---", 2)[1]
    assert any(line.startswith("gaps: []") for line in frontmatter.splitlines())


def test_normalise_gap_ignores_case_punctuation_and_spacing() -> None:
    assert normalise_gap("  How do agents  share Memory? ") == normalise_gap(
        "how do agents share memory"
    )


def test_registry_maps_gap_to_slugs_and_count(tmp_path: Path) -> None:
    _completed(tmp_path, "a", 'gaps: ["How do agents share memory?"]')
    _completed(tmp_path, "b", "gaps:\n  - how do agents share memory")
    _completed(tmp_path, "c", 'gaps: ["Something else"]')
    registry = build_gap_registry(tmp_path)
    entry = registry["how do agents share memory"]
    assert entry["items"] == ["a", "b"]
    assert entry["count"] == 2
    assert entry["text"] == "How do agents share memory?"
    assert entry["promote"] is False
    assert registry["something else"]["items"] == ["c"]


def test_promote_flag_at_threshold(tmp_path: Path) -> None:
    assert PROMOTE_THRESHOLD == 3
    for slug in ("a", "b", "c"):
        _completed(tmp_path, slug, 'gaps: ["Open question"]')
    _completed(tmp_path, "d", 'gaps: ["Rare question"]')
    registry = build_gap_registry(tmp_path)
    assert registry["open question"]["promote"] is True
    assert registry["rare question"]["promote"] is False


def test_items_without_gaps_or_with_empty_gaps_are_ignored(tmp_path: Path) -> None:
    _completed(tmp_path, "a", 'title: "No gaps field"')
    _completed(tmp_path, "b", "gaps: []")
    assert build_gap_registry(tmp_path) == {}


def test_one_item_repeating_a_gap_counts_once(tmp_path: Path) -> None:
    _completed(tmp_path, "a", 'gaps: ["Open question", "open question."]')
    assert build_gap_registry(tmp_path)["open question"]["count"] == 1


def test_written_registry_schema(tmp_path: Path) -> None:
    _completed(tmp_path, "a", 'gaps: ["Open question"]')
    out = write_gap_registry(tmp_path)
    assert out == tmp_path / "state" / "gap_registry.json"
    data = json.loads(out.read_text(encoding="utf-8"))
    assert data == {
        "open question": {
            "text": "Open question",
            "items": ["a"],
            "count": 1,
            "promote": False,
        }
    }
