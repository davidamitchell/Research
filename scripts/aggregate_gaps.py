"""Gap registry generator (W-0040).

Reads the ``gaps:`` frontmatter list from every item in Research/completed/
and writes state/gap_registry.json. Each key is a normalised gap string; each
value records the first wording seen, the slugs of the items that raised it,
the number of those items, and whether the gap should be promoted to a new
backlog item.

Two gap strings count as the same gap when they are equal after lowercasing,
removing punctuation and collapsing whitespace. A gap is promoted when
PROMOTE_THRESHOLD or more completed items raise it. Entries that are not
strings are skipped. The output is git-ignored: regenerate it before reading.

Usage:
    python scripts/aggregate_gaps.py [--root /path/to/repo]
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

import yaml

PROMOTE_THRESHOLD = 3

_FM_RE = re.compile(r"^---\n(.*?)\n---", re.DOTALL)
_PUNCT_RE = re.compile(r"[^\w\s]")
_SPACE_RE = re.compile(r"\s+")


def normalise_gap(text: str) -> str:
    """Return the comparison key for a gap string."""
    return _SPACE_RE.sub(" ", _PUNCT_RE.sub("", text.lower())).strip()


def _read_gaps(path: Path) -> list[str]:
    match = _FM_RE.match(path.read_text(encoding="utf-8"))
    if not match:
        return []
    try:
        meta = yaml.safe_load(match.group(1)) or {}
    except yaml.YAMLError as exc:
        print(f"warning: skipped {path.name}: frontmatter does not parse ({exc})", file=sys.stderr)
        return []
    gaps = meta.get("gaps") if isinstance(meta, dict) else None
    if isinstance(gaps, str):
        gaps = [gaps]
    if not isinstance(gaps, list):
        return []
    return [g.strip() for g in gaps if isinstance(g, str) and g.strip()]


def build_gap_registry(root: Path) -> dict[str, dict[str, Any]]:
    """Build the registry from Research/completed/ under ``root``."""
    registry: dict[str, dict[str, Any]] = {}
    for path in sorted((root / "Research" / "completed").glob("*.md")):
        slug = path.stem
        for gap in _read_gaps(path):
            key = normalise_gap(gap)
            if not key:
                continue
            entry = registry.setdefault(key, {"text": gap, "items": []})
            if slug not in entry["items"]:
                entry["items"].append(slug)
    for entry in registry.values():
        entry["count"] = len(entry["items"])
        entry["promote"] = entry["count"] >= PROMOTE_THRESHOLD
    return dict(sorted(registry.items()))


def write_gap_registry(root: Path) -> Path:
    """Write state/gap_registry.json under ``root`` and return its path."""
    out = root / "state" / "gap_registry.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    registry = build_gap_registry(root)
    out.write_text(json.dumps(registry, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return out


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--root", type=Path, default=Path(__file__).parent.parent)
    args = parser.parse_args()
    out = write_gap_registry(args.root)
    print(f"Wrote {out}")


if __name__ == "__main__":
    main()
