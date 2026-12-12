"""Tests for scripts/similarity_report.py (W-0064)."""

from __future__ import annotations

import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).parent.parent / "scripts"
sys.path.insert(0, str(SCRIPT_DIR))

from similarity_report import (  # noqa: E402
    THRESHOLD,
    extract_findings,
    find_near_duplicates,
    render_report,
)


def _item(findings: str) -> str:
    return f"---\ntitle: x\n---\n\n# X\n\n## Findings\n\n{findings}\n\n## Sources\n\n- a\n"


def test_threshold_is_point_eight_five() -> None:
    assert THRESHOLD == 0.85


def test_extract_findings_stops_at_next_h2() -> None:
    assert extract_findings(_item("alpha beta")).strip() == "alpha beta"
    assert extract_findings("---\n---\n# X\n\nno findings\n") == ""


def test_identical_findings_are_flagged() -> None:
    text = "agents coordinate through shared memory and explicit contracts"
    docs = {
        "a": text,
        "b": text,
        "c": "tax policy in small island economies differs from continental norms",
        "d": "graph layouts stabilise with inverse rest length scaling",
    }
    pairs = find_near_duplicates(docs)
    assert [(p[0], p[1]) for p in pairs] == [("a", "b")]
    assert pairs[0][2] >= 0.99


def test_different_findings_are_not_flagged() -> None:
    docs = {
        "a": "agents coordinate through shared memory",
        "b": "tax policy in island economies",
        "c": "graph layouts and rest length scaling",
    }
    assert find_near_duplicates(docs) == []


def test_empty_findings_are_skipped() -> None:
    assert find_near_duplicates({"a": "", "b": ""}) == []


def test_render_report_lists_pairs() -> None:
    md = render_report([("a", "b", 0.91)], total=10)
    assert "| a | b | 0.91 |" in md
    assert "10 items" in md


def test_template_skill_output_note_is_a_comment() -> None:
    """The template's instruction note must not survive as visible text (W-0064)."""
    template = (Path(__file__).parent.parent / "Research" / "_template.md").read_text(
        encoding="utf-8"
    )
    assert "*(Full output from running the research skill" not in template
    assert "<!-- Full output from running the research skill" in template
