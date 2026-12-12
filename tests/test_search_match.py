"""One search scorer for every search surface (W-0083, W-0084)."""

from __future__ import annotations

import json
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).parent.parent
SEARCH_SRC = REPO_ROOT / "scripts" / "search" / "src"
MATCH_JS = SEARCH_SRC / "search-match.js"
sys.path.insert(0, str(REPO_ROOT / "scripts"))

from build_site import BROWSE_JS, render_card  # noqa: E402


def _score(query: str, text: str) -> int:
    script = (
        f"import {{ scoreSearchMatch }} from {json.dumps(MATCH_JS.as_uri())};"
        f"console.log(scoreSearchMatch({json.dumps(query)}, {json.dumps(text)}));"
    )
    out = subprocess.run(
        ["node", "--input-type=module", "-e", script],
        capture_output=True,
        text=True,
        check=True,
    )
    return int(out.stdout.strip())


needs_node = pytest.mark.skipif(shutil.which("node") is None, reason="node not installed")


def test_runtime_imports_shared_matcher_and_defines_none() -> None:
    runtime = (SEARCH_SRC / "search-runtime.js").read_text(encoding="utf-8")
    assert "from './search-match.js'" in runtime
    assert "function scoreSearchMatch(" not in runtime


def test_browse_js_inlines_the_shared_matcher() -> None:
    body = MATCH_JS.read_text(encoding="utf-8").replace("export ", "")
    assert body in BROWSE_JS
    assert "export " not in BROWSE_JS


def test_runtime_and_browse_search_the_full_title() -> None:
    runtime = (SEARCH_SRC / "search-runtime.js").read_text(encoding="utf-8")
    assert "item.full_title" in runtime
    item = {
        "title": "A long full title about retrieval augmented generation",
        "display_title": "A long full title",
        "question_excerpt": "q",
        "question": "q",
        "tags": [],
        "added_str": "2026-01-01",
        "excerpt": "",
        "slug": "a",
        "themes": [],
    }
    try:
        html = render_card(item)
    except KeyError as exc:  # fixture missing a field the card needs
        pytest.fail(f"card fixture missing {exc}")
    assert 'data-title="a long full title about retrieval augmented generation"' in html


def test_browse_sorts_cards_by_score() -> None:
    assert ".sort(" in BROWSE_JS and "appendChild" in BROWSE_JS


@needs_node
def test_phrase_bonus() -> None:
    assert _score("vector search", "fast vector search engines") >= 80


@needs_node
@pytest.mark.parametrize("alias", ["llm", "rag", "iam", "apm", "itsm", "ai"])
def test_acronym_aliases(alias: str) -> None:
    expansions = {
        "llm": "large language model",
        "rag": "retrieval augmented generation",
        "iam": "identity and access management",
        "apm": "application performance monitoring",
        "itsm": "it service management",
        "ai": "artificial intelligence",
    }
    assert _score(alias, f"notes on {expansions[alias]} today") > 0


@needs_node
def test_stem_forms_include_ing_and_ed() -> None:
    assert _score("ranking", "rank results") > 0
    assert _score("ranked", "rank results") > 0


@needs_node
def test_diacritics_are_ignored() -> None:
    assert _score("cafe", "a café study") > 0


@needs_node
def test_alias_does_not_prefix_match_single_words() -> None:
    assert _score("llm", "medium-to-large organisations") == 0


@needs_node
def test_short_text_token_is_not_a_prefix_of_the_query() -> None:
    assert _score("ai", "a study of governance") == 0


@needs_node
def test_stems_keep_three_characters() -> None:
    assert _score("is", "a study of governance") == 0
    assert _score("policies", "one policy") > 0
