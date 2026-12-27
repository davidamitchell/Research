"""Tests for thread detection logic in scripts/build_site.py."""

from __future__ import annotations

import itertools
import json
import os
import re
import shutil
import subprocess
import sys
from collections.abc import Callable
from datetime import UTC, date, datetime
from html.parser import HTMLParser
from pathlib import Path
from typing import Any

import pytest

# Make scripts/ importable
sys.path.insert(0, str(Path(__file__).parent.parent / "scripts"))

import build_site  # noqa: E402
from build_site import (
    _GRAPH_JS,
    _GRAPH_NAMES_JS,
    _MINI_GRAPH_CHOICE_JS,
    _MINI_GRAPH_CSS,
    _MINI_GRAPH_JS,
    BROWSE_JS,
    LANDING_SEARCH_JS,
    SEARCH_JS,
    _cluster_overlap,
    _item_url,
    _render_claim,
    _render_source_links,
    _validate_graph,
    autolink_html,
    build_all_items_page,
    build_browse,
    build_graph_json,
    build_graph_page,
    build_item_page,
    build_knowledge_index_page,
    build_landing,
    build_research_master_page,
    build_search_index,
    build_search_page,
    build_tag_page,
    build_tags_index,
    build_theme_page,
    build_themes_index,
    build_thread_page,
    detect_concept_threads,
    detect_threads,
    html_nav,
    load_items,
    load_knowledge_items,
    page_file,
    render_card,
    strip_evidence_labels,
)
from validate_output import VNU_JAR, find_errors  # noqa: E402

# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------


def _make_item(
    slug: str,
    tags: list[str],
    thread: str = "",
    added: date | datetime | None = None,
) -> dict:
    """Minimal item dict sufficient for thread detection and page building."""
    if added is None:
        added_dt: datetime = datetime(2026, 1, 1, tzinfo=UTC)
    elif isinstance(added, datetime):
        added_dt = added if added.tzinfo else added.replace(tzinfo=UTC)
    else:
        added_dt = datetime(added.year, added.month, added.day, tzinfo=UTC)
    return {
        "slug": slug,
        "tags": tags,
        "thread": thread,
        "added": added_dt,
        "added_str": added_dt.date().isoformat(),
        "title": slug,
        "question": "",
        "question_excerpt": "",
        "sections": {},
    }


def _slugs(thread: dict) -> set[str]:
    return {it["slug"] for it in thread["items"]}


def test_search_scripts_bootstrap_vector_runtime_modes() -> None:
    assert "__RESEARCH_SEARCH_PAGE__='full'" in SEARCH_JS
    assert "__RESEARCH_SEARCH_PAGE__='landing'" in LANDING_SEARCH_JS
    assert "scoreSearchMatch(" in BROWSE_JS


def test_search_pages_load_vector_runtime_module() -> None:
    search_html = build_search_page()
    assert 'src="/Research/assets/search-runtime.js"' in search_html

    landing_html = build_landing([], [])
    assert 'src="/Research/assets/search-runtime.js"' in landing_html


def test_search_runtime_uses_shared_score_matcher() -> None:
    runtime = (
        Path(__file__).parent.parent / "scripts" / "search" / "src" / "search-runtime.js"
    ).read_text(encoding="utf-8")
    assert "import { scoreSearchMatch } from './search-match.js'" in runtime


def test_search_runtime_does_not_require_worker_bootstrap() -> None:
    runtime = (
        Path(__file__).parent.parent / "scripts" / "search" / "src" / "search-runtime.js"
    ).read_text(encoding="utf-8")
    assert "new Worker(" not in runtime


def test_build_search_index_enriches_items_before_vector_indexing(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    captured: dict[str, object] = {}

    def _fake_vector_index(
        items: list[dict], metadata: dict, slug_to_threads: dict[str, list[str]]
    ) -> str:
        captured["items"] = items
        captured["metadata"] = metadata
        captured["slug_to_threads"] = slug_to_threads
        return '{"ok": true}'

    monkeypatch.setattr("build_site.build_vector_search_index", _fake_vector_index)

    items = [
        {
            "slug": "sample",
            "title": "Sample",
            "tags": ["tag"],
            "added_str": "2026-01-01",
            "question_excerpt": "Question",
            "sections": {"Findings": "This is a findings section."},
            "ai_themes": [],
        }
    ]
    output = build_search_index(items, {"items": {}}, {"sample": ["thread-a"]})

    assert output == '{"ok": true}'
    enriched_items = captured["items"]
    assert isinstance(enriched_items, list)
    assert enriched_items[0]["findings_excerpt"]


# ---------------------------------------------------------------------------
# _cluster_overlap
# ---------------------------------------------------------------------------


def test_cluster_overlap_identical() -> None:
    assert _cluster_overlap({"a", "b", "c"}, {"a", "b", "c"}) == 1.0


def test_cluster_overlap_disjoint() -> None:
    assert _cluster_overlap({"a", "b"}, {"c", "d"}) == 0.0


def test_cluster_overlap_partial() -> None:
    # |{a,b} ∩ {b,c}| / min(2,2) = 1/2
    assert _cluster_overlap({"a", "b"}, {"b", "c"}) == pytest.approx(0.5)


def test_cluster_overlap_empty() -> None:
    assert _cluster_overlap(set(), {"a"}) == 0.0


# ---------------------------------------------------------------------------
# detect_threads — explicit threads
# ---------------------------------------------------------------------------


def test_explicit_thread_grouping() -> None:
    items = [
        _make_item("a", ["x"], thread="My Thread"),
        _make_item("b", ["y"], thread="My Thread"),
        _make_item("c", ["z"]),
    ]
    threads = detect_threads(items)
    explicit = [t for t in threads if t["kind"] == "explicit"]
    assert len(explicit) == 1
    assert _slugs(explicit[0]) == {"a", "b"}


def test_explicit_thread_requires_two_items() -> None:
    items = [
        _make_item("solo", ["x"], thread="Lonely Thread"),
        _make_item("other", ["y"]),
    ]
    threads = detect_threads(items)
    assert not any(t["kind"] == "explicit" for t in threads)


def test_explicit_thread_slug_falls_back_when_title_not_ascii() -> None:
    items = [
        _make_item("a", ["x"], thread="研究の流れ"),
        _make_item("b", ["y"], thread="研究の流れ"),
    ]
    threads = detect_threads(items)
    explicit = [t for t in threads if t["kind"] == "explicit"]
    assert len(explicit) == 1
    assert explicit[0]["slug"] == "thread"


def test_explicit_thread_slug_is_unique_when_titles_collide() -> None:
    items = [
        _make_item("a1", ["x"], thread="A.B"),
        _make_item("a2", ["y"], thread="A.B"),
        _make_item("b1", ["x"], thread="A B"),
        _make_item("b2", ["y"], thread="A B"),
    ]
    threads = [t for t in detect_threads(items) if t["kind"] == "explicit"]
    assert len(threads) == 2
    assert sorted(t["slug"] for t in threads) == ["a-b", "a-b-2"]


# ---------------------------------------------------------------------------
# detect_threads — no implicit tag-based threads
# ---------------------------------------------------------------------------


def test_no_implicit_threads_for_tag_overlap() -> None:
    """Tag overlap alone must not create threads."""
    items = [
        _make_item("a", ["x", "y", "z"]),
        _make_item("b", ["x", "y", "w"]),
        _make_item("c", ["x", "y", "v"]),
    ]
    threads = detect_threads(items)
    assert not any(t["kind"] == "implicit" for t in threads)


def test_detect_threads_returns_no_threads_when_only_tags_overlap() -> None:
    """When there are no explicit/concept signals, no thread is created."""
    items = [
        _make_item("a", ["x", "y", "p"]),
        _make_item("b", ["x", "y", "q"]),
        _make_item("c", ["x", "y", "r"]),
        _make_item("d", ["m", "n"]),  # unrelated
    ]
    threads = detect_threads(items)
    assert threads == []


# ---------------------------------------------------------------------------
# detect_concept_threads
# ---------------------------------------------------------------------------


def _make_metadata(concept_map: dict[str, list[str]]) -> dict:
    """Build a minimal metadata dict for concept thread tests."""
    return {"items": {slug: {"named_concepts": concepts} for slug, concepts in concept_map.items()}}


def test_concept_thread_basic() -> None:
    """Three items sharing 3+ named concepts form a concept thread."""
    items = [
        _make_item("a", []),
        _make_item("b", []),
        _make_item("c", []),
        _make_item("d", []),
    ]
    shared = ["alpha concept", "beta concept", "gamma concept"]
    meta = _make_metadata(
        {
            "a": shared + ["unique-a"],
            "b": shared + ["unique-b"],
            "c": shared + ["unique-c"],
            "d": ["other1", "other2", "other3", "other4"],  # no overlap
        }
    )
    result = detect_concept_threads(items, meta, existing_threads=[])
    assert len(result) == 1
    assert _slugs(result[0]) == {"a", "b", "c"}
    assert result[0]["kind"] == "concept"
    assert len(result[0]["concept_cluster"]) <= 3


def test_concept_thread_requires_three_items() -> None:
    """Two items sharing 3+ concepts do not form a concept thread."""
    items = [_make_item("a", []), _make_item("b", [])]
    shared = ["c1", "c2", "c3"]
    meta = _make_metadata({"a": shared, "b": shared})
    result = detect_concept_threads(items, meta, existing_threads=[])
    assert result == []


def test_concept_thread_filters_high_frequency_concepts() -> None:
    """Concepts appearing in > 25% of items are excluded from clustering."""
    # With 8 items, threshold = max(3, 8*0.25) = 3.
    # A concept in 4 items (50%) should be filtered out.
    # We use only the high-freq concept as the shared one → no cluster forms.
    items = [_make_item(str(i), []) for i in range(8)]
    # "common" appears in 4 of 8 items (50%) — should be filtered
    meta = _make_metadata(
        {
            "0": ["common", "c1", "c2", "c3"],
            "1": ["common", "c1", "c2", "c3"],
            "2": ["common", "c1", "c2", "c3"],
            "3": ["common", "other-a", "other-b", "other-c"],
            "4": ["uniq4a", "uniq4b", "uniq4c"],
            "5": ["uniq5a", "uniq5b", "uniq5c"],
            "6": ["uniq6a", "uniq6b", "uniq6c"],
            "7": ["uniq7a", "uniq7b", "uniq7c"],
        }
    )
    # Items 0,1,2 share c1,c2,c3 (appear 3 times = at threshold, kept)
    # They also share "common" (appears 4 times > threshold, filtered)
    result = detect_concept_threads(items, meta, existing_threads=[])
    # cluster {0,1,2} forms via c1/c2/c3; "common" should NOT be in concept_cluster
    assert len(result) == 1
    assert "common" not in result[0]["concept_cluster"]


def test_concept_thread_no_duplicate_of_tag_thread() -> None:
    """Concept cluster that >= 75% overlaps an existing tag thread is dropped."""
    items = [
        _make_item("a", ["x", "y"]),
        _make_item("b", ["x", "y"]),
        _make_item("c", ["x", "y"]),
    ]
    shared_concepts = ["alpha", "beta", "gamma"]
    meta = _make_metadata(
        {
            "a": shared_concepts,
            "b": shared_concepts,
            "c": shared_concepts,
        }
    )
    # Pre-existing thread that covers a, b, c (100% overlap)
    existing = [
        {
            "slug": "existing-thread",
            "title": "existing",
            "kind": "implicit",
            "tag_cluster": ["x", "y"],
            "concept_cluster": [],
            "items": items,
        }
    ]
    result = detect_concept_threads(items, meta, existing_threads=existing)
    assert result == []


# ---------------------------------------------------------------------------
# build_all_items_page
# ---------------------------------------------------------------------------


def test_build_all_items_page_contains_items() -> None:
    """build_all_items_page renders a card for each item."""
    items = [
        _make_item("item-a", ["tag1"], added=date(2026, 4, 1)),
        _make_item("item-b", ["tag2"], added=date(2026, 3, 1)),
        _make_item("item-c", ["tag3"], added=date(2026, 2, 1)),
    ]
    html = build_all_items_page(items)
    for item in items:
        assert item["slug"] in html
    assert "All Items" in html
    assert "3 completed research items" in html


def test_build_all_items_page_is_valid_html_skeleton() -> None:
    """build_all_items_page returns a complete HTML document."""
    items = [_make_item("x", ["t"], added=date(2026, 1, 1))]
    html = build_all_items_page(items)
    assert "<!DOCTYPE html>" in html
    assert "</html>" in html
    assert '<div class="card-grid">' in html


def test_build_all_items_page_empty_items() -> None:
    """build_all_items_page handles an empty item list gracefully."""
    html = build_all_items_page([])
    assert "0 completed research items" in html
    assert '<div class="card-grid">' in html


# ---------------------------------------------------------------------------
# build_research_master_page
# ---------------------------------------------------------------------------


def test_build_research_master_page_returns_html() -> None:
    """build_research_master_page produces a complete HTML document."""
    html = build_research_master_page()
    assert "<!DOCTYPE html>" in html
    assert "</html>" in html
    assert "Research Master" in html


def test_build_research_master_page_contains_toc_anchors() -> None:
    """Rendered page uses id= anchors (HTML5-valid), not deprecated <a name=> anchors."""
    html = build_research_master_page()
    assert '<a id="' in html
    assert '<a name="' not in html


def test_build_research_master_page_no_toc() -> None:
    """TOC section is stripped from the rendered page."""
    html = build_research_master_page()
    assert "Table of Contents" not in html


def test_build_research_master_page_no_javascript() -> None:
    """research-master.html emits no JavaScript."""
    html = build_research_master_page()
    assert "<script" not in html


def test_build_research_master_page_has_source_link() -> None:
    """Page includes a link back to the source file on GitHub."""
    html = build_research_master_page()
    assert "Research_Master.md" in html
    assert "github.com/davidamitchell/Research" in html


# ---------------------------------------------------------------------------
# strip_evidence_labels
# ---------------------------------------------------------------------------


def test_strip_evidence_labels_paragraph_to_bullets() -> None:
    """A bare paragraph with inline [type; source: ...] labels is split into bullet items."""
    text = (
        "[inference; source: https://a.com] Sentence one. "
        "[fact; source: https://b.com; https://c.com] Sentence two."
    )
    result = strip_evidence_labels(text)
    assert result == "- Sentence one.\n- Sentence two."


def test_strip_evidence_labels_list_item_strips_inline_label() -> None:
    """Existing bullet items have embedded labels stripped, list marker preserved."""
    text = "- [inference; source: https://a.com] The feedback loop should operate."
    assert strip_evidence_labels(text) == "- The feedback loop should operate."


def test_strip_evidence_labels_numbered_list_strips_label() -> None:
    """Numbered list items have embedded labels stripped."""
    text = "1. **High confidence.** [inference; source: https://a.com] Claim text."
    assert strip_evidence_labels(text) == "1. **High confidence.** Claim text."


def test_strip_evidence_labels_numbered_list_label_first() -> None:
    """Format 3 Key Findings (label before bold confidence) is handled."""
    text = "1. [inference; source: https://a.com] **Medium confidence:** OPA is suitable."
    assert strip_evidence_labels(text) == "1. **Medium confidence:** OPA is suitable."


def test_strip_evidence_labels_bare_label_unchanged() -> None:
    """Bare [inference] / [fact] labels without '; source:' are left untouched."""
    text = "- **[assumption] Something is true.** Justification follows."
    assert strip_evidence_labels(text) == text


def test_strip_evidence_labels_headings_unchanged() -> None:
    """Lines starting with # are not modified."""
    text = "### Key Findings\n[inference; source: https://a.com] Para text."
    result = strip_evidence_labels(text)
    assert result.startswith("### Key Findings")
    # The paragraph line (not a heading) should be converted to bullet
    assert "- Para text." in result


def test_strip_evidence_labels_empty_text() -> None:
    assert strip_evidence_labels("") == ""


def test_strip_evidence_labels_plain_paragraph_unchanged() -> None:
    """Plain paragraphs without evidence labels are not modified."""
    text = "Three disciplines converge on the ~5-person limit for high-coordination teams."
    assert strip_evidence_labels(text) == text


def test_strip_evidence_labels_format_a_with_confidence_keyword() -> None:
    """Mid-era format A: [inference; confidence: medium; source: URL] is stripped from list items."""
    text = "1. [inference; confidence: medium; source: https://a.com; https://b.com] Claim text."
    assert strip_evidence_labels(text) == "1. Claim text."


def test_strip_evidence_labels_format_a_high_confidence() -> None:
    """Format A with high confidence keyword is also stripped."""
    text = (
        "3. [fact; confidence: high; source: https://nist.gov/x] Framework requires staged rollout."
    )
    assert strip_evidence_labels(text) == "3. Framework requires staged rollout."


def test_strip_evidence_labels_suffix_format_c() -> None:
    """Current suffix format: trailing ([inference]; confidence; source: URL) is stripped."""
    text = "1. **Bounded automation outperforms end-to-end autonomy.** ([inference]; medium confidence; source: https://a.com; https://b.com)"
    result = strip_evidence_labels(text)
    assert result == "1. **Bounded automation outperforms end-to-end autonomy.**"


def test_strip_evidence_labels_suffix_format_c_high_confidence() -> None:
    """Suffix format with high confidence is stripped."""
    text = "2. **Verifier strength determines delegation reliability.** ([fact]; high confidence; source: https://example.com)"
    result = strip_evidence_labels(text)
    assert result == "2. **Verifier strength determines delegation reliability.**"


def test_strip_evidence_labels_suffix_format_c_no_brackets() -> None:
    """Suffix format without bracket around epistemic label is also stripped."""
    text = "1. **Claim text.** (medium confidence; source: https://example.com)"
    # This style has no [inference] part — _KEY_FINDING_SUFFIX_RE requires an epistemic
    # label (inference|fact|assumption) so this simpler form is not stripped (different format).
    result = strip_evidence_labels(text)
    # Should pass through unchanged since no [inference/fact/assumption] wrapper
    assert result == text


# ---------------------------------------------------------------------------
# _extract_citation_label and _render_source_links
# ---------------------------------------------------------------------------

from build_site import _extract_citation_label  # noqa: E402


def test_extract_citation_label_et_al() -> None:
    """Display name with '(Surname et al., YYYY)' produces 'Surname et al. (YYYY)'."""
    label = _extract_citation_label(
        "Judging LLM-as-a-Judge (Zheng et al., 2023)",
        "https://arxiv.org/abs/2306.05685",
    )
    assert label == "Zheng et al. (2023)"


def test_extract_citation_label_single_author() -> None:
    """Display name with '(Surname, YYYY)' produces 'Surname (YYYY)'."""
    label = _extract_citation_label("Some Title (Brooks, 1975)", "https://example.com/x")
    assert label == "Brooks (1975)"


def test_extract_citation_label_two_authors() -> None:
    """'A and B (YYYY) Title' keeps both surnames (inline-citation two-author rule)."""
    label = _extract_citation_label("Smith and Jones (2021) A Title", "https://example.com/x")
    assert label == "Smith and Jones (2021)"


def test_extract_citation_label_two_authors_ampersand() -> None:
    """'A & B (YYYY)' keeps the ampersand as written."""
    label = _extract_citation_label("Smith & Jones (2021). A Title", "https://example.com/x")
    assert label == "Smith & Jones (2021)"


def test_extract_citation_label_org_with_ampersand() -> None:
    """An organisation name with '&' is not rewritten to 'and'."""
    label = _extract_citation_label("Bain & Company (2011) Decisions", "https://www.bain.com/x")
    assert label == "Bain & Company (2011)"


def test_extract_citation_label_three_authors_listed() -> None:
    """'A, B and C (YYYY)' becomes 'A et al. (YYYY)', not the last surname."""
    label = _extract_citation_label(
        "Brynjolfsson, Li and Raymond (2023) Generative AI at Work",
        "https://www.nber.org/papers/w31161",
    )
    assert label == "Brynjolfsson et al. (2023)"


def test_extract_citation_label_org_no_year() -> None:
    """Display name without a year falls back to capitalised domain + (n.d.)."""
    label = _extract_citation_label("Promptfoo CI/CD docs", "https://www.promptfoo.dev/docs/ci-cd/")
    assert label == "Promptfoo (n.d.)"


def test_extract_citation_label_known_org() -> None:
    """Display name starting with 'Azure' is used as org (fallback-1b); URL is secondary."""
    label = _extract_citation_label(
        "Azure AI Foundry evaluation approach",
        "https://learn.microsoft.com/en-us/azure/ai-foundry/concepts/",
    )
    # Fallback-1b extracts first capitalised word (≥5 chars) from display name: "Azure"
    assert label == "Azure (n.d.)"


def test_extract_citation_label_url_domain_fallback() -> None:
    """Short display names below 5-char threshold fall back to registrable domain."""
    label = _extract_citation_label(
        "Link rot research",
        "https://en.wikipedia.org/wiki/Link_rot",
    )
    # "Link" is 4 chars — too short for fallback-1, so URL domain used
    assert label == "Wikipedia (n.d.)"


def test_extract_citation_label_country_code_tld() -> None:
    """Country-code SLDs (.co.uk, .gov.au) are stripped to reach the registrable label."""
    label_uk = _extract_citation_label(
        "Bank of England DCGMA",
        "https://www.bankofengland.co.uk/financial-stability",
    )
    # Display name "Bank" is 4 chars — fallback-1a/1b don't fire → URL domain used
    assert label_uk == "Bankofengland (n.d.)"

    label_au = _extract_citation_label(
        "APRA Annual Report",
        "https://www.apra.gov.au/annual-report",
    )
    # "APRA" is an all-caps acronym → fallback-1a fires (better than "Apra" from domain)
    assert label_au == "APRA (n.d.)"


def test_extract_citation_label_surname_initials_et_al() -> None:
    """'Surname, Initial. et al. (YYYY)' at start of name → 'Surname et al. (YYYY)'."""
    label = _extract_citation_label(
        "Friston, K. et al. (2022). The free energy principle made simpler",
        "https://arxiv.org/abs/2209.01947",
    )
    assert label == "Friston et al. (2022)"


def test_extract_citation_label_surname_initials_single() -> None:
    """'Surname, A.K. (YYYY). Title' → 'Surname (YYYY)'."""
    label = _extract_citation_label(
        "Seth, A.K. (2021). Anil Seth Finds Consciousness in Life's Push Against Entropy",
        "https://www.quantamagazine.org/",
    )
    assert label == "Seth (2021)"


def test_extract_citation_label_surname_etal_at_start() -> None:
    """'Surname et al. (YYYY). Title' (no parens around full name) → 'Surname et al. (YYYY)'."""
    label = _extract_citation_label(
        "Adams et al. (2023). From Sparse to Dense: GPT-4 Summarization",
        "https://arxiv.org/abs/2309.04269",
    )
    assert label == "Adams et al. (2023)"


def test_extract_citation_label_acronym_full_name_before_colon() -> None:
    """'FullName (ACRONYM): description (YYYY)' → 'ACRONYM (YYYY)'."""
    label = _extract_citation_label(
        "Bank for International Settlements (BIS): AI in financial risk management (2024)",
        "https://www.bis.org/publ/work1293.htm",
    )
    assert label == "BIS (2024)"


def test_extract_citation_label_org_colon_with_year() -> None:
    """'OrgName: description (YYYY)' → 'OrgName (YYYY)'."""
    label = _extract_citation_label(
        "IAASB: Technology position papers and ISA revisions for AI use in audit (2023-2025)",
        "https://www.iaasb.org/focus-areas/technology",
    )
    assert label == "IAASB (2023)"


def test_extract_citation_label_org_colon_no_year() -> None:
    """'OrgName: description' with no year → 'OrgName (n.d.)'."""
    label = _extract_citation_label(
        "Wikipedia: Free energy principle",
        "https://en.wikipedia.org/wiki/Free_energy_principle",
    )
    assert label == "Wikipedia (n.d.)"


def test_extract_citation_label_sqlite_preserves_case() -> None:
    """Display-name fallback-1 preserves original casing (e.g. SQLite, not Sqlite)."""
    label = _extract_citation_label("SQLite docs", "https://sqlite.org")
    assert label == "SQLite (n.d.)"


def test_extract_citation_label_openai_case() -> None:
    """Display-name fallback-1 preserves mixed-case brand (OpenAI)."""
    label = _extract_citation_label("OpenAI Whisper API", "https://platform.openai.com/")
    assert label == "OpenAI (n.d.)"


def test_extract_citation_label_no_display_name_uses_url() -> None:
    """Empty display name falls through to URL-domain fallback."""
    label = _extract_citation_label("", "https://arxiv.org/abs/2306.05685")
    assert label == "Arxiv (n.d.)"


def test_extract_citation_label_et_al_dash_separator() -> None:
    """'Surname et al. — Title (YYYY)' → 'Surname et al. (YYYY)' via pattern-8."""
    label = _extract_citation_label(
        "Ke et al. — LightGBM paper (2017)",
        "https://papers.nips.cc/paper_files/paper/2017/hash/6449f44a102fde848669bdd9eb6b76fa-Abstract.html",
    )
    assert label == "Ke et al. (2017)"


def test_extract_citation_label_all_caps_acronym_with_year() -> None:
    """All-caps acronym at start of display name → 'ACRONYM (YYYY)'."""
    label = _extract_citation_label(
        "IEEE DIKW 2025 Conference on Knowledge",
        "https://ieeexplore.ieee.org/xpl/conhome/1234",
    )
    assert label == "IEEE (2025)"


def test_extract_citation_label_fico_org_year() -> None:
    """Short all-caps org with embedded year → 'FICO (YYYY)'."""
    label = _extract_citation_label(
        "FICO 2024 Bank Customer Experience Survey — Asia Pacific",
        "https://www.fico.com/en/latest-thinking/article/bank-customer-experience-2024",
    )
    assert label == "FICO (2024)"


def test_extract_citation_label_dora_comma_boundary() -> None:
    """All-caps acronym before comma → 'DORA (YYYY)' (not blocked by comma boundary)."""
    label = _extract_citation_label(
        "DORA, Accelerate State of DevOps Report 2024",
        "https://dora.dev/research/2024/dora-report/",
    )
    assert label == "DORA (2024)"


def test_extract_citation_label_trailing_publisher_year() -> None:
    """'Description — Publisher YEAR' at end → 'Publisher (YEAR)' via fallback-1c."""
    label = _extract_citation_label(
        "Word embeddings × knowledge graphs intersection — Springer 2024",
        "https://link.springer.com/article/example",
    )
    assert label == "Springer (2024)"


def test_render_source_links_uses_label_map() -> None:
    """_render_source_links uses url_to_label when available."""
    url = "https://arxiv.org/abs/2306.05685"
    html = _render_source_links([url], {url: "Zheng et al. (2023)"})
    assert "Zheng et al. (2023)" in html
    assert 'href="https://arxiv.org/abs/2306.05685"' in html
    assert 'class="claim-source-link"' in html


def test_render_source_links_fallback_without_label_map() -> None:
    """_render_source_links falls back to domain (n.d.) when url_to_label is empty."""
    url = "https://www.promptfoo.dev/docs/integrations/ci-cd/"
    html = _render_source_links([url])
    assert "promptfoo" in html.lower() or "Promptfoo" in html
    assert 'href="https://www.promptfoo.dev/docs/integrations/ci-cd/"' in html


def test_render_source_links_deduplicates() -> None:
    """Duplicate URLs produce only one link."""
    url = "https://example.com/"
    html = _render_source_links([url, url], {url: "Example (2024)"})
    assert html.count("Example (2024)") == 1


# ---------------------------------------------------------------------------
# _item_url
# ---------------------------------------------------------------------------


def test_item_url_research_item() -> None:
    """Research items use /Research/research/ URL prefix."""
    item = {
        "slug": "my-item",
        "_kind": "research",
        "page_url": "/Research/research/my-item.html",
    }
    assert _item_url(item) == "/Research/research/my-item.html"


def test_item_url_knowledge_item() -> None:
    """Knowledge items use /Research/knowledge/ URL prefix."""
    item = {
        "slug": "my-synthesis",
        "_kind": "knowledge",
        "page_url": "/Research/knowledge/my-synthesis.html",
    }
    assert _item_url(item) == "/Research/knowledge/my-synthesis.html"


def test_item_url_fallback_without_page_url() -> None:
    """Items without page_url fall back to the research prefix."""
    item = {"slug": "legacy-item"}
    assert _item_url(item) == "/Research/research/legacy-item.html"


# ---------------------------------------------------------------------------
# render_card uses page_url
# ---------------------------------------------------------------------------


def _make_full_item(slug: str, kind: str = "research") -> dict:
    """Make an item dict with all fields required by render_card."""
    prefix = "knowledge" if kind == "knowledge" else "research"
    return {
        "slug": slug,
        "tags": ["ai"],
        "question": "A question",
        "question_excerpt": "A question",
        "title": slug,
        "added_str": "2026-01-01",
        "item_type": "synthesis" if kind == "knowledge" else "primary",
        "superseded_by": None,
        "_kind": kind,
        "page_url": f"/Research/{prefix}/{slug}.html",
    }


def test_render_card_research_uses_research_url() -> None:
    """render_card produces a link to /Research/research/ for research items."""
    item = _make_full_item("some-research", "research")
    html = render_card(item)
    assert 'href="/Research/research/some-research.html"' in html


def test_render_card_knowledge_uses_knowledge_url() -> None:
    """render_card produces a link to /Research/knowledge/ for knowledge items."""
    item = _make_full_item("some-synthesis", "knowledge")
    html = render_card(item)
    assert 'href="/Research/knowledge/some-synthesis.html"' in html


def test_render_card_knowledge_has_synthesis_badge() -> None:
    """Knowledge items show the synthesis badge in the card."""
    item = _make_full_item("some-synthesis", "knowledge")
    html = render_card(item)
    assert "synthesis" in html


# ---------------------------------------------------------------------------
# load_knowledge_items
# ---------------------------------------------------------------------------


_SYNTHESIS_MD = """\
---
title: "Test Synthesis Title"
synthesised: 2026-04-01
status: draft
theme: test-theme
source_items:
  - 2026-01-01-source-item
tags:
  - ai
  - governance
cites:
  - 2026-01-01-source-item
confidence: medium
versions: []
---

# Test Synthesis Title

## Synthesis Question

What does test synthesis find?

## Cross-Item Findings

1. Finding one. [inference; source: 2026-01-01-source-item]
"""


def test_load_knowledge_items_parses_valid_file(tmp_path: Path) -> None:
    """load_knowledge_items returns one item for a valid synthesis file."""
    import build_site  # noqa: PLC0415

    knowledge_dir = tmp_path / "Knowledge"
    knowledge_dir.mkdir()
    (knowledge_dir / "2026-04-01-test-theme.md").write_text(_SYNTHESIS_MD, encoding="utf-8")

    original = build_site.KNOWLEDGE_DIR
    build_site.KNOWLEDGE_DIR = knowledge_dir
    try:
        items = load_knowledge_items()
    finally:
        build_site.KNOWLEDGE_DIR = original

    assert len(items) == 1
    item = items[0]
    assert item["title"] == "Test Synthesis Title"
    assert item["_kind"] == "knowledge"
    assert item["item_type"] == "synthesis"
    assert item["page_url"] == "/Research/knowledge/2026-04-01-test-theme.html"
    assert item["tags"] == ["ai", "governance"]
    assert "2026-01-01-source-item" in item["cites"]


def test_load_knowledge_items_skips_template(tmp_path: Path) -> None:
    """load_knowledge_items skips _template.md."""
    import build_site  # noqa: PLC0415

    knowledge_dir = tmp_path / "Knowledge"
    knowledge_dir.mkdir()
    (knowledge_dir / "_template.md").write_text(_SYNTHESIS_MD, encoding="utf-8")

    original = build_site.KNOWLEDGE_DIR
    build_site.KNOWLEDGE_DIR = knowledge_dir
    try:
        items = load_knowledge_items()
    finally:
        build_site.KNOWLEDGE_DIR = original

    assert items == []


def test_load_knowledge_items_empty_dir(tmp_path: Path) -> None:
    """load_knowledge_items returns empty list when Knowledge/ is empty."""
    import build_site  # noqa: PLC0415

    knowledge_dir = tmp_path / "Knowledge"
    knowledge_dir.mkdir()

    original = build_site.KNOWLEDGE_DIR
    build_site.KNOWLEDGE_DIR = knowledge_dir
    try:
        items = load_knowledge_items()
    finally:
        build_site.KNOWLEDGE_DIR = original

    assert items == []


def test_load_knowledge_items_missing_dir() -> None:
    """load_knowledge_items returns empty list when Knowledge/ does not exist."""
    import build_site  # noqa: PLC0415

    original = build_site.KNOWLEDGE_DIR
    build_site.KNOWLEDGE_DIR = Path("/nonexistent/Knowledge")
    try:
        items = load_knowledge_items()
    finally:
        build_site.KNOWLEDGE_DIR = original

    assert items == []


def test_load_items_reads_themes(tmp_path: Path) -> None:
    """load_items includes themes from frontmatter."""
    import build_site  # noqa: PLC0415

    completed_dir = tmp_path / "Research" / "completed"
    completed_dir.mkdir(parents=True)
    (completed_dir / "2026-01-01-theme-test.md").write_text(
        """---
title: Theme Test
added: 2026-01-01T00:00:00+00:00
tags: [ai]
themes: [agentic-ai, governance-policy]
---

## Research Question

What themes exist?
""",
        encoding="utf-8",
    )

    original = build_site.COMPLETED_DIR
    build_site.COMPLETED_DIR = completed_dir
    try:
        items, _stats = load_items()
    finally:
        build_site.COMPLETED_DIR = original

    assert items[0]["themes"] == ["agentic-ai", "governance-policy"]


def test_load_items_reads_legacy_ai_themes(tmp_path: Path) -> None:
    """load_items supports legacy ai_themes frontmatter."""
    import build_site  # noqa: PLC0415

    completed_dir = tmp_path / "Research" / "completed"
    completed_dir.mkdir(parents=True)
    (completed_dir / "2026-01-01-theme-test.md").write_text(
        """---
title: Theme Test
added: 2026-01-01T00:00:00+00:00
tags: [ai]
ai_themes: [agentic-ai, governance-policy]
---

## Research Question

What themes exist?
""",
        encoding="utf-8",
    )

    original = build_site.COMPLETED_DIR
    build_site.COMPLETED_DIR = completed_dir
    try:
        items, _stats = load_items()
    finally:
        build_site.COMPLETED_DIR = original

    assert items[0]["themes"] == ["agentic-ai", "governance-policy"]


def test_load_knowledge_items_reads_themes(tmp_path: Path) -> None:
    """load_knowledge_items includes themes from frontmatter."""
    import build_site  # noqa: PLC0415

    knowledge_dir = tmp_path / "Knowledge"
    knowledge_dir.mkdir()
    (knowledge_dir / "2026-01-01-synthesis.md").write_text(
        """---
title: Synthesis
synthesised: 2026-01-01T00:00:00+00:00
tags: [ai]
themes: [knowledge-management]
---

## Synthesis Question

How do themes cluster?
""",
        encoding="utf-8",
    )

    original = build_site.KNOWLEDGE_DIR
    build_site.KNOWLEDGE_DIR = knowledge_dir
    try:
        items = load_knowledge_items()
    finally:
        build_site.KNOWLEDGE_DIR = original

    assert items[0]["themes"] == ["knowledge-management"]


# ---------------------------------------------------------------------------
# build_knowledge_index_page
# ---------------------------------------------------------------------------


def test_build_knowledge_index_page_empty() -> None:
    """Index page with no items shows the empty-state message."""
    html = build_knowledge_index_page([])
    assert "Synthesis Loop" in html
    assert "No synthesis items yet" in html


def test_build_knowledge_index_page_with_items() -> None:
    """Index page renders cards for provided synthesis items."""
    item = _make_full_item("my-synthesis", "knowledge")
    item["added"] = datetime(2026, 4, 1, tzinfo=UTC)
    item["added_str"] = "2026-04-01"
    item["question"] = "What does this synthesise?"
    item["question_excerpt"] = "What does this synthesise?"
    html = build_knowledge_index_page([item])
    assert "my-synthesis" in html
    assert "/Research/knowledge/my-synthesis.html" in html
    assert "No synthesis items yet" not in html


# ---------------------------------------------------------------------------
# build_graph_json
# ---------------------------------------------------------------------------


def _make_graph_item(
    slug: str,
    kind: str = "research",
    cites: list[str] | None = None,
    related: list[str] | None = None,
    tags: list[str] | None = None,
    themes: list[str] | None = None,
) -> dict:
    """Minimal item dict with all fields required by build_graph_json."""
    prefix = "knowledge" if kind == "knowledge" else "research"
    return {
        "slug": slug,
        "title": f"Title for {slug}",
        "item_type": "synthesis" if kind == "knowledge" else "primary",
        "page_url": f"/Research/{prefix}/{slug}.html",
        "cites": cites or [],
        "related_slugs": related or [],
        "tags": tags or [],
        "themes": themes or [],
        "added": datetime(2026, 1, 1, tzinfo=UTC),
        "_kind": kind,
    }


def test_graph_json_returns_valid_json() -> None:
    """build_graph_json returns parseable JSON."""
    item = _make_graph_item("alpha")
    result = build_graph_json([item], {}, {"alpha": item})
    parsed = json.loads(result)
    assert isinstance(parsed, dict)


def test_graph_json_schema_fields_present() -> None:
    """Top-level schema fields are present."""
    item = _make_graph_item("alpha")
    parsed = json.loads(build_graph_json([item], {}, {"alpha": item}))
    for field in ("schema_version", "generated", "nodes", "edges", "node_count", "edge_count"):
        assert field in parsed, f"missing field: {field}"


def test_graph_json_schema_version() -> None:
    """schema_version is '1.0'."""
    item = _make_graph_item("alpha")
    parsed = json.loads(build_graph_json([item], {}, {"alpha": item}))
    assert parsed["schema_version"] == "1.0"


def test_graph_json_node_required_fields() -> None:
    """Every node has slug, title, type, url, and themes."""
    item = _make_graph_item("alpha")
    parsed = json.loads(build_graph_json([item], {}, {"alpha": item}))
    assert len(parsed["nodes"]) == 1
    node = parsed["nodes"][0]
    for field in ("slug", "title", "type", "url", "themes"):
        assert field in node, f"node missing field: {field}"


def test_graph_json_node_values() -> None:
    """Node values map correctly from the item dict."""
    item = _make_graph_item("alpha", kind="research")
    parsed = json.loads(build_graph_json([item], {}, {"alpha": item}))
    node = parsed["nodes"][0]
    assert node["slug"] == "alpha"
    assert node["title"] == "Title for alpha"
    assert node["type"] == "primary"
    assert node["url"] == "/Research/research/alpha.html"


def test_graph_json_node_count_matches() -> None:
    """node_count equals len(nodes)."""
    items = [_make_graph_item(s) for s in ("a", "b", "c")]
    parsed = json.loads(build_graph_json(items, {}, {i["slug"]: i for i in items}))
    assert parsed["node_count"] == len(parsed["nodes"]) == 3


def test_graph_json_edge_count_matches() -> None:
    """edge_count equals len(edges)."""
    item_a = _make_graph_item("a", cites=["b"])
    item_b = _make_graph_item("b")
    items = [item_a, item_b]
    slug_to = {i["slug"]: i for i in items}
    parsed = json.loads(build_graph_json(items, {}, slug_to))
    assert parsed["edge_count"] == len(parsed["edges"])


def test_graph_json_cites_edge_produced() -> None:
    """A frontmatter cites entry produces a cites edge."""
    item_a = _make_graph_item("a", cites=["b"])
    item_b = _make_graph_item("b")
    items = [item_a, item_b]
    slug_to = {i["slug"]: i for i in items}
    parsed = json.loads(build_graph_json(items, {}, slug_to))
    cites_edges = [e for e in parsed["edges"] if e["rel"] == "cites"]
    assert len(cites_edges) == 1
    edge = cites_edges[0]
    assert edge["source"] == "a"
    assert edge["target"] == "b"


def test_graph_json_edge_required_fields() -> None:
    """Every edge has source, target, weight, rel, evidence, and provenance."""
    item_a = _make_graph_item("a", cites=["b"])
    item_b = _make_graph_item("b")
    items = [item_a, item_b]
    slug_to = {i["slug"]: i for i in items}
    parsed = json.loads(build_graph_json(items, {}, slug_to))
    for edge in parsed["edges"]:
        for field in ("source", "target", "weight", "rel", "evidence", "provenance"):
            assert field in edge, f"edge missing field: {field}"


def test_graph_json_edge_weight_is_positive() -> None:
    """All edges have a positive weight."""
    item_a = _make_graph_item("a", cites=["b"], related=["c"])
    item_b = _make_graph_item("b")
    item_c = _make_graph_item("c")
    items = [item_a, item_b, item_c]
    slug_to = {i["slug"]: i for i in items}
    parsed = json.loads(build_graph_json(items, {}, slug_to))
    assert all(e["weight"] > 0 for e in parsed["edges"])


def test_graph_json_related_edge_produced() -> None:
    """A frontmatter related entry produces a related edge."""
    item_a = _make_graph_item("a", related=["b"])
    item_b = _make_graph_item("b")
    items = [item_a, item_b]
    slug_to = {i["slug"]: i for i in items}
    parsed = json.loads(build_graph_json(items, {}, slug_to))
    related_edges = [e for e in parsed["edges"] if e["rel"] == "related"]
    assert len(related_edges) == 1
    assert related_edges[0]["source"] == "a"
    assert related_edges[0]["target"] == "b"


def test_graph_json_tag_overlap_edge_produced() -> None:
    """Tag-overlap entries from links produce tag-overlap edges."""
    item_a = _make_graph_item("a", tags=["ai", "llm"])
    item_b = _make_graph_item("b", tags=["ai", "llm"])
    items = [item_a, item_b]
    slug_to = {i["slug"]: i for i in items}
    links = {
        "a": [{"item": item_b, "shared_tags": ["ai", "llm"], "rel": "related"}],
        "b": [{"item": item_a, "shared_tags": ["ai", "llm"], "rel": "related"}],
    }
    parsed = json.loads(build_graph_json(items, links, slug_to))
    tag_edges = [e for e in parsed["edges"] if e["rel"] == "tag-overlap"]
    assert len(tag_edges) == 1  # deduplicated: only one canonical A-B edge


def test_graph_json_tag_overlap_canonical_direction() -> None:
    """Tag-overlap edge source < target (canonical direction, alphabetical)."""
    item_a = _make_graph_item("alpha")
    item_b = _make_graph_item("beta")
    items = [item_a, item_b]
    slug_to = {i["slug"]: i for i in items}
    links = {
        "beta": [{"item": item_a, "shared_tags": ["ai", "ml"], "rel": "related"}],
    }
    parsed = json.loads(build_graph_json(items, links, slug_to))
    tag_edges = [e for e in parsed["edges"] if e["rel"] == "tag-overlap"]
    assert len(tag_edges) == 1
    assert tag_edges[0]["source"] == "alpha"
    assert tag_edges[0]["target"] == "beta"


def test_graph_json_theme_overlap_edge_produced_with_weight() -> None:
    """Shared themes produce one canonical theme-overlap edge with count weight."""
    item_a = _make_graph_item("alpha", themes=["agentic-ai", "governance-policy"])
    item_b = _make_graph_item("beta", themes=["agentic-ai", "memory-context"])
    items = [item_a, item_b]
    parsed = json.loads(build_graph_json(items, {}, {i["slug"]: i for i in items}))
    theme_edges = [e for e in parsed["edges"] if e["rel"] == "theme-overlap"]
    assert len(theme_edges) == 1
    assert theme_edges[0]["source"] == "alpha"
    assert theme_edges[0]["target"] == "beta"
    assert theme_edges[0]["weight"] == 1
    assert theme_edges[0]["evidence"] == "agentic-ai"


def test_graph_json_orphan_cites_skipped() -> None:
    """cites to a slug not in the node set is silently skipped."""
    item_a = _make_graph_item("a", cites=["nonexistent"])
    parsed = json.loads(build_graph_json([item_a], {}, {"a": item_a}))
    assert len(parsed["edges"]) == 0


def test_graph_json_deterministic() -> None:
    """Identical inputs produce identical JSON output."""
    item_a = _make_graph_item("a", cites=["b"], related=["c"])
    item_b = _make_graph_item("b")
    item_c = _make_graph_item("c")
    items = [item_a, item_b, item_c]
    slug_to = {i["slug"]: i for i in items}
    links: dict = {}
    out1 = build_graph_json(items, links, slug_to)
    out2 = build_graph_json(items, links, slug_to)
    assert out1 == out2


def test_graph_json_nodes_sorted_by_slug() -> None:
    """Nodes appear in ascending slug order."""
    items = [_make_graph_item(s) for s in ("zebra", "apple", "mango")]
    slug_to = {i["slug"]: i for i in items}
    parsed = json.loads(build_graph_json(items, {}, slug_to))
    slugs = [n["slug"] for n in parsed["nodes"]]
    assert slugs == sorted(slugs)


def test_graph_json_edges_sorted() -> None:
    """Edges are sorted by (source, target, rel)."""
    item_a = _make_graph_item("a", cites=["c", "b"])
    item_b = _make_graph_item("b")
    item_c = _make_graph_item("c")
    items = [item_a, item_b, item_c]
    slug_to = {i["slug"]: i for i in items}
    parsed = json.loads(build_graph_json(items, {}, slug_to))
    keys = [(e["source"], e["target"], e["rel"]) for e in parsed["edges"]]
    assert keys == sorted(keys)


def test_graph_json_edge_provenance_is_declaring_item() -> None:
    """Edge provenance is the slug of the item declaring the relationship."""
    item_a = _make_graph_item("a", cites=["b"])
    item_b = _make_graph_item("b")
    items = [item_a, item_b]
    slug_to = {i["slug"]: i for i in items}
    parsed = json.loads(build_graph_json(items, {}, slug_to))
    edge = parsed["edges"][0]
    assert edge["provenance"] == "a"


def test_graph_json_empty_items() -> None:
    """Empty items list produces a graph with no nodes and no edges."""
    parsed = json.loads(build_graph_json([], {}, {}))
    assert parsed["nodes"] == []
    assert parsed["edges"] == []
    assert parsed["node_count"] == 0
    assert parsed["edge_count"] == 0


# ---------------------------------------------------------------------------
# build_graph_page (W-0073)
# ---------------------------------------------------------------------------


def test_graph_page_returns_html() -> None:
    """build_graph_page returns a string that starts with <!doctype html>."""
    html = build_graph_page()
    assert html.strip().lower().startswith("<!doctype html")


def test_graph_page_loads_graph_json() -> None:
    """Page fetches /Research/data/graph.json."""
    html = build_graph_page()
    assert "/Research/data/graph.json" in html


def test_graph_page_has_canvas() -> None:
    """Page contains a canvas element for rendering."""
    html = build_graph_page()
    assert "<canvas" in html


def test_graph_page_nav_link_present() -> None:
    """Nav bar includes a Graph link for the graph page."""
    nav = html_nav("graph")
    assert "/Research/graph.html" in nav


def test_graph_page_graph_nav_active() -> None:
    """Graph nav link is marked active when active='graph'."""
    nav = html_nav("graph")
    assert 'class="active"' in nav


def test_graph_page_provenance_panel() -> None:
    """Page contains JS or HTML for a provenance/info panel."""
    html = build_graph_page()
    assert "provenance" in html.lower() or "panel" in html.lower()


def test_graph_page_uses_graph_json_fields() -> None:
    """Page JS references the expected graph.json field names."""
    html = build_graph_page()
    for field in ("nodes", "edges", "slug", "rel", "evidence"):
        assert field in html, f"graph page missing reference to field: {field}"


# ---------------------------------------------------------------------------
# _validate_graph (W-0074)
# ---------------------------------------------------------------------------


def _make_valid_graph() -> dict:
    """Minimal valid graph dict for validation tests."""
    return {
        "schema_version": "1.0",
        "generated": "2026-05-14T00:00:00Z",
        "node_count": 2,
        "edge_count": 1,
        "nodes": [
            {"slug": "a", "title": "A", "type": "primary", "url": "/Research/research/a.html"},
            {"slug": "b", "title": "B", "type": "primary", "url": "/Research/research/b.html"},
        ],
        "edges": [
            {
                "source": "a",
                "target": "b",
                "weight": 1,
                "rel": "cites",
                "evidence": "frontmatter:cites",
                "provenance": "a",
            }
        ],
    }


def test_validate_graph_passes_valid_graph() -> None:
    """A well-formed graph passes validation without error."""
    errors = _validate_graph(_make_valid_graph())
    assert errors == []


def test_validate_graph_detects_orphan_edge_source() -> None:
    """Edge whose source slug is not in nodes is flagged."""
    graph = _make_valid_graph()
    graph["edges"][0]["source"] = "nonexistent"
    errors = _validate_graph(graph)
    assert any("nonexistent" in e for e in errors)


def test_validate_graph_detects_orphan_edge_target() -> None:
    """Edge whose target slug is not in nodes is flagged."""
    graph = _make_valid_graph()
    graph["edges"][0]["target"] = "ghost"
    errors = _validate_graph(graph)
    assert any("ghost" in e for e in errors)


def test_validate_graph_detects_missing_edge_weight() -> None:
    """Edge without a weight field is flagged."""
    graph = _make_valid_graph()
    del graph["edges"][0]["weight"]
    errors = _validate_graph(graph)
    assert errors


def test_validate_graph_detects_missing_edge_provenance() -> None:
    """Edge without a provenance field is flagged."""
    graph = _make_valid_graph()
    del graph["edges"][0]["provenance"]
    errors = _validate_graph(graph)
    assert errors


def test_validate_graph_detects_unknown_rel_type() -> None:
    """Edge relationship outside the supported set is flagged."""
    graph = _make_valid_graph()
    graph["edges"][0]["rel"] = "mystery-rel"
    errors = _validate_graph(graph)
    assert any("supported relationship type" in e for e in errors)


def test_validate_graph_detects_node_count_mismatch() -> None:
    """node_count field not matching actual node list is flagged."""
    graph = _make_valid_graph()
    graph["node_count"] = 99
    errors = _validate_graph(graph)
    assert errors


def test_validate_graph_detects_edge_count_mismatch() -> None:
    """edge_count field not matching actual edge list is flagged."""
    graph = _make_valid_graph()
    graph["edge_count"] = 99
    errors = _validate_graph(graph)
    assert errors


def test_validate_graph_empty_graph_is_valid() -> None:
    """Empty graph (no nodes, no edges) passes validation."""
    graph = {
        "schema_version": "1.0",
        "generated": "2026-05-14T00:00:00Z",
        "node_count": 0,
        "edge_count": 0,
        "nodes": [],
        "edges": [],
    }
    assert _validate_graph(graph) == []


def test_build_graph_json_produces_valid_graph() -> None:
    """build_graph_json output passes _validate_graph with no errors."""
    item_a = _make_graph_item("a", cites=["b"])
    item_b = _make_graph_item("b")
    items = [item_a, item_b]
    slug_to = {i["slug"]: i for i in items}
    graph = json.loads(build_graph_json(items, {}, slug_to))
    assert _validate_graph(graph) == []


# ---------------------------------------------------------------------------
# Edge weighting (W-0075)
# ---------------------------------------------------------------------------


def test_cites_edge_weight_exceeds_tag_overlap() -> None:
    """cites edges are weighted higher than tag-overlap edges."""
    item_a = _make_graph_item("a", cites=["b"], tags=["ai", "llm"])
    item_b = _make_graph_item("b", tags=["ai", "llm"])
    items = [item_a, item_b]
    slug_to = {i["slug"]: i for i in items}
    links = {
        "a": [{"item": item_b, "shared_tags": ["ai", "llm"], "rel": "related"}],
        "b": [{"item": item_a, "shared_tags": ["ai", "llm"], "rel": "related"}],
    }
    graph = json.loads(build_graph_json(items, links, slug_to))
    cites_w = next(e["weight"] for e in graph["edges"] if e["rel"] == "cites")
    tag_w = next(e["weight"] for e in graph["edges"] if e["rel"] == "tag-overlap")
    assert cites_w > tag_w


def test_related_edge_weight_exceeds_tag_overlap() -> None:
    """related edges are weighted higher than tag-overlap edges."""
    item_a = _make_graph_item("a", related=["b"], tags=["ai", "llm"])
    item_b = _make_graph_item("b", tags=["ai", "llm"])
    items = [item_a, item_b]
    slug_to = {i["slug"]: i for i in items}
    links = {
        "a": [{"item": item_b, "shared_tags": ["ai", "llm"], "rel": "related"}],
        "b": [{"item": item_a, "shared_tags": ["ai", "llm"], "rel": "related"}],
    }
    graph = json.loads(build_graph_json(items, links, slug_to))
    related_w = next(e["weight"] for e in graph["edges"] if e["rel"] == "related")
    tag_w = next(e["weight"] for e in graph["edges"] if e["rel"] == "tag-overlap")
    assert related_w > tag_w


def test_tag_overlap_weight_scales_with_shared_count() -> None:
    """tag-overlap weight increases with the number of shared tags."""
    item_a = _make_graph_item("a", tags=["ai", "llm", "rag", "agents"])
    item_b = _make_graph_item("b", tags=["ai", "llm", "rag", "agents"])
    item_c = _make_graph_item("c", tags=["ai", "llm"])
    items = [item_a, item_b, item_c]
    slug_to = {i["slug"]: i for i in items}
    links = {
        "a": [
            {"item": item_b, "shared_tags": ["ai", "llm", "rag", "agents"], "rel": "related"},
            {"item": item_c, "shared_tags": ["ai", "llm"], "rel": "related"},
        ],
    }
    graph = json.loads(build_graph_json(items, links, slug_to))
    tag_edges = {
        frozenset([e["source"], e["target"]]): e["weight"]
        for e in graph["edges"]
        if e["rel"] == "tag-overlap"
    }
    w_ab = tag_edges[frozenset(["a", "b"])]
    w_ac = tag_edges[frozenset(["a", "c"])]
    assert w_ab > w_ac


def test_weighting_output_is_deterministic() -> None:
    """Weighted graph output is deterministic across two calls."""
    item_a = _make_graph_item("a", cites=["b"])
    item_b = _make_graph_item("b")
    items = [item_a, item_b]
    slug_to = {i["slug"]: i for i in items}
    out1 = build_graph_json(items, {}, slug_to)
    out2 = build_graph_json(items, {}, slug_to)
    parsed1 = json.loads(out1)
    parsed2 = json.loads(out2)
    assert [e["weight"] for e in parsed1["edges"]] == [e["weight"] for e in parsed2["edges"]]


def test_weighting_schema_backwards_compatible() -> None:
    """Weighted graph still passes _validate_graph (schema unchanged)."""
    item_a = _make_graph_item("a", cites=["b"])
    item_b = _make_graph_item("b")
    items = [item_a, item_b]
    slug_to = {i["slug"]: i for i in items}
    graph = json.loads(build_graph_json(items, {}, slug_to))
    assert _validate_graph(graph) == []


def test_weighting_rationale_is_positive() -> None:
    """All edge weights are positive numbers."""
    item_a = _make_graph_item("a", cites=["b"], related=["c"], tags=["x", "y"])
    item_b = _make_graph_item("b", tags=["x", "y"])
    item_c = _make_graph_item("c")
    items = [item_a, item_b, item_c]
    slug_to = {i["slug"]: i for i in items}
    links = {"a": [{"item": item_b, "shared_tags": ["x", "y"], "rel": "related"}]}
    graph = json.loads(build_graph_json(items, links, slug_to))
    assert all(e["weight"] > 0 for e in graph["edges"])


# ---------------------------------------------------------------------------
# Graph mobile + mini-graph tests
# ---------------------------------------------------------------------------


def _make_item_for_page(slug: str) -> dict:
    """Minimal item dict sufficient for build_item_page."""
    return {
        "slug": slug,
        "title": slug,
        "tags": ["ai"],
        "added_str": "2026-01-01",
        "sections": {},
        "github_url": f"https://github.com/example/Research/blob/main/Research/{slug}.md",
        "item_type": "primary",
        "confidence": "medium",
        "_sources_text": "",
    }


def test_graph_js_has_pointer_events_replacing_touch() -> None:
    assert "pointerdown" in _GRAPH_JS
    assert "pointermove" in _GRAPH_JS
    assert "pointerup" in _GRAPH_JS


def test_mini_graph_js_exists() -> None:
    assert isinstance(_MINI_GRAPH_JS, str) and len(_MINI_GRAPH_JS) > 100


def test_mini_graph_js_reads_focal_slug() -> None:
    assert "GRAPH_FOCAL_SLUG" in _MINI_GRAPH_JS


def test_mini_graph_js_navigates_on_click() -> None:
    assert "window.location.href" in _MINI_GRAPH_JS


def test_mini_graph_js_has_pointer_events_replacing_touch() -> None:
    assert "pointerdown" in _MINI_GRAPH_JS
    assert "pointerup" in _MINI_GRAPH_JS


def test_item_page_has_mini_graph_canvas() -> None:
    item = _make_item_for_page("2026-01-01-foo")
    html = build_item_page(item, None, None)
    assert "mini-graph-canvas" in html


def test_item_page_has_focal_slug_script() -> None:
    item = _make_item_for_page("2026-01-01-foo")
    html = build_item_page(item, None, None)
    assert "GRAPH_FOCAL_SLUG" in html


def test_item_page_focal_slug_matches_item() -> None:
    item = _make_item_for_page("2026-01-01-foo")
    html = build_item_page(item, None, None)
    assert '"2026-01-01-foo"' in html


# ---------------------------------------------------------------------------
# Graph mobile polish (items 1–10)
# ---------------------------------------------------------------------------


def test_graph_js_uses_device_pixel_ratio() -> None:
    assert "devicePixelRatio" in _GRAPH_JS


def test_mini_graph_js_uses_device_pixel_ratio() -> None:
    assert "devicePixelRatio" in _MINI_GRAPH_JS


def test_graph_js_has_distance_max() -> None:
    assert "DIST_MAX" in _GRAPH_JS


def test_graph_js_scales_rest_length_inverse_to_weight() -> None:
    assert "REST / Math.sqrt(Math.max(1, e.weight || 1))" in _GRAPH_JS


def test_graph_js_caps_velocity_to_avoid_runaway_layout() -> None:
    assert "VMAX" in _GRAPH_JS


def test_graph_js_adaptive_rest_uses_canvas_size() -> None:
    assert "Math.min(W, H)" in _GRAPH_JS or "Math.min(W,H)" in _GRAPH_JS


def test_graph_js_hit_target_minimum_22px() -> None:
    assert "22 / transform.scale" in _GRAPH_JS or "22/transform.scale" in _GRAPH_JS


def test_graph_page_css_has_user_select_none() -> None:
    html = build_graph_page()
    assert "user-select: none" in html


def test_graph_filter_buttons_start_in_the_state_the_script_reads() -> None:
    """W-0099: the button is the one record of which lines are on, and its look follows it."""
    html = build_graph_page()
    buttons = dict(re.findall(r'data-rel="([\w-]+)" aria-pressed="(\w+)"', html))
    assert buttons == {
        "cites": "true",
        "related": "true",
        "tag-overlap": "false",
        "theme-overlap": "false",
    }
    assert "filters[btn.dataset.rel] = btn.getAttribute('aria-pressed') === 'true'" in _GRAPH_JS
    assert "btn.setAttribute('aria-pressed', String(filters[rel]))" in _GRAPH_JS
    assert '.filter-btn[aria-pressed="false"] {' in html


def _run_layout_js(expression: str) -> Any:
    script = f"{_GRAPH_NAMES_JS}{_MINI_GRAPH_CHOICE_JS}\nconsole.log(JSON.stringify({expression}));"
    result = subprocess.run(["node", "-e", script], capture_output=True, text=True, check=True)
    return json.loads(result.stdout)


needs_node = pytest.mark.skipif(shutil.which("node") is None, reason="node not installed")


@needs_node
def test_item_graph_shows_declared_links_and_not_shared_themes() -> None:
    edges = [
        {"source": "me", "target": "cited", "rel": "cites", "weight": 4},
        {"source": "other", "target": "me", "rel": "related", "weight": 3},
        {"source": "cited", "target": "other", "rel": "theme-overlap", "weight": 6},
        {"source": "me", "target": "themed", "rel": "theme-overlap", "weight": 6},
    ]
    choice = _run_layout_js(f"chooseNeighbours({json.dumps(edges)}, 'me', 280)")
    assert set(choice["isShown"]) == {"me", "cited", "other"}
    assert choice["edges"] == edges[:2]
    assert choice["text"] == "2 linked items"


@needs_node
def test_item_graph_without_declared_links_shows_the_closest_by_theme() -> None:
    edges = [
        {"source": "me", "target": f"t{i}", "rel": "theme-overlap", "weight": i} for i in range(50)
    ]
    choice = _run_layout_js(f"chooseNeighbours({json.dumps(edges)}, 'me', 42)")
    assert set(choice["isShown"]) == {"me", "t49", "t48", "t47"}
    assert choice["text"] == "3 of 50 items with a shared theme or tag"


@needs_node
def test_graph_names_never_cover_a_dot_or_another_name() -> None:
    dots = [{"x": 20 * (i % 9), "y": 11 * i, "r": 7, "textWidth": 90} for i in range(25)]
    names = _run_layout_js(f"placeNames({json.dumps(dots)}, 300, 280)")
    boxes = [box for box in names if box]
    assert len(names) == len(dots)
    assert len(boxes) >= 10

    def apart(a: dict, b: dict) -> bool:
        return (
            a["x"] + a["w"] <= b["x"]
            or b["x"] + b["w"] <= a["x"]
            or a["y"] + a["h"] <= b["y"]
            or b["y"] + b["h"] <= a["y"]
        )

    circles = [{"x": d["x"] - 7, "y": d["y"] - 7, "w": 14, "h": 14} for d in dots]
    assert all(apart(a, b) for a, b in itertools.combinations(boxes, 2))
    assert all(apart(box, circle) for box in boxes for circle in circles)


@needs_node
def test_every_graph_name_is_drawn_on_its_own_patch_of_background() -> None:
    """Without the patch, lines run behind the text. The context records each call."""
    recorder = """(function () {
      var calls = [], ctx = {save() {}, restore() {}, scale() {}, measureText: () => ({width: 50}),
        fillRect(x, y, w, h) { calls.push(['patch', ctx.fillStyle, x, y, w, h]); },
        fillText(text, x, y) { calls.push(['text', ctx.fillStyle, x, y, text]); }};
      drawNames(ctx, 1, [{x: 100, y: 50, r: 7, name: 'n', colour: '#94a3b8'}], 300, 200);
      return calls;
    })()"""
    patch, text = _run_layout_js(recorder)
    assert patch[:2] == ["patch", "#0a0f18"]
    assert text[:2] == ["text", "#94a3b8"]
    _, _, x, y, width, height = patch
    assert x <= text[2] and text[2] + 50 <= x + width
    assert y < text[3] < y + height


@pytest.mark.parametrize("script", [_GRAPH_JS, _MINI_GRAPH_JS])
def test_both_graphs_draw_their_names_through_the_shared_code(script: str) -> None:
    """Defined once and called once, with no other text drawn on the canvas."""
    assert script.count("drawNames(") == 2
    assert script.count("fillText(") == 1
    assert "first: " in script


def test_item_graph_says_what_it_shows() -> None:
    assert "countEl.textContent = choice.text" in _MINI_GRAPH_JS


@needs_node
def test_name_of_a_selected_dot_is_shown_even_in_a_crowd() -> None:
    crowd = [
        {"x": 10 * x, "y": 10 * y, "r": 7, "textWidth": 0} for x in range(30) for y in range(28)
    ]
    dot = {"x": 150, "y": 140, "r": 9, "textWidth": 90}
    assert _run_layout_js(f"placeNames({json.dumps([dot, *crowd])}, 300, 280)")[0] is None
    chosen = json.dumps([dot | {"first": True}, *crowd])
    assert _run_layout_js(f"placeNames({chosen}, 300, 280)")[0]


def test_graph_js_has_neighbour_highlight() -> None:
    assert "selectedNeighbors" in _GRAPH_JS


def test_mini_graph_css_has_aspect_ratio() -> None:
    assert "aspect-ratio" in _MINI_GRAPH_CSS


def test_graph_js_uses_pointer_events() -> None:
    assert "pointerdown" in _GRAPH_JS


def test_mini_graph_js_uses_pointer_events() -> None:
    assert "pointerdown" in _MINI_GRAPH_JS


def test_graph_js_has_barnes_hut() -> None:
    assert "makeBarnesHut" in _GRAPH_JS


# ---------------------------------------------------------------------------
# Themes — W-0079
# ---------------------------------------------------------------------------


def _make_theme_item(
    slug: str,
    themes: list[str],
    added: datetime | None = None,
) -> dict:
    """Minimal item dict sufficient for theme page building."""
    added_dt = added or datetime(2026, 1, 1, tzinfo=UTC)
    return {
        "slug": slug,
        "tags": [],
        "themes": themes,
        "thread": "",
        "added": added_dt,
        "added_str": added_dt.date().isoformat(),
        "title": f"Title for {slug}",
        "question": "",
        "question_excerpt": "",
        "sections": {},
        "item_type": "primary",
        "confidence": "medium",
        "superseded_by": None,
        "cites": [],
        "related_slugs": [],
        "versions": [],
        "github_url": f"https://github.com/example/{slug}",
        "_sources_text": "",
        "_kind": "research",
        "page_url": f"/Research/research/{slug}.html",
    }


def test_build_themes_index_returns_html() -> None:
    """build_themes_index should return an HTML string with theme links."""
    item_a = _make_theme_item("item-a", ["agentic-ai", "governance-policy"])
    item_b = _make_theme_item("item-b", ["agentic-ai", "tools-infrastructure"])
    themes_map = {
        "agentic-ai": [item_a, item_b],
        "governance-policy": [item_a],
        "tools-infrastructure": [item_b],
    }
    html = build_themes_index(themes_map)
    assert "agentic-ai" in html
    assert "governance-policy" in html
    assert "/Research/themes/" in html


def test_build_themes_index_shows_item_counts() -> None:
    """The themes index must show item counts for each theme."""
    item = _make_theme_item("item-a", ["agentic-ai"])
    themes_map = {"agentic-ai": [item, item]}
    html = build_themes_index(themes_map)
    assert "2" in html


def test_build_theme_page_returns_html() -> None:
    """build_theme_page should return HTML containing the theme name and item cards."""
    item = _make_theme_item("item-a", ["agentic-ai"])
    html = build_theme_page("agentic-ai", [item])
    assert "agentic-ai" in html
    assert "item-a" in html.lower() or "Title for item-a" in html


def test_build_theme_page_shows_item_count() -> None:
    """build_theme_page must include item count in the page header."""
    items = [_make_theme_item(f"item-{i}", ["agentic-ai"]) for i in range(3)]
    html = build_theme_page("agentic-ai", items)
    assert "3" in html


def test_build_theme_page_links_back_to_themes_index() -> None:
    """Each theme page must include a link back to the themes index."""
    item = _make_theme_item("item-a", ["agentic-ai"])
    html = build_theme_page("agentic-ai", [item])
    assert "/Research/themes/" in html


def test_html_nav_contains_themes_link() -> None:
    """html_nav must include a link to /Research/themes/."""
    nav = html_nav()
    assert "/Research/themes/" in nav


def test_render_card_uses_themes_for_badges() -> None:
    """render_card must render theme slugs as badge spans."""
    item = _make_theme_item("item-a", ["agentic-ai", "governance-policy"])
    html = render_card(item)
    assert "agentic-ai" in html
    assert "governance-policy" in html


def test_render_card_empty_themes_renders_no_badges() -> None:
    """render_card with empty themes must render with no tag span badges."""
    item = _make_theme_item("item-a", [])
    html = render_card(item)
    # No theme badge spans expected (card-tags div should be empty or absent)
    assert 'class="tag"' not in html or html.count('class="tag"') == 0


class _CardReader(HTMLParser):
    """Read each card as a browser does: a new <a> closes the one that is open."""

    def __init__(self) -> None:
        super().__init__()
        self.cards: list[dict[str, str]] = []
        self._in_card = False
        self._title_depth = 0

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        classes = (dict(attrs).get("class") or "").split()
        if tag == "a":
            self._in_card = "card" in classes
            self._title_depth = 0
            if self._in_card:
                self.cards.append({"href": dict(attrs).get("href") or "", "title": ""})
        elif tag == "div" and self._in_card and (self._title_depth or "card-title" in classes):
            self._title_depth += 1

    def handle_endtag(self, tag: str) -> None:
        if tag == "a":
            self._in_card = False
            self._title_depth = 0
        elif tag == "div" and self._title_depth:
            self._title_depth -= 1

    def handle_data(self, data: str) -> None:
        if self._title_depth:
            self.cards[-1]["title"] += data


def _thread_page(items: list[dict]) -> str:
    thread = {"slug": "t", "title": "T", "items": items, "tag_cluster": ["x"]}
    return build_thread_page(thread)


@pytest.mark.parametrize(
    "builder",
    [
        pytest.param(build_all_items_page, id="all-items"),
        pytest.param(build_browse, id="browse"),
        pytest.param(build_knowledge_index_page, id="knowledge"),
        pytest.param(lambda items: build_tag_page("x", items), id="tag"),
        pytest.param(lambda items: build_theme_page("x", items), id="theme"),
        pytest.param(_thread_page, id="thread"),
    ],
)
def test_every_card_shows_its_title_inside_its_own_link(builder: Callable) -> None:
    """W-0089: one card per item, each holding its own title and linking to its item."""
    items = [
        _make_theme_item("item-a", ["agentic-ai", "governance-policy"]),
        _make_theme_item("item-b", ["x"]) | {"item_type": "synthesis"},
    ]
    reader = _CardReader()
    reader.feed(builder(items))
    assert [card["href"] for card in reader.cards] == [item["page_url"] for item in items]
    for card, item in zip(reader.cards, items, strict=True):
        assert item["title"] in card["title"]


# Text a research item can contain that must neither stop the build nor be lost.
AWKWARD_MARKDOWN = """\
#### Heading two levels too deep

###### Heading deeper still

A type such as List<string> and a tag <div class=x> are text. One line<br>break.

<div>
A block of raw HTML

<!-- a hidden comment --> **bold** after it

<!-- never closed

Text before an arrow --> stays.

<a id="ref-1"></a>

[law](https://en.wikipedia.org/wiki/Moore's_law) [upper](HTTPS://example.com/) [other](//example.com/)
[german](https://straße.de/) [no host](//) [zero width](https://exa\u200bmple.com/)

[port](https://localhost:PORT/v1) [host](https://<host>/v1) [dots](https://...)
[login](https://user:secret@example.com/) [hashes](https://example.com/#a#b)
[good](https://example.com/a?b=1&c=2#d) [mail](mailto:a@example.com) [near](../x.html)
![shot](https://localhost:PORT/x.png) <https://example.com:99999/>
[ftp](ftp://) [data](data:image/png;base64,!) [local](#a#b) ![empty]()
"""


def test_label_with_a_slash_has_one_page_that_its_links_reach() -> None:
    assert page_file("ci/cd") == "ci--cd.html"
    assert 'href="/Research/tags/ci--cd.html"' in build_tags_index({"ci/cd": []})
    assert 'href="/Research/themes/ci--cd.html"' in build_themes_index({"ci/cd": []})


def test_item_text_with_awkward_markdown_is_shown_as_written() -> None:
    page = _page_with(sections={"Findings": AWKWARD_MARKDOWN})
    for shown in (
        "List&lt;string&gt;",
        "&lt;div class=x&gt;",
        "One line<br>break",
        "[port](https://localhost:PORT/v1)",
        "https://user:secret@example.com/",
        '<a href="https://example.com/a?b=1&amp;c=2#d">good</a>',
        '<a href="https://en.wikipedia.org/wiki/Moore\'s_law">law</a>',
        '">upper</a>',
        '<a href="//example.com/">other</a>',
        "[no host](//)",
        '<a href="mailto:a@example.com">mail</a>',
        '">german</a>',
        "<strong>bold</strong> after it",
        "Text before an arrow --&gt; stays.",
        "<h3>Heading two levels too deep</h3>",
        "<h4>Heading deeper still</h4>",
    ):
        assert shown in page
    assert "hidden comment" not in page


@pytest.mark.skipif(
    not VNU_JAR.exists() and not os.getenv("CI"),
    reason="needs `npm install` (the Nu Html Checker)",
)
def test_pages_with_cards_and_awkward_item_text_are_valid_html(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """The strict checker accepts every page type with cards, and any item text."""
    master = tmp_path / "source" / "Research_Master.md"
    master.parent.mkdir()
    # consolidate_research.yml copies item text into this file as it stands.
    copied = f"## Item\n\n### Findings\n\n{AWKWARD_MARKDOWN}"
    master.write_text(
        f'# M\n\n<a id="item-a-md"></a>\n\n{copied}\n<a id="item-b-md"></a>\n\n{copied}',
        encoding="utf-8",
    )
    monkeypatch.setattr(build_site, "RESEARCH_MASTER_MD", master)
    spaced = _make_theme_item("item-c", ["ai agents"]) | {"tags": ["50% c&d"]}
    items = [_make_theme_item("item-a", ["agentic-ai"]), _make_theme_item("item-b", ["x"])]
    pages = {
        "all-items": build_all_items_page(items),
        "browse": build_browse(items),
        "knowledge": build_knowledge_index_page(items),
        "tag": build_tag_page("x", items),
        "theme": build_theme_page("x", items),
        "thread": _thread_page(items),
        "item": _page_with(
            sections={"Findings": AWKWARD_MARKDOWN}, tags=["50% c&d"], themes=["ai agents"]
        ),
        "tags": build_tags_index({"50% c&d": [spaced]}),
        "themes": build_themes_index({"ai agents": [spaced]}),
        "master": build_research_master_page(),
    }
    site = tmp_path / "site"
    site.mkdir()
    for name, html in pages.items():
        (site / f"{name}.html").write_text(html, encoding="utf-8")
    assert find_errors(site) == []
    assert re.findall(r'<a id="(.*?)"', pages["master"]) == ["item-a-md", "item-b-md"]
    assert "List&lt;string&gt;" in pages["master"]


# ---------------------------------------------------------------------------
# W-0087 — autolink_html creates only valid links
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("rendered", "expected"),
    [
        (
            "<p>[source: https://sre.google/workbook/]</p>",
            '<p>[source: <a href="https://sre.google/workbook/">sre.google</a>]</p>',
        ),
        (
            "<p>&quot;https://github.com/&quot; next</p>",
            '<p>&quot;<a href="https://github.com/">github.com</a>&quot; next</p>',
        ),
        (
            "<p>https://example.com/?a=1&amp;copy=2.</p>",
            '<p><a href="https://example.com/?a=1&amp;copy=2">example.com</a>.</p>',
        ),
        (
            "<p>(see https://example.com/a&gt;)</p>",
            '<p>(see <a href="https://example.com/a">example.com</a>&gt;)</p>',
        ),
    ],
)
def test_autolink_bare_url_ends_where_the_url_ends(rendered: str, expected: str) -> None:
    """Characters that cannot be in a URL stay outside the link, character references whole."""
    assert autolink_html(rendered, {}) == expected


@pytest.mark.parametrize(
    "rendered",
    [
        "<code>https://github.com/{owner}/{repo}.wiki.git</code>",
        "<code>https://www.youtube.com/feeds/videos.xml?channel_id=&lt;id&gt;</code>",
        "<code>https://${SKILLS_PAT}@github.com/</code>",
        "<code>https://user:secret@example.com/</code>",
        "<code>https://example.com/100%</code>",
        "<code>https://...</code>",
        "<code>https://localhost:PORT/v1</code>",
        "<code>https://example.com:99999/</code>",
        "<code>https://a..b.com/</code>",
        "<code>https://10.0.0.256/</code>",
        "<code>https://foo.123/</code>",
        f"<code>https://{'a' * 64}.com/</code>",
        "<code>https://xn--zz--.com/</code>",
        "<code>https://example.com/#a#b</code>",
    ],
)
def test_autolink_leaves_text_that_is_not_an_address_alone(rendered: str) -> None:
    """Placeholders, credentials and malformed addresses are not turned into links."""
    assert autolink_html(rendered, {}) == rendered


def test_autolink_source_name_never_edits_tags_or_character_references() -> None:
    """A source named like a tag, attribute or entity is linked only where it is text."""
    refs = {"strong": "https://example.com/s", "amp": "https://example.com/?x=1&y=2"}
    html = autolink_html("<p><strong>R&amp;D</strong> strong amp</p>", refs)
    assert html == (
        "<p><strong>R&amp;D</strong> "
        '<a href="https://example.com/s">strong</a> '
        '<a href="https://example.com/?x=1&amp;y=2">amp</a></p>'
    )


def test_claim_links_with_malformed_url_are_rendered_as_text() -> None:
    """Claim text and claim sources show an invalid address as text, never as a link."""
    bad = "https://example.com/{id}"
    for html in (_render_source_links([bad]), _render_claim(f"See [spec]({bad}).")):
        assert "<a" not in html
        assert "https://example.com/{id}" in html


def test_claim_links_escape_ampersands_in_the_address() -> None:
    url = "https://example.com/?a=1&copy=2"
    for html in (_render_source_links([url]), _render_claim(f"See [spec]({url}).")):
        assert 'href="https://example.com/?a=1&amp;copy=2"' in html


def test_claim_with_unclosed_link_is_read_in_linear_time() -> None:
    """The link pattern must not retry every way of splitting an address."""
    text = "[a](https://" + "x" * 5000 + " " * 5000
    assert _render_claim(text) == text


def test_autolink_source_with_malformed_url_is_not_linked() -> None:
    html = autolink_html("<p>My Source</p>", {"My Source": "https://example.com/{id}"})
    assert html == "<p>My Source</p>"


# ---------------------------------------------------------------------------
# W-0081 — Synthesis Candidates Page
# ---------------------------------------------------------------------------


def _make_conf_item(
    slug: str,
    themes: list[str],
    confidence: str = "medium",
    added: datetime | None = None,
) -> dict:
    """Minimal item dict for synthesis candidate cluster tests."""
    added_dt = added or datetime(2026, 1, 1, tzinfo=UTC)
    return {
        "slug": slug,
        "tags": [],
        "themes": themes,
        "thread": "",
        "added": added_dt,
        "added_str": added_dt.date().isoformat(),
        "title": f"Title for {slug}",
        "question": "",
        "question_excerpt": "",
        "sections": {},
        "item_type": "primary",
        "confidence": confidence,
        "superseded_by": None,
        "cites": [],
        "related_slugs": [],
        "versions": [],
        "github_url": f"https://github.com/example/{slug}",
        "_sources_text": "",
        "_kind": "research",
        "page_url": f"/Research/research/{slug}.html",
    }


def test_generate_synthesis_candidates_groups_by_shared_themes() -> None:
    """Items sharing ≥2 themes must be grouped into a cluster."""
    from build_site import generate_synthesis_candidates

    items = [
        _make_conf_item("a", ["agentic-ai", "knowledge-management", "llm-reasoning"]),
        _make_conf_item("b", ["agentic-ai", "knowledge-management"]),
        _make_conf_item("c", ["governance-policy"]),
    ]
    clusters = generate_synthesis_candidates(items)
    # Items a and b share 2 themes — must form a cluster
    cluster_slugs = [frozenset(it["slug"] for it in cl["items"]) for cl in clusters]
    assert frozenset({"a", "b"}) in cluster_slugs


def test_generate_synthesis_candidates_requires_minimum_two_shared_themes() -> None:
    """Items sharing only 1 theme must not form a cluster."""
    from build_site import generate_synthesis_candidates

    items = [
        _make_conf_item("a", ["agentic-ai"]),
        _make_conf_item("b", ["agentic-ai"]),
        _make_conf_item("c", ["agentic-ai"]),
    ]
    clusters = generate_synthesis_candidates(items)
    # Only 1 shared theme — no clusters
    assert clusters == []


def test_generate_synthesis_candidates_requires_minimum_two_items() -> None:
    """Clusters must contain at least 2 items."""
    from build_site import generate_synthesis_candidates

    items = [_make_conf_item("a", ["agentic-ai", "knowledge-management"])]
    clusters = generate_synthesis_candidates(items)
    assert clusters == []


def test_generate_synthesis_candidates_ranked_by_size() -> None:
    """Clusters must be ranked by descending size (most items first)."""
    from build_site import generate_synthesis_candidates

    items = [
        _make_conf_item("a", ["agentic-ai", "knowledge-management"]),
        _make_conf_item("b", ["agentic-ai", "knowledge-management"]),
        _make_conf_item("c", ["agentic-ai", "knowledge-management"]),
        _make_conf_item("d", ["governance-policy", "tools-infrastructure"]),
        _make_conf_item("e", ["governance-policy", "tools-infrastructure"]),
    ]
    clusters = generate_synthesis_candidates(items)
    assert len(clusters) >= 2
    assert len(clusters[0]["items"]) >= len(clusters[-1]["items"])


def test_generate_synthesis_candidates_deterministic() -> None:
    """generate_synthesis_candidates must produce the same output for the same input."""
    from build_site import generate_synthesis_candidates

    items = [
        _make_conf_item("a", ["agentic-ai", "knowledge-management"]),
        _make_conf_item("b", ["agentic-ai", "knowledge-management"]),
        _make_conf_item("c", ["governance-policy", "tools-infrastructure"]),
        _make_conf_item("d", ["governance-policy", "tools-infrastructure"]),
    ]
    assert generate_synthesis_candidates(items) == generate_synthesis_candidates(items)


def test_build_synthesis_candidates_page_contains_nav_link() -> None:
    """html_nav must contain a 'Synthesis Candidates' link."""
    nav = html_nav()
    assert "synthesis-candidates" in nav or "Synthesis" in nav


def test_build_synthesis_candidates_page_renders_html() -> None:
    """build_synthesis_candidates_page must return a non-empty HTML string."""
    from build_site import build_synthesis_candidates_page

    items = [
        _make_conf_item("a", ["agentic-ai", "knowledge-management"]),
        _make_conf_item("b", ["agentic-ai", "knowledge-management"]),
    ]
    html = build_synthesis_candidates_page(items)
    assert "synthesis" in html.lower()
    assert "agentic-ai" in html
    assert "knowledge-management" in html


def test_build_synthesis_candidates_page_links_to_items() -> None:
    """Each cluster item must be linked from the candidates page."""
    from build_site import build_synthesis_candidates_page

    items = [
        _make_conf_item("item-alpha", ["agentic-ai", "governance-policy"]),
        _make_conf_item("item-beta", ["agentic-ai", "governance-policy"]),
    ]
    html = build_synthesis_candidates_page(items)
    assert "item-alpha" in html
    assert "item-beta" in html


# ---------------------------------------------------------------------------
# Titles in full (W-0096) and readable grey text (W-0097)
# ---------------------------------------------------------------------------

LONG_TITLE = (
    "Universal Entity Lifecycle Governance Framework (UELGF): decommission lifecycle, "
    "trigger taxonomy and procedural requirements by confidentiality, integrity and availability"
)


def test_item_page_shows_its_full_title_once() -> None:
    body = _page_with(title=LONG_TITLE).split("<main>")[1]
    assert body.count("Universal Entity Lifecycle") == 1
    assert f"{LONG_TITLE}</h1>" in body


def test_titles_of_other_items_are_shown_in_full() -> None:
    """Cards, and the previous and next links."""
    item = _make_item_for_page("2026-01-01-foo")
    long = _make_item_for_page("2026-01-02-bar") | {"title": LONG_TITLE}
    page = build_item_page(item, long, long)
    assert page.count(f">{LONG_TITLE}</a>") == 2
    assert f'<div class="card-title">{LONG_TITLE}</div>' in render_card(
        _make_full_item("bar") | {"title": LONG_TITLE}
    )


def _contrast(first: str, second: str) -> float:
    """WCAG 2.2 contrast ratio of two #rrggbb colours."""

    def luminance(colour: str) -> float:
        channels = [int(colour[i : i + 2], 16) / 255 for i in (1, 3, 5)]
        r, g, b = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in channels]
        return 0.2126 * r + 0.7152 * g + 0.0722 * b

    light, dark = sorted((luminance(first), luminance(second)), reverse=True)
    return (light + 0.05) / (dark + 0.05)


@pytest.mark.parametrize("background", ["bg", "surface", "surface-2"])
def test_muted_text_is_readable_on_every_background(background: str) -> None:
    """WCAG AA asks for 4.5 to 1 for small text."""
    colours = dict(re.findall(r"--([\w-]+):\s*(#[0-9a-fA-F]{6});", build_site.CSS))
    assert _contrast(colours["text-muted"], colours[background]) >= 4.5


# ---------------------------------------------------------------------------
# Item page metadata (W-0060)
# ---------------------------------------------------------------------------


def _page_with(**fields: object) -> str:
    item = _make_item_for_page("2026-01-01-foo")
    item.update(fields)
    other = _make_item_for_page("2026-01-02-bar")
    other["title"] = "Bar item"
    other["page_url"] = "/Research/research/2026-01-02-bar.html"
    return build_item_page(item, None, None, slug_to_item={"2026-01-02-bar": other})


def test_item_page_labels_confidence_and_type() -> None:
    html = _page_with(confidence="high", item_type="primary")
    assert "Confidence: high" in html
    assert "Type: primary" in html
    assert "badge-confidence-high" in html


def test_item_page_links_cites_and_related_slugs() -> None:
    html = _page_with(cites=["2026-01-02-bar"], related_slugs=["2026-01-02-bar"])
    assert html.count('href="/Research/research/2026-01-02-bar.html">Bar item</a>') >= 2


def test_item_page_omits_empty_cites_related_and_superseded() -> None:
    html = _page_with(cites=[], related_slugs=[], superseded_by=None)
    assert 'class="cites-section"' not in html
    assert 'class="superseded-banner"' not in html


def test_item_page_superseded_shows_deprecation_link() -> None:
    html = _page_with(superseded_by="2026-01-02-bar")
    assert 'class="superseded-banner"' in html
    assert 'href="/Research/research/2026-01-02-bar.html"' in html
