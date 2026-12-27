#!/usr/bin/env python3
"""Build a static GitHub Pages site from Research/completed/*.md files.

Generates:
  docs/index.html             — landing page with stats, threads, themes, search preview
  docs/browse.html            — filterable research card grid (filter by themes)
  docs/all-items.html         — complete list of all completed items (newest first)
  docs/backlog.html           — outstanding research questions from Research/backlog/
  docs/research/<slug>.html   — individual research item pages with related items
  docs/knowledge/<slug>.html  — individual synthesis item pages from Knowledge/
  docs/knowledge/index.html   — synthesis items index
  docs/themes/<theme>.html    — one page per canonical theme
  docs/themes/index.html      — themes index
  docs/tags/<tag>.html        — one page per legacy tag (kept for backward compat)
  docs/threads.html           — threads listing
  docs/threads/<slug>.html    — individual thread pages
  docs/synthesis-candidates.html — clusters of items sharing ≥2 themes
  docs/search.html            — standalone search page
  docs/research-master.html   — rendered Research_Master.md with valid HTML anchors
  docs/search-index.json      — vector index for browser search runtime
  docs/threads-index.json     — thread data for JS

Usage:
  python scripts/build_site.py

The site is generated in a temporary directory and checked by validate_output.py. If any
file is invalid the script exits with an error and docs/ is left as it was.

Requires: markdown-it-py, PyYAML, sentence-transformers, Java 11+, Node 20+, `npm install`
and `npm run build:search-assets`
"""

from __future__ import annotations

import json
import re
import shutil
import sys
import tempfile
import textwrap
import unicodedata
from collections import Counter
from collections.abc import Callable, Sequence
from datetime import UTC, date, datetime
from html import unescape
from ipaddress import IPv4Address
from pathlib import Path
from urllib.parse import quote

import yaml
from generate_index import build_vector_search_index
from markdown_it import MarkdownIt
from markdown_it.rules_core import StateCore
from markdown_it.token import Token
from validate_output import InvalidOutputError, validate_output

# ---------------------------------------------------------------------------
# Paths
# ---------------------------------------------------------------------------

REPO_ROOT = Path(__file__).parent.parent
COMPLETED_DIR = REPO_ROOT / "Research" / "completed"
BACKLOG_DIR = REPO_ROOT / "Research" / "backlog"
KNOWLEDGE_DIR = REPO_ROOT / "Knowledge"
RESEARCH_MASTER_MD = REPO_ROOT / "Research" / "Research_Master.md"
DOCS_DIR = REPO_ROOT / "docs"
# Directories under DOCS_DIR that hold generated pages only; publishing replaces them whole.
OWNED_DIRS = ("research", "knowledge", "tags", "themes", "threads")
SEARCH_ASSETS_SOURCE_DIR = REPO_ROOT / "scripts" / "search" / "dist"

GITHUB_BASE = "https://github.com/davidamitchell/Research/blob/main/Research/completed/"
GITHUB_KNOWLEDGE_BASE = "https://github.com/davidamitchell/Research/blob/main/Knowledge/"
RESEARCH_MASTER_GITHUB_URL = (
    "https://github.com/davidamitchell/Research/blob/main/Research/Research_Master.md"
)

# Section names to extract, in display order
SECTIONS_ORDERED = [
    "Research Question",
    "Synthesis Question",
    "Findings",
    "Cross-Item Findings",
    "Contradictions and Tensions",
    "Perspectives Considered",
    "Confidence Map",
    "Open Questions",
    "Methodology",
    "Technical Architecture",
    "Implementation Logic",
    "Strategic Choice",
    "Decision Log",
    "Schema",
]

# All section names that the extractor looks for (includes alias)
SECTION_PATTERNS = SECTIONS_ORDERED + ["Question / Hypothesis"]

# Regex to remove stray HTML closing tags that can appear from malformed URLs in source
# markdown. These tags are bare (appearing after a quote or another closing tag) rather
# than properly closing a block element. Pattern matches </p>, </li>, </td>, </div>
# only when immediately followed by a quote character or >.
_STRAY_CLOSE_TAGS_RE = re.compile(r"</(?:p|li|td|div)>(?=[\"'>])")

# ---------------------------------------------------------------------------
# CSS / Design system
# ---------------------------------------------------------------------------

CSS = """
:root {
  --bg:              #0d0d0d;
  --surface:         #0f1115;
  --surface-2:       #161b22;
  --border:          #252b33;
  --text:            #e6e6e6;
  --text-muted:      #8c8c8c;
  --accent:          #e6e6e6;
  --accent-dim:      #333;
  --tag-bg:          #161b22;
  --tag-text:        #999;
  --tag-active-bg:   #e6e6e6;
  --tag-active-text: #0f1115;
  --link:            #00C3A5;
  --teal:            #00C3A5;
  --dusk:            #E8A1A8;

  --text-xs:   0.7rem;
  --text-sm:   0.8rem;
  --text-base: 0.9rem;
  --text-lg:   1.1rem;
  --text-xl:   1.4rem;
  --text-2xl:  2rem;
}

*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }

html { font-size: 16px; }

body {
  background: var(--bg);
  color: var(--text);
  font-family: 'IBM Plex Mono', monospace;
  font-size: var(--text-base);
  line-height: 1.6;
  letter-spacing: 0.02em;
  overflow-x: clip;
}

a { color: var(--text); text-decoration: none; }
a:hover { text-decoration: underline; }

/* Nav */
nav {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  height: 48px;
  background: var(--bg);
  border-bottom: 1px solid var(--border);
  z-index: 100;
  display: flex;
  align-items: center;
  padding: 0 2rem;
}
.nav-inner {
  width: 100%;
  max-width: 960px;
  margin: 0 auto;
  display: flex;
  align-items: center;
  justify-content: space-between;
}
.nav-brand {
  font-size: var(--text-sm);
  font-weight: 500;
  color: var(--text);
  letter-spacing: 0.05em;
  display: inline-flex;
  align-items: center;
  gap: 0.5em;
}
.nav-links {
  display: flex;
  gap: 1.75rem;
}
.nav-links a {
  font-size: var(--text-sm);
  color: var(--text-muted);
  letter-spacing: 0.05em;
  display: inline-flex;
  align-items: center;
  gap: 0.5em;
}
.nav-links a:hover { color: var(--text); text-decoration: none; }
.nav-links a.active { color: var(--teal); }

/* Main content */
main {
  max-width: 960px;
  margin: 0 auto;
  padding: 80px 2rem 4rem;
}

/* Page header */
.page-header {
  margin-bottom: 2rem;
}
.page-header h1 {
  font-size: var(--text-2xl);
  font-weight: 500;
  line-height: 1.2;
  letter-spacing: 0.02em;
  display: inline-flex;
  align-items: center;
  gap: 0.4em;
}
.page-subtitle {
  font-size: var(--text-sm);
  color: var(--text-muted);
  margin-top: 0.5rem;
}

/* Search input */
.search-wrap {
  margin-bottom: 1.5rem;
}
.search-input {
  width: 100%;
  background: var(--surface);
  border: 1px solid var(--border);
  color: var(--text);
  font-family: 'IBM Plex Mono', monospace;
  font-size: var(--text-sm);
  padding: 0.6rem 0.8rem;
  outline: none;
  border-radius: 0;
  letter-spacing: 0.02em;
}
.search-input:focus { border-color: var(--teal); }
.search-input::placeholder { color: var(--text-muted); }

/* Tag filter bar */
.filter-bar {
  display: flex;
  flex-wrap: wrap;
  gap: 0.4rem;
  margin-bottom: 1.5rem;
  align-items: center;
}
.filter-label {
  font-size: var(--text-xs);
  color: var(--text-muted);
  letter-spacing: 0.05em;
  margin-right: 0.25rem;
}
.clear-filters {
  font-size: var(--text-xs);
  color: var(--text-muted);
  letter-spacing: 0.05em;
  cursor: pointer;
  margin-left: 0.5rem;
  text-decoration: underline;
}
.clear-filters:hover { color: var(--text); }

/* Tag pills */
.tag {
  display: inline-block;
  padding: 0.15rem 0.5rem;
  background: var(--tag-bg);
  color: var(--tag-text);
  font-size: var(--text-xs);
  letter-spacing: 0.05em;
  text-transform: lowercase;
  cursor: pointer;
  border: 1px solid transparent;
  font-family: 'IBM Plex Mono', monospace;
  text-decoration: none;
}
.tag:hover { color: var(--text); text-decoration: none; }
.tag.active {
  background: var(--tag-active-bg);
  color: var(--tag-active-text);
}

/* Card grid */
.card-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(280px, 1fr));
  gap: 1rem;
}

/* Card */
.card {
  background: var(--surface);
  border: 1px solid var(--border);
  padding: 1.25rem;
  border-radius: 0;
  transition: border-color 200ms ease;
  display: flex;
  flex-direction: column;
  gap: 0.6rem;
  text-decoration: none;
  color: var(--text);
  min-width: 0;
}
.card:hover { border-color: var(--teal); text-decoration: none; }
.card-title {
  font-size: var(--text-base);
  font-weight: 500;
  line-height: 1.3;
  letter-spacing: 0.02em;
  word-break: break-word;
}
.card-meta {
  font-size: var(--text-xs);
  color: var(--text-muted);
  letter-spacing: 0.05em;
}
.card-excerpt {
  font-size: var(--text-xs);
  color: var(--text-muted);
  line-height: 1.5;
  flex: 1;
  word-break: break-word;
  overflow-wrap: break-word;
}
.card-tags {
  display: flex;
  flex-wrap: wrap;
  gap: 0.3rem;
  margin-top: 0.25rem;
}
.card .tag { cursor: default; }

/* No results */
.no-results {
  font-size: var(--text-sm);
  color: var(--text-muted);
  padding: 2rem 0;
}

/* Item page */
.breadcrumb {
  font-size: var(--text-xs);
  color: var(--text-muted);
  letter-spacing: 0.05em;
  margin-bottom: 1.5rem;
}
.breadcrumb a { color: var(--text-muted); }
.breadcrumb a:hover { color: var(--text); }
.breadcrumb span { margin: 0 0.4em; }

.item-title {
  font-size: var(--text-2xl);
  font-weight: 500;
  line-height: 1.2;
  letter-spacing: 0.02em;
  margin-bottom: 1rem;
  display: flex;
  align-items: flex-start;
  gap: 0.4em;
  word-break: break-word;
  overflow-wrap: break-word;
}
.item-title svg { flex-shrink: 0; margin-top: 0.2em; }

.meta-bar {
  font-size: var(--text-xs);
  color: var(--text-muted);
  letter-spacing: 0.05em;
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 0.4rem;
  margin-bottom: 2rem;
}
.meta-sep { margin: 0 0.2em; }
.source-link {
  font-size: var(--text-xs);
  color: var(--text-muted);
  text-decoration: none;
}
.source-link:hover { text-decoration: underline; }

.item-content h2 {
  font-size: var(--text-sm);
  text-transform: lowercase;
  letter-spacing: 0.1em;
  color: var(--text-muted);
  margin-top: 2.5rem;
  border-bottom: 1px solid var(--border);
  padding-bottom: 0.5rem;
  font-weight: 500;
  display: flex;
  align-items: center;
  gap: 0.4em;
}
.item-content h3 {
  font-size: var(--text-base);
  font-weight: 500;
  margin-top: 1.5rem;
  letter-spacing: 0.02em;
}
.item-content h4, .item-content h5, .item-content h6 {
  font-size: var(--text-sm);
  font-weight: 500;
  margin-top: 1.2rem;
  letter-spacing: 0.02em;
}
.item-content p { margin-top: 0.8rem; word-break: break-word; overflow-wrap: break-word; }
.item-content ul, .item-content ol {
  margin-top: 0.8rem;
  padding-left: 1.5rem;
}
.item-content li { margin-top: 0.3rem; word-break: break-word; overflow-wrap: break-word; }
.item-content table {
  width: 100%;
  border-collapse: collapse;
  margin-top: 1rem;
  font-size: var(--text-xs);
  display: block;
  overflow-x: auto;
  max-width: 100%;
}
.item-content th, .item-content td {
  border: 1px solid var(--border);
  padding: 0.4rem 0.6rem;
  text-align: left;
}
.item-content th {
  background: var(--surface-2);
  color: var(--text-muted);
  letter-spacing: 0.05em;
  text-transform: uppercase;
  font-size: var(--text-xs);
}
.item-content code {
  background: var(--surface-2);
  padding: 0.1em 0.3em;
  font-family: 'IBM Plex Mono', monospace;
  font-size: 0.9em;
  word-break: break-all;
}
.item-content pre {
  background: var(--surface-2);
  border: 1px solid var(--border);
  padding: 1rem;
  overflow-x: auto;
  margin-top: 1rem;
  max-width: 100%;
}
.item-content pre code { background: none; padding: 0; word-break: normal; }
.item-content blockquote {
  border-left: 2px solid var(--border);
  padding-left: 1rem;
  color: var(--text-muted);
  margin-top: 0.8rem;
}
.item-content a { color: var(--teal); text-decoration: underline; }
.item-content a:hover { color: var(--text); text-decoration: underline; }
.item-content strong { font-weight: 600; }
.item-content em { font-style: italic; }
.item-content hr {
  border: none;
  border-top: 1px solid var(--dusk);
  margin: 2rem 0;
}

/* Prev / Next navigation */
.item-nav {
  display: flex;
  justify-content: space-between;
  border-top: 1px solid var(--border);
  padding-top: 1rem;
  margin-top: 3rem;
  font-size: var(--text-sm);
  gap: 1rem;
}
.item-nav a { color: var(--text-muted); }
.item-nav a:hover { color: var(--text); text-decoration: none; }
.item-nav-prev { text-align: left; }
.item-nav-next { text-align: right; }
.item-nav-label {
  font-size: var(--text-xs);
  color: var(--text-muted);
  letter-spacing: 0.05em;
  display: block;
  margin-bottom: 0.2rem;
}

/* Tag page */
.tag-page-header {
  margin-bottom: 2rem;
}
.tag-page-header h1 {
  font-size: var(--text-2xl);
  font-weight: 500;
  letter-spacing: 0.02em;
  display: inline-flex;
  align-items: center;
  gap: 0.4em;
}
.back-link {
  font-size: var(--text-sm);
  color: var(--text-muted);
  display: inline-block;
  margin-top: 1rem;
}
.back-link:hover { color: var(--text); }

/* Search page */
.search-page-header {
  margin-bottom: 1.5rem;
}
.search-page-header h1 {
  font-size: var(--text-2xl);
  font-weight: 500;
  letter-spacing: 0.02em;
  display: inline-flex;
  align-items: center;
  gap: 0.4em;
}
.search-results-count {
  font-size: var(--text-xs);
  color: var(--text-muted);
  letter-spacing: 0.05em;
  margin-bottom: 1rem;
  min-height: 1.2em;
}

/* Tags list (all tags index) */
.tags-list {
  list-style: none;
  display: flex;
  flex-wrap: wrap;
  gap: 0.5rem;
  margin-top: 1rem;
}
.tags-list li {
  display: flex;
  align-items: center;
  gap: 0.3rem;
}
.tag-count {
  font-size: var(--text-xs);
  color: var(--text-muted);
  letter-spacing: 0.05em;
}

/* Responsive */
@media (max-width: 640px) {
  :root {
    --text-xs: 0.75rem;
    --text-sm: 0.85rem;
    --text-base: 1rem;
    --text-lg: 1.15rem;
    --text-xl: 1.3rem;
    --text-2xl: 1.6rem;
  }
  nav {
    position: sticky;
    top: 0;
    height: auto;
    padding: 0.5rem 1rem;
  }
  .nav-inner {
    flex-direction: column;
    align-items: flex-start;
    gap: 0.5rem;
  }
  .nav-links {
    width: 100%;
    gap: 0.75rem;
    flex-wrap: wrap;
  }
  main {
    padding: 1.5rem 1rem 4rem;
  }
  .card-grid {
    grid-template-columns: 1fr;
  }
  .stats-block {
    display: grid;
    grid-template-columns: 1fr 1fr;
    border: 1px solid var(--border);
  }
  .stat-item {
    border-right: none !important;
    border-bottom: 1px solid var(--border);
  }
  .stat-item:nth-child(odd) {
    border-right: 1px solid var(--border) !important;
  }
  .stat-item:nth-child(3),
  .stat-item:nth-child(4) {
    border-bottom: none;
  }
  .meta-bar {
    flex-wrap: wrap;
    gap: 0.4rem;
    font-size: var(--text-sm);
  }
  .key-claims {
    padding: 0.75rem 1rem;
    font-size: var(--text-base);
  }
  .item-content h2 {
    margin-top: 2rem;
  }
  .item-nav {
    flex-direction: column;
    gap: 0.75rem;
  }
  .breadcrumb {
    font-size: var(--text-sm);
  }
  .item-title {
    font-size: var(--text-xl);
  }
  .card {
    padding: 1rem;
  }
  .tag {
    padding: 0.2rem 0.6rem;
  }
  .search-input {
    padding: 0.75rem 1rem;
    font-size: var(--text-base);
  }
}

/* Stats block */
.stats-block { display: flex; border: 1px solid var(--border); margin: 2rem 0; }
.stat-item { flex: 1; padding: 1.25rem; text-align: center; border-right: 1px solid var(--border); }
.stat-item:last-child { border-right: none; }
.stat-number { font-size: var(--text-2xl); color: var(--text); display: block; line-height: 1.2; }
.stat-label { font-size: var(--text-xs); color: var(--text-muted); letter-spacing: 0.05em; display: block; margin-top: 0.25rem; }

/* Key claims block */
.key-claims { background: var(--surface-2); border-left: 2px solid var(--border); padding: 1rem 1.25rem; margin-bottom: 2rem; overflow: hidden; }
.key-claims-label { font-size: var(--text-xs); text-transform: lowercase; letter-spacing: 0.1em; color: var(--text-muted); margin-bottom: 0.75rem; }
.key-claims ol { list-style: none; padding: 0; margin: 0; }
.key-claims li { font-size: var(--text-sm); line-height: 1.6; padding: 0.3rem 0; border-bottom: 1px solid var(--border); word-break: break-word; overflow-wrap: break-word; }
.key-claims li:last-child { border-bottom: none; }
.key-claims a { color: var(--teal); text-decoration: underline; word-break: break-all; }
.key-claims a:hover { color: var(--text); }
.claim-sources { display: inline-flex; flex-wrap: wrap; gap: 0.25em; margin-left: 0.4em; vertical-align: middle; }
.claim-source-link { font-size: var(--text-xs); font-family: 'IBM Plex Mono', monospace; color: var(--teal); text-decoration: none; border: 1px solid var(--teal); padding: 0.1em 0.4em; border-radius: 2px; white-space: nowrap; opacity: 0.8; }
.claim-source-link:hover { opacity: 1; text-decoration: underline; }


/* Relationship type pill */
.rel-pill { display: inline-block; padding: 0.15rem 0.5rem; background: transparent; border: 1px solid var(--border); color: var(--text-muted); font-size: var(--text-xs); letter-spacing: 0.05em; text-transform: lowercase; font-family: 'IBM Plex Mono', monospace; }

/* Related items */
.related-section { margin-top: 2.5rem; }
.related-group { margin-top: 1rem; }
.related-group-label { font-size: var(--text-xs); color: var(--text-muted); letter-spacing: 0.05em; text-transform: lowercase; margin-bottom: 0.5rem; }
.related-entry { display: flex; align-items: baseline; gap: 0.6rem; padding: 0.4rem 0; border-bottom: 1px solid var(--border); font-size: var(--text-sm); flex-wrap: wrap; }
.related-entry:last-child { border-bottom: none; }
.related-entry a { color: var(--teal); word-break: break-word; }
.related-note { color: var(--text-muted); font-size: var(--text-xs); }

/* Thread connector */
.thread-connector { text-align: center; font-size: var(--text-xs); color: var(--dusk); letter-spacing: 0.05em; padding: 0.5rem 0; }

/* Thread card variant */
.thread-card-excerpt { font-size: var(--text-xs); color: var(--text-muted); line-height: 1.5; flex: 1; }

/* Featured sections on landing page */
.landing-desc { font-size: var(--text-sm); color: var(--text-muted); margin: 1.5rem 0; line-height: 1.6; }
.featured-section { margin: 2rem 0; }
.featured-label { font-size: var(--text-xs); color: var(--text-muted); letter-spacing: 0.1em; text-transform: lowercase; margin-bottom: 0.75rem; display: flex; align-items: center; gap: 0.4em; }
.featured-pills { display: flex; flex-wrap: wrap; gap: 0.5rem; }
.thread-pill { display: inline-flex; align-items: center; gap: 0.4rem; padding: 0.3rem 0.75rem; background: var(--surface); border: 1px solid var(--border); color: var(--text); font-size: var(--text-xs); letter-spacing: 0.05em; text-decoration: none; }
.thread-pill:hover { border-color: var(--teal); text-decoration: none; }
.thread-pill-count { color: var(--text-muted); }
.tag-pill-link { display: inline-block; padding: 0.15rem 0.5rem; background: var(--tag-bg); color: var(--tag-text); font-size: var(--text-xs); letter-spacing: 0.05em; text-transform: lowercase; text-decoration: none; font-family: 'IBM Plex Mono', monospace; }
.tag-pill-link:hover { color: var(--text); text-decoration: none; }

/* Search preview on landing */
.search-preview-wrap { position: relative; margin-bottom: 2rem; }
.search-preview-results { background: var(--surface); border: 1px solid var(--border); border-top: none; display: none; }
.search-preview-item { display: flex; justify-content: space-between; align-items: center; padding: 0.5rem 0.8rem; border-bottom: 1px solid var(--border); text-decoration: none; color: var(--text); font-size: var(--text-sm); gap: 1rem; }
.search-preview-item:last-child { border-bottom: none; }
.search-preview-item:hover { background: var(--surface-2); text-decoration: none; }
.search-preview-date { font-size: var(--text-xs); color: var(--text-muted); letter-spacing: 0.05em; flex-shrink: 0; }
.search-see-all { display: block; text-align: right; padding: 0.4rem 0.8rem; font-size: var(--text-xs); color: var(--text-muted); border-top: 1px solid var(--border); text-decoration: none; }
.search-see-all:hover { color: var(--text); text-decoration: none; }

/* Thread filter row */
.thread-filter-row { display: flex; flex-wrap: wrap; gap: 0.4rem; margin-bottom: 1rem; align-items: center; }
.thread-filter-btn { display: inline-block; padding: 0.15rem 0.5rem; background: transparent; border: 1px solid var(--border); color: var(--text-muted); font-size: var(--text-xs); letter-spacing: 0.05em; cursor: pointer; font-family: 'IBM Plex Mono', monospace; text-transform: lowercase; }
.thread-filter-btn.active { background: var(--surface-2); border-color: var(--text); color: var(--text); }

/* Threads listing */
.thread-list { display: flex; flex-direction: column; gap: 0; }
.thread-card-link { text-decoration: none; color: var(--text); display: block; }
.thread-card-link:hover .thread-card { background: var(--surface-2); }
.thread-card { background: var(--surface); border: 1px solid var(--border); padding: 1.5rem 1.75rem 1.75rem; }
.thread-card-title { font-size: var(--text-base); font-weight: 600; margin-bottom: 0.5rem; }
.thread-card-meta { font-size: var(--text-xs); color: var(--text-muted); margin-bottom: 0.75rem; letter-spacing: 0.05em; }
.thread-card-tags { display: flex; flex-wrap: wrap; gap: 0.3rem; margin-bottom: 0.75rem; }
.thread-card-excerpt { font-size: var(--text-xs); color: var(--text-muted); line-height: 1.6; }
.thread-card-hr { border: none; border-top: 1px solid var(--dusk); opacity: 0.4; margin: 1rem 0; }

/* Item type / confidence badges */
.badge { display: inline-block; padding: 0.1rem 0.45rem; font-size: var(--text-xs); letter-spacing: 0.05em; text-transform: lowercase; border: 1px solid transparent; font-family: 'IBM Plex Mono', monospace; }
.badge-synthesis { background: transparent; border-color: var(--dusk); color: var(--dusk); }
.badge-primary { background: transparent; border-color: var(--text-muted); color: var(--text-muted); }
.badge-confidence-high { background: transparent; border-color: #52c496; color: #52c496; }
.badge-confidence-medium { background: transparent; border-color: var(--text-muted); color: var(--text-muted); }
.badge-confidence-low { background: transparent; border-color: #e05252; color: #e05252; }

/* Superseded banner */
.superseded-banner { background: var(--surface-2); border: 1px solid var(--dusk); color: var(--dusk); font-size: var(--text-sm); padding: 0.6rem 1rem; margin-bottom: 1.5rem; line-height: 1.4; }
.superseded-banner a { color: var(--dusk); text-decoration: underline; }

/* Cites / related items */
.cites-section { margin-top: 2.5rem; }
.cites-group-label { font-size: var(--text-xs); color: var(--text-muted); letter-spacing: 0.05em; text-transform: lowercase; margin-bottom: 0.5rem; }
.cites-entry { display: flex; align-items: baseline; gap: 0.6rem; padding: 0.4rem 0; border-bottom: 1px solid var(--border); font-size: var(--text-sm); }
.cites-entry:last-child { border-bottom: none; }
.cites-entry a { color: var(--teal); word-break: break-word; }

/* Version history table */
.versions-section { margin-top: 2.5rem; }
.versions-label { font-size: var(--text-xs); color: var(--text-muted); letter-spacing: 0.05em; text-transform: lowercase; margin-bottom: 0.5rem; }
"""

# ---------------------------------------------------------------------------
# SVG icons — stroke-based, teal (#00C3A5), multiple size variants
# ---------------------------------------------------------------------------

# SVG path data for each icon
_ICON_NOTE_PATHS = (
    '<path d="M9 2H4a1 1 0 0 0-1 1v10a1 1 0 0 0 1 1h8a1 1 0 0 0 1-1V6z"/><path d="M9 2v4h4"/>'
)
_ICON_THREAD_PATHS = (
    '<path d="M6 8a3.5 3.5 0 0 0 5 0l2-2a3.5 3.5 0 0 0-5-5L7 2"/>'
    '<path d="M10 8a3.5 3.5 0 0 0-5 0L3 10a3.5 3.5 0 0 0 5 5l1-1"/>'
)
_ICON_TAG_PATHS = '<path d="M2 2h5.5l6.5 6.5-5.5 5.5L2 7.5V2z"/><circle cx="6" cy="6" r="1"/>'
_ICON_SEARCH_PATHS = '<circle cx="7" cy="7" r="4.5"/><path d="m10.5 10.5 3 3"/>'
_ICON_GITHUB_PATHS = (
    '<path d="M8 1.5C4.41 1.5 1.5 4.41 1.5 8c0 2.87 1.86 5.3 4.44 6.16.32.06.44-.14.44-.31'
    "v-1.09c-1.8.39-2.18-.87-2.18-.87-.3-.75-.72-.95-.72-.95-.59-.4.04-.4.04-.4.65.05 1 .67"
    " 1 .67.58 1 1.53.71 1.9.54.06-.42.23-.71.41-.87-1.44-.16-2.95-.72-2.95-3.2 0-.71.25-1.28"
    ".67-1.74-.07-.16-.29-.82.06-1.71 0 0 .55-.18 1.8.67a6.27 6.27 0 0 1 3.28 0c1.25-.85"
    " 1.8-.67 1.8-.67.35.89.13 1.55.06 1.71.42.46.67 1.03.67 1.74 0 2.49-1.51 3.04-2.96"
    ' 3.2.23.2.44.6.44 1.21v1.8c0 .17.12.37.44.31A6.5 6.5 0 0 0 14.5 8 6.5 6.5 0 0 0 8 1.5z"/>'
)


def _make_svg(paths: str, size: int = 16) -> str:
    """Generate a teal SVG icon at the given pixel size."""
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" '
        f'viewBox="0 0 16 16" fill="none" stroke="#00C3A5" stroke-width="1.5" '
        f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" '
        f'style="flex-shrink:0">{paths}</svg>'
    )


# Nav icons (16px)
ICON_NOTE = _make_svg(_ICON_NOTE_PATHS)
ICON_THREAD = _make_svg(_ICON_THREAD_PATHS)
ICON_TAG = _make_svg(_ICON_TAG_PATHS)
ICON_SEARCH = _make_svg(_ICON_SEARCH_PATHS)
ICON_GITHUB = _make_svg(_ICON_GITHUB_PATHS)

# Page h1 icons (20px)
ICON_NOTE_H1 = _make_svg(_ICON_NOTE_PATHS, 20)
ICON_THREAD_H1 = _make_svg(_ICON_THREAD_PATHS, 20)
ICON_TAG_H1 = _make_svg(_ICON_TAG_PATHS, 20)
ICON_SEARCH_H1 = _make_svg(_ICON_SEARCH_PATHS, 20)

# Section h2 icons (12px)
ICON_NOTE_H2 = _make_svg(_ICON_NOTE_PATHS, 12)
ICON_TAG_H2 = _make_svg(_ICON_TAG_PATHS, 12)
ICON_SEARCH_H2 = _make_svg(_ICON_SEARCH_PATHS, 12)

# Section name → icon mapping for h2 headers
_SECTION_ICONS: dict[str, str] = {
    "Research Question": ICON_SEARCH_H2,
    "Findings": ICON_NOTE_H2,
    "Methodology": ICON_NOTE_H2,
    "Technical Architecture": ICON_NOTE_H2,
    "Implementation Logic": ICON_NOTE_H2,
    "Strategic Choice": ICON_NOTE_H2,
    "Decision Log": ICON_NOTE_H2,
    "Schema": ICON_NOTE_H2,
    "Sources": ICON_TAG_H2,
}

# ---------------------------------------------------------------------------
# HTML helpers
# ---------------------------------------------------------------------------

GOOGLE_FONTS = (
    '<link rel="preconnect" href="https://fonts.googleapis.com">\n'
    '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
    '<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500;600&display=swap" rel="stylesheet">\n'
)


def html_head(title: str, extra_head: str = "") -> str:
    return textwrap.dedent(f"""\
        <!DOCTYPE html>
        <html lang="en">
        <head>
          <meta charset="UTF-8">
          <meta name="viewport" content="width=device-width, initial-scale=1.0">
          <title>{title}</title>
          {GOOGLE_FONTS}  <style>{CSS}</style>
          {extra_head}
        </head>
        <body>
        """)


def html_nav(active: str = "") -> str:
    def _cls(page: str) -> str:
        return ' class="active"' if active == page else ""

    return (
        "<nav>\n"
        '  <div class="nav-inner">\n'
        f'    <a class="nav-brand" href="/Research/">{ICON_NOTE}Research</a>\n'
        '    <div class="nav-links">\n'
        f'      <a href="/Research/all-items.html"{_cls("all-items")}>{ICON_NOTE}All Items</a>\n'
        f'      <a href="/Research/backlog.html"{_cls("backlog")}>{ICON_NOTE}Backlog</a>\n'
        f'      <a href="/Research/knowledge/"{_cls("knowledge")}>{ICON_NOTE}Synthesis</a>\n'
        f'      <a href="/Research/threads.html"{_cls("threads")}>{ICON_THREAD}Threads</a>\n'
        f'      <a href="/Research/themes/"{_cls("themes")}>{ICON_TAG}Themes</a>\n'
        f'      <a href="/Research/synthesis-candidates.html"{_cls("synthesis-candidates")}>{ICON_NOTE}Candidates</a>\n'
        f'      <a href="/Research/search.html"{_cls("search")}>{ICON_SEARCH}Search</a>\n'
        f'      <a href="/Research/graph.html"{_cls("graph")}>{ICON_THREAD}Graph</a>\n'
        '      <a href="https://github.com/davidamitchell/Research"'
        f' target="_blank" rel="noopener">{ICON_GITHUB}GitHub</a>\n'
        "    </div>\n"
        "  </div>\n"
        "</nav>\n"
    )


def html_foot() -> str:
    return "</body>\n</html>\n"


def escape(text: str) -> str:
    """Minimal HTML escaping."""
    return (
        text.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
        .replace("'", "&#39;")
    )


# ---------------------------------------------------------------------------
# Title helpers
# ---------------------------------------------------------------------------


# ---------------------------------------------------------------------------
# Singleton tag filtering
# ---------------------------------------------------------------------------


def filter_singleton_tags(items: list[dict]) -> tuple[set[str], int, int]:
    """Return (tags_to_drop, n_dropped, n_retained_sole).

    For each tag T where count == 1:
      - If the single item carrying T has at least one other tag with count > 1: drop T
      - If ALL of that item's tags have count == 1: retain T (sole tag for navigation)
    """
    tag_counts: Counter[str] = Counter(t for item in items for t in item["tags"])
    singleton_tags = {t for t, c in tag_counts.items() if c == 1}

    tags_to_drop: set[str] = set()
    tags_to_retain: set[str] = set()
    for tag in singleton_tags:
        items_with_tag = [i for i in items if tag in i["tags"]]
        if not items_with_tag:
            continue
        single_item = items_with_tag[0]
        has_non_singleton = any(tag_counts[t] > 1 for t in single_item["tags"] if t != tag)
        if has_non_singleton:
            tags_to_drop.add(tag)
        else:
            tags_to_retain.add(tag)

    return tags_to_drop, len(tags_to_drop), len(tags_to_retain)


# ---------------------------------------------------------------------------
# Source reference parsing and autolinking
# ---------------------------------------------------------------------------


def parse_source_refs(sources_text: str) -> dict[str, str]:
    """Parse Sources section markdown into {display_name: url} dict."""
    refs: dict[str, str] = {}
    if not sources_text:
        return refs
    for m in re.finditer(r"\[([^\]]+)\]\((https://[^)]+)\)", sources_text):
        refs[m.group(1)] = m.group(2)
    for m in re.finditer(r"^[*\-]?\s*(.+?):\s+(https://\S+)", sources_text, re.MULTILINE):
        name = m.group(1).strip("*- []")
        if len(name) < 100 and name:
            refs[name] = m.group(2).rstrip(".,;)")
    return refs


# Existing links and tags: autolinking must never touch text inside these.
_LINK_OR_TAG_RE = re.compile(r"<a\b[^>]*>.*?</a>|<[^>]*>", re.DOTALL | re.IGNORECASE)
_CHAR_REF_RE = re.compile(r"&(?:#\d+|#[xX][0-9a-fA-F]+|\w+);")
# One rendered character: a whole character reference, or a single character.
_RENDERED_CHAR_RE = re.compile(_CHAR_REF_RE.pattern + r"|.", re.DOTALL)
_BARE_URL_RE = re.compile(r"https://[^\s<>\"']+")
# Characters that end a URL, and those that show it is a placeholder, not an address.
_URL_END_CHARS = frozenset("[]>\"'`|\\^")
_URL_PLACEHOLDER_CHARS = frozenset("<{}")
# scheme, host (no credentials), optional port, then path/query and one optional fragment
_VALID_URL_RE = re.compile(
    r"(?i:https?)://(?P<host>[^\W_](?:[\w.-]*\w)?)(?::(?P<port>[0-9]{1,5}))?"
    r"(?:[/?](?:[^\s<>\"`{}|\\^\[\]%#]|%[0-9a-fA-F]{2})*)?"
    r"(?:#(?:[^\s<>\"`{}|\\^\[\]%#]|%[0-9a-fA-F]{2})*)?"
)


def _is_host_text(punycode: str) -> bool:
    """True when an encoded host label decodes to a name that needed the encoding."""
    decoded = punycode.encode("ascii").decode("punycode")
    # Letters, digits, marks and hyphens only, and not all of them ASCII.
    return not decoded.isascii() and all(
        c.isalnum() or c == "-" or unicodedata.category(c)[0] == "M" for c in decoded
    )


def _is_valid_url(url: str) -> bool:
    """True when *url* (unescaped) is an absolute web address that is valid in an href."""
    m = _VALID_URL_RE.fullmatch(url)
    if m is None or int(m["port"] or 0) > 65535:
        return False
    try:
        m["host"].encode("idna")  # refuses empty and over-long labels
        for label in m["host"].lower().split("."):
            if label.startswith("xn--") and not _is_host_text(label[4:]):
                return False
        # A host whose last label is a number has to be an IPv4 address.
        if m["host"].rpartition(".")[2].isdigit():
            IPv4Address(m["host"])
    except ValueError:
        return False
    return True


_URL_SCHEME_RE = re.compile(r"[a-z][a-z0-9+.-]*:", re.IGNORECASE)
# The anchor consolidate_research.yml puts before each item, as the item renderer shows it.
_ANCHOR_RE = re.compile(r"<p>&lt;a (?:name|id)=&quot;([\w.-]+-md)&quot;&gt;&lt;/a&gt;</p>")
# The one HTML tag research items use; any other is text the author wrote, such as List<string>.
_LINE_BREAK_RE = re.compile(r"<br\s*/?>", re.IGNORECASE)


def _close_heading_gaps(state: StateCore) -> None:
    """Lower any heading that skips a level: sections sit under an <h2>, and HTML allows no gap."""
    previous = 2
    for token in state.tokens:
        if token.type == "heading_open":
            previous = min(int(token.tag[1]), previous + 1)
        if token.type in ("heading_open", "heading_close"):
            token.tag = f"h{previous}"


def _item_markdown() -> MarkdownIt:
    """Markdown renderer for item text, and for the master file that copies it.

    What an author can plausibly write (a placeholder address, a type like List<string>, a
    skipped heading level) is shown as text or corrected, so it cannot stop the whole site.
    """
    md = MarkdownIt().enable("table").enable("strikethrough").disable("html_block")
    is_safe_link = md.validateLink

    def is_valid_link(url: str) -> bool:
        if not is_safe_link(url):
            return False
        # Web addresses, addresses on this site and mail are links; any other scheme is text.
        if url.startswith("//"):
            url = "https:" + url
        elif not _URL_SCHEME_RE.match(url):
            url = "https://site.example/" + url
        return url.startswith("mailto:") or _is_valid_url(url)

    def render_tag(tokens: Sequence[Token], idx: int, *_: object) -> str:
        tag = tokens[idx].content
        if tag.startswith("<!--"):
            return ""
        return tag if _LINE_BREAK_RE.fullmatch(tag) else escape(tag)

    render_image = md.renderer.rules["image"]  # type: ignore[attr-defined]

    def render_image_or_text(tokens: Sequence[Token], idx: int, *rest: object) -> str:
        image = tokens[idx]
        return render_image(tokens, idx, *rest) if image.attrs["src"] else escape(image.content)

    md.renderer.rules["image"] = render_image_or_text  # type: ignore[attr-defined]
    md.validateLink = is_valid_link  # type: ignore[method-assign]
    md.renderer.rules["html_inline"] = render_tag  # type: ignore[attr-defined]
    md.core.ruler.push("close_heading_gaps", _close_heading_gaps)
    return md


def _map_plain_text(html_text: str, transform: Callable[[str], str]) -> str:
    """Apply *transform* to the text of *html_text* outside links and tags."""
    result = []
    last_end = 0
    for m in _LINK_OR_TAG_RE.finditer(html_text):
        result.append(transform(html_text[last_end : m.start()]))
        result.append(m.group(0))
        last_end = m.end()
    result.append(transform(html_text[last_end:]))
    return "".join(result)


def _find_text(segment: str, search: str) -> int:
    """Index of *search* in *segment*, never starting or ending inside a character reference."""
    refs = [m.span() for m in _CHAR_REF_RE.finditer(segment)]
    idx = segment.find(search)
    while idx >= 0:
        end = idx + len(search)
        if not any(start < idx < stop or start < end < stop for start, stop in refs):
            return idx
        idx = segment.find(search, idx + 1)
    return -1


def _link_bare_url(match: re.Match, url_to_name: dict[str, str]) -> str:
    """Return *match* (rendered text starting at a bare URL) with its address linked."""
    text = match.group(0)
    chars = _RENDERED_CHAR_RE.findall(text)
    decoded = [unescape(char) for char in chars]
    end = next((i for i, char in enumerate(decoded) if char in _URL_END_CHARS), len(chars))
    if _URL_PLACEHOLDER_CHARS.intersection(decoded[:end]):
        return text
    while end and decoded[end - 1] in ".,;)":
        end -= 1
    url = "".join(decoded[:end])
    if not _is_valid_url(url):
        return text
    label = url_to_name.get(url) or _display_domain(url)
    return f'<a href="{escape(url)}">{escape(label)}</a>' + "".join(chars[end:])


def _display_domain(url: str) -> str:
    """Short label for a bare URL: its domain, or the paper ID for arXiv abstracts."""
    if "arxiv.org" in url:
        arxiv_m = re.search(r"arxiv\.org/abs/(\S+?)(?:\s|$|[,;)])", url)
        if arxiv_m:
            return f"arxiv.org/abs/{arxiv_m.group(1)}"
    m = re.match(r"https?://([^/]+)", url)
    return m.group(1) if m else url


def page_file(label: str) -> str:
    """File name of the page for a tag or theme, whose label may contain a slash (ci/cd)."""
    return label.replace("/", "--") + ".html"


def autolink_html(html: str, source_refs: dict[str, str]) -> str:
    """Replace first unlinked occurrence of each ref name; autolink bare https:// URLs.

    *html* is rendered HTML; *source_refs* maps plain-text names to unescaped URLs.
    A URL that is not a valid address is left as text.
    """
    for name, url in source_refs.items():
        if not name or not _is_valid_url(url):
            continue
        # Rendered text escapes these characters and leaves apostrophes as they are.
        search = escape(name).replace("&#39;", "'")
        link_html = f'<a href="{escape(url)}">{escape(name)}</a>'
        replaced = False

        def link_first(segment: str, search: str = search, link_html: str = link_html) -> str:
            nonlocal replaced
            idx = -1 if replaced else _find_text(segment, search)
            if idx < 0:
                return segment
            replaced = True
            return segment[:idx] + link_html + segment[idx + len(search) :]

        html = _map_plain_text(html, link_first)

    # Reverse URL→name map so bare URLs can display their source title
    url_to_name = {url: name for name, url in source_refs.items() if name and url}
    return _map_plain_text(
        html, lambda segment: _BARE_URL_RE.sub(lambda m: _link_bare_url(m, url_to_name), segment)
    )


def parse_frontmatter(text: str) -> tuple[dict, str]:
    """Split YAML front matter and body. Returns (meta, body)."""
    if not text.startswith("---"):
        return {}, text
    end = text.find("\n---", 3)
    if end == -1:
        return {}, text
    yaml_src = text[3:end].strip()
    body = text[end + 4 :].lstrip("\n")
    try:
        meta = yaml.safe_load(yaml_src) or {}
    except yaml.YAMLError:
        meta = {}
    return meta, body


def extract_themes(meta: dict) -> list[str]:
    """Return normalized themes from frontmatter (themes preferred, ai_themes fallback)."""
    raw_themes = meta.get("themes")
    if not isinstance(raw_themes, list):
        raw_themes = meta.get("ai_themes", [])
    if not isinstance(raw_themes, list):
        return []
    return [str(theme).strip() for theme in raw_themes if str(theme).strip()]


def item_themes(item: dict) -> list[str]:
    """Return normalized themes list from an item dict."""
    themes = item.get("themes") or []
    return themes if isinstance(themes, list) else []


def normalise_tags(raw: object) -> list[str]:
    """Normalise tags field to a list of lowercase strings."""
    if isinstance(raw, list):
        return [str(t).strip().lower() for t in raw if t]
    if isinstance(raw, str):
        return [t.strip().lower() for t in re.split(r"[,\s]+", raw) if t.strip()]
    return []


def slugify(name: str) -> str:
    """Convert a filename stem to a URL slug."""
    s = name.lower()
    s = re.sub(r"[\s\.]+", "-", s)
    s = re.sub(r"[^a-z0-9\-]", "", s)
    s = re.sub(r"-+", "-", s).strip("-")
    return s


def make_unique_slug(
    name: str,
    *,
    used: set[str],
    fallback_prefix: str = "thread",
) -> str:
    """Return a non-empty, unique slug for thread pages."""
    base = slugify(name) or fallback_prefix
    candidate = base
    i = 2
    while candidate in used:
        candidate = f"{base}-{i}"
        i += 1
    used.add(candidate)
    return candidate


def extract_section(body: str, section_name: str) -> str:
    """Extract content of a named ## section from markdown body."""
    lines = body.split("\n")
    in_section = False
    result: list[str] = []
    for line in lines:
        if re.match(r"^##\s+" + re.escape(section_name) + r"\s*$", line):
            in_section = True
            continue
        if in_section:
            if re.match(r"^##\s+", line):
                break
            result.append(line)
    return "\n".join(result).strip()


def extract_sections(body: str) -> dict[str, str]:
    """Extract all tracked sections from the markdown body."""
    sections: dict[str, str] = {}
    # "Research Question" and "Question / Hypothesis" map to the same key
    for name in SECTION_PATTERNS:
        content = extract_section(body, name)
        if content:
            key = "Research Question" if name == "Question / Hypothesis" else name
            if key not in sections:
                sections[key] = content
    return sections


def strip_evidence_map(text: str) -> str:
    """Remove an Evidence Map section appended by tooling."""
    lines = text.split("\n")
    result: list[str] = []
    skip = False
    for line in lines:
        if re.match(r"^##\s+Evidence Map\s*$", line, re.IGNORECASE):
            skip = True
            continue
        if skip and re.match(r"^##\s+", line):
            skip = False
        if not skip:
            result.append(line)
    return "\n".join(result)


def strip_evidence_map_table(text: str) -> str:
    """Strip markdown table that follows a line containing 'Evidence Map'.

    Used before rendering section content so inline Evidence Map tables
    (e.g. inside ## Findings) do not appear as HTML tables on item pages.
    Strips from the Evidence Map heading line through to the last
    consecutive line starting with '|'. Blank lines between the heading
    and the table are also consumed.
    """
    lines = text.split("\n")
    result: list[str] = []
    skip = False
    found_table = False
    for line in lines:
        if not skip and re.search(r"\bEvidence Map\b", line, re.IGNORECASE):
            skip = True
            found_table = False
            continue
        if skip:
            stripped = line.strip()
            if stripped.startswith("|"):
                found_table = True
                continue
            if not stripped and not found_table:
                # Blank line before any table row: keep skipping
                continue
            # Non-blank, non-table line ends the skip
            skip = False
            found_table = False
        result.append(line)
    return "\n".join(result)


# Regex for inline evidence source labels: [inference; source: ...], [fact; source: ...],
# [assumption; source: ...].  Also matches the mid-era form that includes a confidence
# keyword: [inference; confidence: medium; source: ...].
# Only matches the semicolon-source form, not bare [inference] / [fact] / [assumption]
# labels used in older items which have a different meaning in context.
_EVIDENCE_SOURCE_LABEL_RE = re.compile(
    r"\[(?:inference|fact|assumption)(?:;\s*confidence:\s*(?:high|medium|low))?;\s*source:[^\]]+\]\s*",
    re.IGNORECASE,
)

# Regex for the current suffix-style Key Finding citation annotation:
#   ``([inference]; medium confidence; source: URL1; URL2)``
# This trailing parenthetical appears at the end of numbered/bulleted Key Finding items
# and must be stripped so the rendered HTML shows clean claim text with separate citation
# links rather than raw annotation text.
_KEY_FINDING_SUFFIX_RE = re.compile(
    r"\s*\(\[?(?:inference|fact|assumption)\]?;?\s*(?:high|medium|low)\s+confidence;\s*source:[^)]+\)\s*$",
    re.IGNORECASE,
)


def strip_evidence_labels(text: str) -> str:
    """Strip inline ``[type; source: ...]`` evidence labels from markdown section content.

    Three cases handled:

    1. A non-list paragraph line that *starts* with an evidence label is split on label
       boundaries; each non-empty text fragment becomes a ``- `` bullet item so the
       Executive Summary and Analysis sections render as readable lists.

    2. All other lines (list items, headings, table rows, mixed-content lines) have
       embedded ``[type; source: ...]`` labels stripped in-place, leaving the surrounding
       text intact.

    3. Numbered/bulleted list items that end with a suffix-style Key Finding citation
       ``([inference]; medium confidence; source: URL)`` have that trailing annotation
       stripped, leaving only the clean claim text.
    """
    lines = text.split("\n")
    result: list[str] = []
    for line in lines:
        stripped = line.strip()
        # Pass through blank lines, headings, and table rows unchanged.
        if not stripped or stripped.startswith("#") or stripped.startswith("|"):
            result.append(line)
            continue

        # Detect existing list / numbering prefix.
        is_list_item = bool(re.match(r"^\s*(?:[-*+]|\d+\.)\s", line))

        # Paragraph line that begins with an evidence label → convert to bullet list.
        if not is_list_item and _EVIDENCE_SOURCE_LABEL_RE.match(stripped):
            # Collect text segments that fall *after* each label.
            segments: list[str] = []
            last_end = 0
            for m in _EVIDENCE_SOURCE_LABEL_RE.finditer(stripped):
                pre = stripped[last_end : m.start()].strip()
                if pre:
                    segments.append(pre)
                last_end = m.end()
            post = stripped[last_end:].strip()
            if post:
                segments.append(post)
            for seg in segments:
                # Strip any residual nested labels within the segment.
                seg = _EVIDENCE_SOURCE_LABEL_RE.sub("", seg).strip()
                if seg:
                    result.append(f"- {seg}")
        else:
            # List items and inline occurrences: strip prefix labels in-place,
            # then strip any trailing suffix-style Key Finding citation annotation.
            line = _EVIDENCE_SOURCE_LABEL_RE.sub("", line)
            line = _KEY_FINDING_SUFFIX_RE.sub("", line)
            result.append(line)

    return "\n".join(result)


def get_findings_excerpt(item: dict, max_chars: int = 200) -> str:
    """Return a short plain-text excerpt from the Findings section.

    Falls back to Cross-Item Findings for synthesis items.
    An empty or missing Findings section triggers the fallback so that synthesis
    items with no Findings but a populated Cross-Item Findings section still
    produce a readable excerpt.
    """
    findings = item["sections"].get("Findings") or item["sections"].get("Cross-Item Findings", "")
    if not findings:
        return ""
    findings = strip_evidence_map_table(findings)
    # Strip markdown syntax for plain-text preview
    text = re.sub(r"#{1,6}\s+", "", findings)
    text = re.sub(r"\*{1,2}([^*]+)\*{1,2}", r"\1", text)
    text = re.sub(r"`([^`]+)`", r"\1", text)
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    text = re.sub(r"^[-*+]\s+", "", text, flags=re.MULTILINE)
    text = re.sub(r"\s+", " ", text).strip()
    if len(text) > max_chars:
        return text[:max_chars].rstrip() + "…"
    return text


def load_items() -> tuple[list[dict], dict[str, int]]:
    """Load and filter all completed research items.

    Returns (items, exclusion_stats) where exclusion_stats has key
    'meta_infra' with count of excluded files.
    """
    items = []
    excl_meta = 0
    for path in sorted(COMPLETED_DIR.glob("*.md"), reverse=True):
        name = path.name
        if name.lower() == "readme.md":
            continue
        if re.search(r"meta|infra", name, re.IGNORECASE):
            excl_meta += 1
            continue
        try:
            text = path.read_text(encoding="utf-8")
            text = strip_evidence_map(text)
            meta, body = parse_frontmatter(text)
        except Exception as exc:
            print(f"ERROR: failed to parse {path}: {exc}")
            raise SystemExit(1) from exc
        added_raw = meta.get("added")
        if not added_raw:
            continue
        try:
            if isinstance(added_raw, datetime):
                # YAML parsed an ISO 8601 datetime string (e.g. 2026-04-26T06:03:17+00:00)
                added_dt = added_raw if added_raw.tzinfo else added_raw.replace(tzinfo=UTC)
            elif isinstance(added_raw, date):
                # YAML parsed a plain date (legacy format, pre-PR#403)
                added_dt = datetime(added_raw.year, added_raw.month, added_raw.day, tzinfo=UTC)
            elif isinstance(added_raw, str):
                parsed = datetime.fromisoformat(added_raw)
                added_dt = parsed if parsed.tzinfo else parsed.replace(tzinfo=UTC)
            else:
                continue
        except (ValueError, AttributeError):
            continue
        title = str(meta.get("title", path.stem))
        tags = normalise_tags(meta.get("tags", []))
        themes = extract_themes(meta)
        slug = slugify(path.stem)
        sections = extract_sections(body)
        sources_text = extract_section(body, "Sources")
        question = sections.get("Research Question", "")
        thread_field = meta.get("thread", "")
        superseded_by = meta.get("superseded_by") or None
        if superseded_by:
            superseded_by = str(superseded_by).strip()
        supersedes = meta.get("supersedes") or None
        if supersedes:
            supersedes = str(supersedes).strip()
        items.append(
            {
                "slug": slug,
                "filename": name,
                "title": title,
                "added": added_dt,
                "added_str": added_dt.date().isoformat(),
                "tags": tags,
                "themes": themes,
                "sections": sections,
                "_sources_text": sources_text,
                "question": question,
                "question_excerpt": question[:200].strip(),
                "github_url": GITHUB_BASE + name,
                "thread": str(thread_field).strip() if thread_field else "",
                "cites": list(meta.get("cites") or []),
                "related_slugs": list(meta.get("related") or []),
                "superseded_by": superseded_by,
                "supersedes": supersedes,
                "item_type": str(meta.get("item_type") or "primary"),
                "confidence": str(meta.get("confidence") or "medium"),
                "versions": list(meta.get("versions") or []),
                "_kind": "research",
                "page_url": f"/Research/research/{slug}.html",
            }
        )
    # Sort newest-first by full datetime; within the same second the filename
    # provides a stable deterministic tiebreaker.
    items.sort(key=lambda x: (x["added"], x["filename"]), reverse=True)
    return items, {"meta_infra": excl_meta}


def load_metadata() -> dict:
    """Load state/content_metadata.json if present, else return empty dict."""
    path = REPO_ROOT / "state" / "content_metadata.json"
    if not path.exists():
        return {}
    return json.loads(path.read_text(encoding="utf-8"))


def load_knowledge_items() -> list[dict]:
    """Load all synthesis items from Knowledge/*.md.

    Returns items in the same dict shape as load_items() so they can be
    rendered alongside research items.  Each item carries:
      _kind      = "knowledge"
      item_type  = "synthesis" (always)
      page_url   = "/Research/knowledge/<slug>.html"
      question   = the Synthesis Question section (used as excerpt)
    """
    items: list[dict] = []
    if not KNOWLEDGE_DIR.exists():
        return items
    for path in sorted(KNOWLEDGE_DIR.glob("*.md"), reverse=True):
        name = path.name
        if name.startswith("_") or name.lower() == "readme.md":
            continue
        try:
            text = path.read_text(encoding="utf-8")
            meta, body = parse_frontmatter(text)
        except Exception as exc:
            print(f"WARNING: failed to parse {path}: {exc}")
            continue
        # Use synthesised date if present, else fall back to added
        date_raw = meta.get("synthesised") or meta.get("added")
        if not date_raw:
            continue
        try:
            if isinstance(date_raw, datetime):
                added_dt = date_raw if date_raw.tzinfo else date_raw.replace(tzinfo=UTC)
            elif isinstance(date_raw, date):
                added_dt = datetime(date_raw.year, date_raw.month, date_raw.day, tzinfo=UTC)
            elif isinstance(date_raw, str):
                parsed = datetime.fromisoformat(date_raw)
                added_dt = parsed if parsed.tzinfo else parsed.replace(tzinfo=UTC)
            else:
                continue
        except (ValueError, AttributeError):
            continue
        title = str(meta.get("title", path.stem))
        tags = normalise_tags(meta.get("tags", []))
        themes = extract_themes(meta)
        slug = slugify(path.stem)
        sections = extract_sections(body)
        sources_text = extract_section(body, "Source Items")
        # Use Synthesis Question as the question/excerpt field
        question = sections.get("Synthesis Question", "")
        items.append(
            {
                "slug": slug,
                "filename": name,
                "title": title,
                "added": added_dt,
                "added_str": added_dt.date().isoformat(),
                "tags": tags,
                "themes": themes,
                "sections": sections,
                "_sources_text": sources_text,
                "question": question,
                "question_excerpt": question[:200].strip(),
                "github_url": GITHUB_KNOWLEDGE_BASE + name,
                "thread": "",
                "cites": list(meta.get("cites") or meta.get("source_items") or []),
                "related_slugs": list(meta.get("related") or []),
                "superseded_by": None,
                "supersedes": None,
                "item_type": "synthesis",
                "confidence": str(meta.get("confidence") or "medium"),
                "versions": list(meta.get("versions") or []),
                "_kind": "knowledge",
                "page_url": f"/Research/knowledge/{slug}.html",
            }
        )
    items.sort(key=lambda x: (x["added"], x["filename"]), reverse=True)
    return items


def _item_url(item: dict) -> str:
    """Return the canonical page URL for an item (research or knowledge)."""
    return item.get("page_url", f"/Research/research/{item['slug']}.html")


def load_backlog_items() -> list[dict]:
    """Load all items from Research/backlog/, sorted newest-first."""
    items = []
    for path in sorted(BACKLOG_DIR.glob("*.md"), reverse=True):
        if path.name.lower() == "readme.md":
            continue
        try:
            text = path.read_text(encoding="utf-8")
            meta, body = parse_frontmatter(text)
        except Exception as exc:
            print(f"WARNING: failed to parse {path}: {exc}")
            continue
        sections = extract_sections(body)
        question_raw = sections.get("Research Question", "")
        question = re.sub(r"[*_`#\[\]()]", "", question_raw).strip()
        question = question[:200] + "…" if len(question) > 200 else question
        m = re.match(r"(\d{4}-\d{2}-\d{2})", path.stem)
        date_str = m.group(1) if m else ""
        items.append(
            {
                "title": str(meta.get("title", path.stem)),
                "tags": list(meta.get("tags") or []),
                "themes": list(meta.get("themes") or []),
                "priority": str(meta.get("priority", "medium")),
                "date": date_str,
                "question": question,
            }
        )
    return items


def load_links(items: list[dict]) -> dict[str, list[dict]]:
    """Build a map of slug -> list of related items (by shared tags, >= 2 tags)."""
    links: dict[str, list[dict]] = {item["slug"]: [] for item in items}
    for item in items:
        item_tags = set(item["tags"])
        if len(item_tags) < 2:
            continue
        for other in items:
            if other["slug"] == item["slug"]:
                continue
            shared = item_tags & set(other["tags"])
            if len(shared) >= 2:
                links[item["slug"]].append(
                    {"item": other, "shared_tags": sorted(shared), "rel": "related"}
                )
    # Deduplicate and keep top 5 by shared tag count
    for slug in links:
        seen: set[str] = set()
        deduped = []
        for entry in sorted(links[slug], key=lambda e: -len(e["shared_tags"])):
            if entry["item"]["slug"] not in seen:
                seen.add(entry["item"]["slug"])
                deduped.append(entry)
        links[slug] = deduped[:5]
    return links


def _cluster_overlap(slugs_a: set[str], slugs_b: set[str]) -> float:
    """Overlap ratio: |A∩B| / min(|A|, |B|).  Returns 0 when either set is empty."""
    if not slugs_a or not slugs_b:
        return 0.0
    return len(slugs_a & slugs_b) / min(len(slugs_a), len(slugs_b))


def detect_threads(items: list[dict], metadata: dict | None = None) -> list[dict]:
    """Group items into threads.

    Priority:
    1. Items with a matching ``thread`` frontmatter field are grouped together.
    2. Items sharing 3+ named concepts (from content_metadata.json) form
       concept threads.

    Returns a list of thread dicts, each with keys:
      slug, title, items, kind ('explicit' or 'concept'),
      tag_cluster (list), concept_cluster (list)
    """
    threads: list[dict] = []
    used_slugs: set[str] = set()

    # ------------------------------------------------------------------
    # 1. Explicit threads via frontmatter ``thread:`` field
    # ------------------------------------------------------------------
    explicit: dict[str, list[dict]] = {}
    for item in items:
        if item["thread"]:
            explicit.setdefault(item["thread"], []).append(item)
    for name, thread_items in explicit.items():
        if len(thread_items) < 2:
            continue
        thread_items_sorted = sorted(thread_items, key=lambda x: x["added"])
        thread_slug = make_unique_slug(name, used=used_slugs, fallback_prefix="thread")
        threads.append(
            {
                "slug": thread_slug,
                "title": name,
                "items": thread_items_sorted,
                "kind": "explicit",
                "tag_cluster": [],
                "concept_cluster": [],
            }
        )

    # ------------------------------------------------------------------
    # 2. Concept-based threads
    # ------------------------------------------------------------------
    if metadata:
        threads.extend(detect_concept_threads(items, metadata, threads, used_slugs=used_slugs))

    threads.sort(key=lambda t: -len(t["items"]))
    return threads


def detect_concept_threads(
    items: list[dict],
    metadata: dict,
    existing_threads: list[dict],
    used_slugs: set[str] | None = None,
) -> list[dict]:
    """Detect threads based on shared named concepts from content_metadata.json.

    Clusters items that share >= 3 named concepts, after filtering out
    high-frequency concepts (appearing in > 25% of items).  Skips clusters
    that are >= 75% covered by an already-accepted thread.
    """
    meta_items = metadata.get("items", {})
    n_items = max(len(items), 1)
    high_freq_threshold = max(3, int(n_items * 0.25))

    # Concepts that are structural/boilerplate artifacts rather than topical signals
    _blocklist: frozenset[str] = frozenset(
        {
            "et al",
            "executive summary",
            "key findings",
            "current corpus",
            "research question",
            "github actions",
        }
    )

    # Collect concept frequency across the corpus
    all_concept_counts: Counter = Counter()
    item_concepts_raw: dict[str, list[str]] = {}
    for item in items:
        slug = item["slug"]
        concepts = [
            c for c in meta_items.get(slug, {}).get("named_concepts", []) if c not in _blocklist
        ]
        item_concepts_raw[slug] = concepts
        all_concept_counts.update(concepts)

    # Retain only concepts appearing rarely enough to be distinctive
    distinctive: set[str] = {
        c for c, cnt in all_concept_counts.items() if cnt <= high_freq_threshold
    }

    # Build filtered concept sets per item
    item_filtered: dict[str, set[str]] = {
        item["slug"]: set(item_concepts_raw[item["slug"]]) & distinctive for item in items
    }

    # Only consider items that have at least 3 distinctive concepts
    candidates = [item for item in items if len(item_filtered[item["slug"]]) >= 3]

    # Generate candidate clusters (seed-based, same logic as tag threads)
    candidate_clusters: list[list[dict]] = []
    for item in candidates:
        seed_concepts = item_filtered[item["slug"]]
        cluster = [item]
        for other in candidates:
            if other["slug"] == item["slug"]:
                continue
            if len(seed_concepts & item_filtered[other["slug"]]) >= 3:
                cluster.append(other)
        if len(cluster) >= 3:
            candidate_clusters.append(cluster)

    # Build slug-sets for existing threads to avoid duplication
    existing_slugsets: list[set[str]] = [
        {it["slug"] for it in t["items"]} for t in existing_threads
    ]

    # Deduplicate: skip if 75%+ overlap with existing thread or already-accepted concept cluster
    candidate_clusters.sort(key=lambda c: -len(c))
    accepted_slugsets: list[set[str]] = []
    accepted_clusters: list[list[dict]] = []
    for cluster in candidate_clusters:
        cluster_slugs = {c["slug"] for c in cluster}
        if any(_cluster_overlap(cluster_slugs, e) >= 0.75 for e in existing_slugsets):
            continue
        if any(_cluster_overlap(cluster_slugs, a) >= 0.75 for a in accepted_slugsets):
            continue
        accepted_clusters.append(cluster)
        accepted_slugsets.append(cluster_slugs)

    # Build thread dicts
    concept_threads: list[dict] = []
    used = used_slugs if used_slugs is not None else set()
    for cluster in accepted_clusters:
        cluster_sorted = sorted(cluster, key=lambda x: x["added"])
        all_concepts_in_cluster: list[str] = []
        for c in cluster:
            all_concepts_in_cluster.extend(item_filtered[c["slug"]])
        top_concepts = [c for c, _ in Counter(all_concepts_in_cluster).most_common(3)]
        thread_title = " / ".join(top_concepts)
        thread_slug = make_unique_slug(thread_title, used=used, fallback_prefix="concept-thread")
        concept_threads.append(
            {
                "slug": thread_slug,
                "title": thread_title,
                "items": cluster_sorted,
                "kind": "concept",
                "tag_cluster": [],
                "concept_cluster": top_concepts,
            }
        )

    return concept_threads


def detect_shared_sources(items: list[dict]) -> dict[str, list[dict]]:
    """Group items that cite the same GitHub source URL (by filename stem)."""
    source_map: dict[str, list[dict]] = {}
    for item in items:
        stem = Path(item["filename"]).stem
        source_map.setdefault(stem, []).append(item)
    return {k: v for k, v in source_map.items() if len(v) > 1}


# ---------------------------------------------------------------------------
# Card HTML component
# ---------------------------------------------------------------------------


def render_card(item: dict) -> str:
    """Render a research or synthesis item card.

    The item's ``page_url`` field (set by load_items / load_knowledge_items) is
    used for the href.  Research items link to ``/Research/research/`` and
    knowledge items link to ``/Research/knowledge/``.
    """
    # Prefer themes (canonical vocabulary) for badges; fall back to tags for
    # legacy items that pre-date the themes migration.
    display_slugs = item_themes(item) or item["tags"]
    # Spans, not anchors: the whole card is already an <a>, and HTML forbids an <a> inside
    # an <a>. Browsers respond by splitting the card into separate pieces.
    tags_html = "".join(f'<span class="tag">{escape(t)}</span>' for t in display_slugs)
    excerpt = item["question_excerpt"]
    if len(item["question"]) > 200:
        excerpt = excerpt.rstrip() + "…"
    item_type = item.get("item_type", "primary")
    synthesis_badge = (
        '<span class="badge badge-synthesis">synthesis</span> ' if item_type == "synthesis" else ""
    )
    superseded_by = item.get("superseded_by")
    superseded_attr = ' data-superseded="true"' if superseded_by else ""
    href = _item_url(item)
    return (
        f'<a class="card" href="{href}"'
        f' data-title="{escape(item["title"].lower())}"'
        f' data-question="{escape(item["question_excerpt"].lower())}"'
        f' data-tags="{escape(",".join(display_slugs))}"'
        f"{superseded_attr}>\n"
        f'  <div class="card-title">{escape(item["title"])}{synthesis_badge}</div>\n'
        f'  <div class="card-meta">{item["added_str"]}</div>\n'
        f'  <div class="card-tags">{tags_html}</div>\n'
        f'  <div class="card-excerpt">{escape(excerpt)}</div>\n'
        f"</a>\n"
    )


def render_backlog_card(item: dict) -> str:
    """Render a non-linkable card for a Research/backlog/ item."""
    title = escape(item.get("title", "Untitled"))
    question = escape(item.get("question", ""))
    tags_html = "".join(
        f'<span class="tag">{escape(t)}</span>'
        for t in (item.get("themes") or item.get("tags") or [])
    )
    priority = item.get("priority", "medium")
    date_str = escape(item.get("date", ""))
    priority_colour = {"high": "#e05252", "medium": "#e09a52", "low": "#52a0e0"}.get(
        priority, "#999"
    )
    priority_badge = (
        f'<span style="font-size:var(--text-xs);color:{priority_colour};'
        f'letter-spacing:0.05em;margin-left:0.5rem">{escape(priority)}</span>'
    )
    return f"""\
<div class="card">
  <div class="card-title">{title}{priority_badge}</div>
  <div class="card-meta">{date_str}</div>
  <div class="card-tags">{tags_html}</div>
  <div class="card-excerpt">{question}</div>
</div>
"""


# ---------------------------------------------------------------------------
# Shared JS snippets
# ---------------------------------------------------------------------------

SEARCH_MATCH_UTILS_JS = (
    (Path(__file__).parent / "search" / "src" / "search-match.js")
    .read_text(encoding="utf-8")
    .replace("export ", "")
    + """
function debounce(fn, waitMs) {
  var timer = null;
  return function() {
    var args = arguments;
    var self = this;
    if (timer) clearTimeout(timer);
    timer = setTimeout(function() { fn.apply(self, args); }, waitMs);
  };
}
"""
)


BROWSE_JS = (
    SEARCH_MATCH_UTILS_JS
    + """
(function() {
  var cards = Array.from(document.querySelectorAll('.card'));
  var tagBtns = Array.from(document.querySelectorAll('.filter-bar .tag'));
  var searchInput = document.getElementById('search-input');
  var clearBtn = document.getElementById('clear-filters');
  var noResults = document.getElementById('no-results');
  var activeTags = new Set();

  function getParams() {
    var params = new URLSearchParams(window.location.search);
    var t = params.get('tags');
    var q = params.get('q') || '';
    return { tags: t ? t.split(',').filter(Boolean) : [], q: q };
  }

  function setParams() {
    var params = new URLSearchParams();
    if (activeTags.size > 0) params.set('tags', Array.from(activeTags).join(','));
    var q = searchInput.value.trim();
    if (q) params.set('q', q);
    var str = params.toString();
    var url = window.location.pathname + (str ? '?' + str : '');
    history.replaceState(null, '', url);
  }

  function applyFilters() {
    var q = searchInput.value.trim();
    var anyVisible = false;
    var scores = new Map();
    cards.forEach(function(card) {
      var cardTags = card.dataset.tags ? card.dataset.tags.split(',') : [];
      var tagMatch = activeTags.size === 0 || Array.from(activeTags).some(function(t) {
        return cardTags.indexOf(t) !== -1;
      });
      var searchBlob = (card.dataset.title || '') + ' '
        + (card.dataset.question || '') + ' '
        + cardTags.join(' ');
      var score = q ? scoreSearchMatch(q, searchBlob) : 0;
      scores.set(card, score);
      var textMatch = !q || score > 0;
      var visible = tagMatch && textMatch;
      card.style.display = visible ? '' : 'none';
      if (visible) anyVisible = true;
    });
    // Highest score first while searching; original (date) order otherwise.
    cards
      .map(function(card, index) { return { card: card, index: index }; })
      .sort(function(a, b) {
        return (scores.get(b.card) - scores.get(a.card)) || (a.index - b.index);
      })
      .forEach(function(entry) { entry.card.parentNode.appendChild(entry.card); });
    var filtersActive = activeTags.size > 0 || q.length > 0;
    if (noResults) noResults.style.display = (filtersActive && !anyVisible) ? '' : 'none';
    if (clearBtn) clearBtn.style.display = activeTags.size > 0 ? '' : 'none';
    tagBtns.forEach(function(btn) {
      btn.classList.toggle('active', activeTags.has(btn.dataset.tag));
    });
    setParams();
  }

  var init = getParams();
  init.tags.forEach(function(t) { activeTags.add(t); });
  searchInput.value = init.q;

  tagBtns.forEach(function(btn) {
    btn.addEventListener('click', function() {
      var t = btn.dataset.tag;
      if (activeTags.has(t)) activeTags.delete(t);
      else activeTags.add(t);
      applyFilters();
    });
  });

  if (clearBtn) {
    clearBtn.addEventListener('click', function() {
      activeTags.clear();
      applyFilters();
    });
  }

  searchInput.addEventListener('input', debounce(applyFilters, 120));
  applyFilters();
})();
"""
)

SEARCH_JS = "(function(){window.__RESEARCH_SEARCH_PAGE__='full';})();"
LANDING_SEARCH_JS = "(function(){window.__RESEARCH_SEARCH_PAGE__='landing';})();"

# ---------------------------------------------------------------------------
# Page generators
# ---------------------------------------------------------------------------


def build_landing(items: list[dict], threads: list[dict]) -> str:
    """Generate docs/index.html — landing page."""
    count = len(items)
    all_tags_flat: list[str] = []
    for item in items:
        all_tags_flat.extend(item["tags"])
    tag_count = len(set(all_tags_flat))
    all_tags: Counter[str] = Counter(all_tags_flat)
    thread_count = len(threads)

    # Stats block
    stats_html = (
        f'<div class="stats-block">'
        f'<div class="stat-item"><span class="stat-number">{count}</span>'
        f'<span class="stat-label">items</span></div>'
        f'<div class="stat-item"><span class="stat-number">{tag_count}</span>'
        f'<span class="stat-label">tags</span></div>'
        f'<div class="stat-item"><span class="stat-number">{thread_count}</span>'
        f'<span class="stat-label">threads</span></div>'
        f"</div>"
    )

    # Thread pills (top 8 by size)
    thread_pills = ""
    for t in threads[:8]:
        thread_pills += (
            f'<a class="thread-pill" href="/Research/threads/{t["slug"]}.html">'
            f"{escape(t['title'])}"
            f' <span class="thread-pill-count">{len(t["items"])}</span>'
            f"</a>"
        )

    # Tag pills (top 20 by frequency)
    tag_pills = ""
    for tag, _ in all_tags.most_common(20):
        tag_pills += (
            f'<a class="tag-pill-link tag" href="/Research/tags/{quote(page_file(tag))}">'
            f"{escape(tag)}</a>"
        )

    return (
        html_head("Research", extra_head="")
        + html_nav()
        + f"""\
<main>
  <div class="page-header">
    <h1>{ICON_NOTE_H1}Research</h1>
    <p class="page-subtitle">notes, findings, and threads</p>
  </div>
  {stats_html}
  <div class="search-preview-wrap">
    <input id="landing-search" class="search-input" type="text"
           placeholder="search research items…" autocomplete="off">
    <div id="landing-search-status" class="search-results-count"></div>
    <div id="landing-search-results" class="search-preview-results"></div>
  </div>
  <div class="featured-section">
    <div class="featured-label">{ICON_THREAD}threads</div>
    <div class="featured-pills">{thread_pills}</div>
  </div>
  <div class="featured-section">
    <div class="featured-label">{ICON_TAG}topics</div>
    <div class="featured-pills">{tag_pills}</div>
  </div>
  <div class="featured-section" style="margin-top:2.5rem;border-top:1px solid var(--border);padding-top:2rem">
    <div class="featured-label">{ICON_NOTE}more</div>
    <div class="featured-pills">
      <a class="thread-pill" href="/Research/all-items.html">{ICON_NOTE}All Items
        <span class="thread-pill-count">{count}</span></a>
      <a class="thread-pill" href="/Research/research-master.html">{ICON_NOTE}Research Master</a>
    </div>
  </div>
</main>
<script>{LANDING_SEARCH_JS}</script>
<script type="module" src="/Research/assets/search-runtime.js"></script>
"""
        + html_foot()
    )


def build_browse(items: list[dict]) -> str:
    """Generate docs/browse.html — filterable research card grid."""
    all_themes: set[str] = set()
    for item in items:
        all_themes.update(item_themes(item))
    sorted_themes = sorted(all_themes)

    tag_btns = "".join(
        f'<button class="tag" data-tag="{escape(t)}">{escape(t)}</button>' for t in sorted_themes
    )
    cards_html = "".join(render_card(item) for item in items)
    count = len(items)

    return (
        html_head("Browse — Research")
        + html_nav()
        + f"""\
<main>
  <div class="page-header">
    <h1>{ICON_NOTE_H1}Browse</h1>
    <p class="page-subtitle">{count} items</p>
  </div>
  <div class="search-wrap">
    <input id="search-input" class="search-input" type="text"
           placeholder="search by title or question…" autocomplete="off">
  </div>
  <div class="filter-bar">
    <span class="filter-label">themes:</span>
    {tag_btns}
    <span id="clear-filters" class="clear-filters" style="display:none">clear</span>
  </div>
  <div class="card-grid">
    {cards_html}
  </div>
  <div id="no-results" class="no-results" style="display:none">No matching items.</div>
</main>
<script>{BROWSE_JS}</script>
"""
        + html_foot()
    )


def build_all_items_page(items: list[dict]) -> str:
    """Generate docs/all-items.html — complete list of all items.

    Args:
        items: Research items already sorted newest-first (as returned by load_items).
               This function does not perform any sorting.
    """
    cards_html = "".join(render_card(item) for item in items)
    count = len(items)

    return (
        html_head("All Items — Research")
        + html_nav()
        + f"""\
<main>
  <div class="page-header">
    <h1>{ICON_NOTE_H1}All Items</h1>
    <p class="page-subtitle">{count} completed research items, newest first</p>
  </div>
  <div class="search-wrap">
    <input id="search-input" class="search-input" type="text"
           placeholder="search by title or question…" autocomplete="off">
  </div>
  <div class="card-grid">
    {cards_html}
  </div>
  <div id="no-results" class="no-results" style="display:none">No matching items.</div>
</main>
<script>{BROWSE_JS}</script>
"""
        + html_foot()
    )


def build_backlog_page(items: list[dict]) -> str:
    """Generate docs/backlog.html — outstanding research questions."""
    cards_html = "".join(render_backlog_card(item) for item in items)
    count = len(items)
    return (
        html_head("Backlog — Research")
        + html_nav("backlog")
        + f"""\
<main>
  <div class="page-header">
    <h1>{ICON_NOTE_H1}Backlog</h1>
    <p class="page-subtitle">{count} outstanding research question{"s" if count != 1 else ""}</p>
  </div>
  <div class="card-grid">
    {cards_html}
  </div>
</main>
"""
        + html_foot()
    )


def build_knowledge_index_page(items: list[dict]) -> str:
    """Generate docs/knowledge/index.html — synthesis items index."""
    cards_html = "".join(render_card(item) for item in items)
    count = len(items)
    empty_html = (
        '<p style="color:var(--text-muted);font-size:var(--text-sm)">'
        "No synthesis items yet. Run the Synthesis Loop workflow to create one."
        "</p>"
        if count == 0
        else ""
    )
    return (
        html_head("Synthesis — Research")
        + html_nav("knowledge")
        + f"""\
<main>
  <div class="page-header">
    <h1>{ICON_NOTE_H1}Synthesis</h1>
    <p class="page-subtitle">{count} cross-item synthesis item{"s" if count != 1 else ""}</p>
    <p class="page-subtitle" style="font-size:var(--text-sm);color:var(--text-muted)">
      Synthesis items integrate findings across multiple completed research items.
      Use the Synthesis Loop workflow to produce new ones.
    </p>
  </div>
  {empty_html}
  <div class="card-grid">
    {cards_html}
  </div>
</main>
"""
        + html_foot()
    )


def build_research_master_page() -> str:
    """Generate docs/research-master.html from Research/Research_Master.md.

    Reads RESEARCH_MASTER_MD from the filesystem and renders it as HTML.
    The Table of Contents section is stripped before rendering to reduce page
    size and DOM element count.  Deprecated ``<a name="...">`` anchors are
    converted to the HTML5 ``<a id="...">`` form.  No JavaScript is emitted.
    """
    md_text = RESEARCH_MASTER_MD.read_text(encoding="utf-8")

    # Strip the TOC section (## Table of Contents ... --- separator) to reduce
    # page size and DOM element count.
    md_text = re.sub(
        r"## Table of Contents\n\n(?:\* [^\n]+\n)+\n---\n\n",
        "",
        md_text,
    )

    # The rest of the file is item text, so only these anchors come through as HTML, each once.
    seen: set[str] = set()

    def restore_anchor(m: re.Match) -> str:
        if m[1] in seen:
            return m[0]
        seen.add(m[1])
        return f'<p><a id="{m[1]}"></a></p>'

    body_html = _ANCHOR_RE.sub(restore_anchor, _item_markdown().render(md_text))
    return (
        html_head(
            "Research Master — Research",
            extra_head=(
                "<style>"
                ".research-master-content { max-width: 860px; }"
                ".research-master-content h2 { font-size: var(--text-xl); font-weight: 500;"
                " margin-top: 2.5rem; margin-bottom: 0.75rem; padding-top: 0.5rem; }"
                ".research-master-content h3 { font-size: var(--text-lg); font-weight: 500;"
                " margin-top: 1.5rem; margin-bottom: 0.5rem; }"
                ".research-master-content ul { list-style: disc; padding-left: 1.5rem;"
                " margin-top: 0.5rem; }"
                ".research-master-content ul li { margin-bottom: 0.2rem;"
                " font-size: var(--text-sm); }"
                ".research-master-content a { color: var(--teal); text-decoration: underline; }"
                ".research-master-content a:hover { color: var(--text); }"
                ".research-master-content p { margin-top: 0.75rem; font-size: var(--text-sm); }"
                ".research-master-content hr { border: none; border-top: 1px solid var(--border);"
                " margin: 2rem 0; }"
                ".research-master-content table { border-collapse: collapse; width: 100%;"
                " margin-top: 1rem; font-size: var(--text-xs); }"
                ".research-master-content th, .research-master-content td"
                " { border: 1px solid var(--border); padding: 0.4rem 0.6rem;"
                " text-align: left; }"
                ".research-master-content strong { font-weight: 600; }"
                ".research-master-content code { background: var(--surface-2);"
                " padding: 0.1em 0.3em; font-family: 'IBM Plex Mono', monospace;"
                " font-size: 0.9em; }"
                "</style>"
            ),
        )
        + html_nav()
        + f"""\
<main>
  <div class="page-header">
    <h1>{ICON_NOTE_H1}Research Master</h1>
    <p class="page-subtitle">complete research index with findings —
      <a href="{RESEARCH_MASTER_GITHUB_URL}" target="_blank" rel="noopener"
         style="color:var(--teal);text-decoration:underline">view source on GitHub →</a>
    </p>
  </div>
  <div class="research-master-content item-content">
    {body_html}
  </div>
</main>
"""
        + html_foot()
    )


def _render_claim(text: str) -> str:
    """Render a single claim string, converting markdown links to <a> tags."""

    # Convert [title](url) markdown links to anchor tags without a full md parse
    def _link_repl(m: re.Match) -> str:
        title = m.group(1)
        url = m.group(2)
        if not _is_valid_url(url):
            return escape(m.group(0))
        return f'<a href="{escape(url)}">{escape(title)}</a>'

    # First escape HTML entities in the plain text portions, then apply links
    # We do this by splitting on link patterns, escaping non-link parts
    parts = []
    last = 0
    for m in re.finditer(r"\[([^\]]+)\]\((https?://(?:[^()]|\([^()]*\))*)\)", text):
        parts.append(escape(text[last : m.start()]))
        parts.append(_link_repl(m))
        last = m.end()
    parts.append(escape(text[last:]))
    return "".join(parts)


def _extract_citation_label(display_name: str, url: str) -> str:
    """Extract a short ``Author (Year)`` label from a source display name and URL.

    Tries patterns in priority order, then falls back to the display-name's
    first capitalised word, then to the registrable domain from the URL.

    Handled patterns (examples → output):
    - ``"(Zheng et al., 2023)"``                         → ``Zheng et al. (2023)``
    - ``"(Brooks, 1975)"``                               → ``Brooks (1975)``
    - ``"Friston, K. et al. (2022). Title"``             → ``Friston et al. (2022)``
    - ``"Seth, A.K. (2021). Title"``                     → ``Seth (2021)``
    - ``"Adams et al. (2023). Title"``                   → ``Adams et al. (2023)``
    - ``"Smith and Jones (2021) Title"``                 → ``Smith and Jones (2021)``
    - ``"Brynjolfsson, Li and Raymond (2023) Title"``    → ``Brynjolfsson et al. (2023)``
    - ``"RAPTOR (2024)"`` / ``"Brooks (1975)"``          → ``RAPTOR (2024)``
    - ``"Bank for International Settlements (BIS): …"``  → ``BIS (year or n.d.)``
    - ``"IAASB: Technology papers (2023–2025)"``         → ``IAASB (2023)``
    - ``"SQLite docs"``                                  → ``SQLite (n.d.)``
    - ``"learn.microsoft.com/…"``                        → ``Microsoft (n.d.)``
    """
    name = display_name.strip()

    # ── 1. et al. inside parens anywhere: (Surname et al., YYYY)
    m = re.search(r"\(([A-Z][A-Za-zÀ-ÿ\-]+)\s+et\s+al\.?,?\s*(\d{4})\)", name)
    if m:
        return f"{m.group(1)} et al. ({m.group(2)})"

    # ── 2. Single surname + year inside parens anywhere: (Surname, YYYY)
    m = re.search(r"\(([A-Z][A-Za-zÀ-ÿ\-]+),\s*(\d{4})\)", name)
    if m:
        return f"{m.group(1)} ({m.group(2)})"

    # ── 3. "Surname, Initials. et al. (YYYY)" at start
    #   e.g. "Friston, K. et al. (2022). Title"
    m = re.match(r"([A-Z][A-Za-zÀ-ÿ\-]+),\s+[A-Z][A-Za-z.]*\.?\s+et\s+al\.?\s*\((\d{4})\)", name)
    if m:
        return f"{m.group(1)} et al. ({m.group(2)})"

    # ── 4. "Surname, Initials. (YYYY)" at start — single author with initials
    #   e.g. "Seth, A.K. (2021). Title", "Manchak, JB (2025). Title"
    m = re.match(r"([A-Z][A-Za-zÀ-ÿ\-]+),\s+[A-Z][A-Za-z.]*\.?\s*\((\d{4})\)", name)
    if m:
        return f"{m.group(1)} ({m.group(2)})"

    # ── 5. "Surname et al. (YYYY)" at start (no initials, year outside parens)
    #   e.g. "Adams et al. (2023). Title", "Zheng et al. (2023) Title"
    m = re.match(r"([A-Z][A-Za-zÀ-ÿ\-]+)\s+et\s+al\.?\s*\((\d{4})\)", name)
    if m:
        return f"{m.group(1)} et al. ({m.group(2)})"

    # ── 5b. Listed authors at start: "A and B (YYYY)", "A & B (YYYY)", "A, B and C (YYYY)"
    #   Two authors keep both surnames; three or more become "A et al." (inline-citation rule).
    surname = r"[A-Z][A-Za-zÀ-ÿ\-']+"
    m = re.match(
        rf"({surname})((?:,\s+{surname})*),?\s+(and|&)\s+({surname})\s+\((\d{{4}})\)", name
    )
    if m:
        if m.group(2):
            return f"{m.group(1)} et al. ({m.group(5)})"
        # Keep "&" as written: it marks an organisation name ("Bain & Company")
        return f"{m.group(1)} {m.group(3)} {m.group(4)} ({m.group(5)})"

    # ── 6. "Word (YYYY)" — identifier or short org name followed by bare year in parens
    #   e.g. "RAPTOR (2024)", "Brooks (1975)", "Anthropic (2022)"
    m = re.search(r"([A-Z][A-Za-z0-9\-]+)\s+\((\d{4})\)", name)
    if m:
        return f"{m.group(1)} ({m.group(2)})"

    # ── 7. "Full Name (ACRONYM): …" — extract acronym from parens before colon
    #   e.g. "Bank for International Settlements (BIS): Title (2024)"
    m = re.search(r"\(([A-Z]{2,8})\)\s*:", name)
    if m:
        acronym = m.group(1)
        year_m = re.search(r"\b(\d{4})\b", name)
        year = year_m.group(1) if year_m else None
        return f"{acronym} ({year})" if year else f"{acronym} (n.d.)"

    # ── 8. "OrgName: description …" or "OrgName – title …" — org before separator
    #   e.g. "IAASB: Technology papers (2023–2025)", "McKinsey: Report title"
    #   e.g. "Ke et al. — LightGBM paper (2017)", "DORA — State of DevOps 2024"
    #   Cap at 35 chars to avoid matching sentence-initial text as an org name.
    #   Allow at most one period (covers "et al." abbreviation but blocks initials).
    m = re.match(r"^(.{2,35}?)\s*(?::\s+|\s+[–—]\s+)", name)
    if m:
        org = m.group(1).strip(" -–—")
        if re.match(r"^[A-Z]", org) and org.count(".") <= 1 and 2 <= len(org) <= 35:
            year_m = re.search(r"\b(\d{4})\b", name)
            year = year_m.group(1) if year_m else None
            return f"{org} ({year})" if year else f"{org} (n.d.)"

    # ── Fallback 1a: all-caps acronym at start of display name (e.g. IEEE, FICO, APRA).
    #   Boundary allows space, comma, colon, dash, or end-of-string so "DORA, title"
    #   and "IEEE 2025" both match while "IEEEsome" (no separator) does not.
    if name:
        acronym_m = re.match(r"^([A-Z]{2,10})(?:[\s,\-:;(]|$)", name)
        if acronym_m:
            org = acronym_m.group(1)
            year_m = re.search(r"\b(\d{4})\b", name)
            year = year_m.group(1) if year_m else None
            return f"{org} ({year})" if year else f"{org} (n.d.)"

    # ── Fallback 1b: first capitalised word from the display name.
    #   Preserves original casing (e.g. "SQLite" not "Sqlite", "OpenAI" not "Openai").
    #   Only fires when the word is >= 5 chars to avoid meaningless single-word labels.
    if name:
        cap_word = re.match(r"^([A-Z][A-Za-z0-9]{4,25})", name)
        if cap_word:
            org = cap_word.group(1)
            year_m = re.search(r"\b(\d{4})\b", name)
            year = year_m.group(1) if year_m else None
            return f"{org} ({year})" if year else f"{org} (n.d.)"

    # ── Fallback 1c: last capitalised word before a bare year at the end of the string.
    #   Covers "Description — Publisher YEAR" patterns where the publisher is short.
    #   e.g. "Knowledge graphs intersection — Springer 2024" → "Springer (2024)".
    m = re.search(r"([A-Z][A-Za-z0-9]{3,25})\s+(\d{4})\s*$", name)
    if m:
        return f"{m.group(1)} ({m.group(2)})"

    # ── Fallback 2: registrable domain from the URL.
    #   Handles country-code second-level domains (.co.uk, .gov.au, .ac.uk, etc.)
    #   so that e.g. bankofengland.co.uk → "Bankofengland" not "Co".
    host_m = re.search(r"https?://([^/]+)", url)
    if host_m:
        host = host_m.group(1)
        parts = host.split(".")
        cc_tlds = {"uk", "au", "nz", "jp", "in", "br", "de", "fr", "ca", "za", "sg", "eu"}
        cc_slds = {"co", "gov", "org", "net", "edu", "ac", "govt", "com", "ltd", "sch"}
        if len(parts) >= 3 and parts[-1] in cc_tlds and parts[-2] in cc_slds:
            org = parts[-3]
        elif len(parts) >= 2:
            org = parts[-2]
        else:
            org = parts[0]
        return f"{org.capitalize()} (n.d.)"
    return "Source (n.d.)"


def _render_source_links(sources: list[str], url_to_label: dict[str, str] | None = None) -> str:
    """Render inline citation links conforming to the inline-citation skill.

    Each source is rendered as ``<a href="URL">Author (Year)</a>`` using the
    label from *url_to_label* when available, otherwise falling back to a
    domain-derived ``Org (n.d.)`` label.
    """
    if not sources:
        return ""
    labels = url_to_label or {}
    links = []
    seen: set[str] = set()
    for url in sources:
        if url in seen:
            continue
        seen.add(url)
        label = labels.get(url)
        if not label:
            # Fallback: derive org name from registrable domain
            label = _extract_citation_label("", url)
        if not _is_valid_url(url):
            links.append(f'<span title="{escape(url)}">{escape(label)}</span>')
            continue
        links.append(
            f'<a class="claim-source-link" href="{escape(url)}"'
            f' target="_blank" rel="noopener" title="{escape(url)}">{escape(label)}</a>'
        )
    return f'<span class="claim-sources">{"".join(links)}</span>'


def _render_key_claims(meta_claims: list, url_to_label: dict[str, str] | None = None) -> str:
    """Render key claims block from pre-extracted claim objects.

    Each entry may be either:
      - a ``str``  (legacy format — no source links)
      - a ``dict`` with ``"text"`` and ``"sources"`` keys (current format)

    *url_to_label* is a ``{url: "Author (Year)"}`` mapping built from the item's
    Sources section; it is used to render conformant inline-citation anchors.
    """
    if not meta_claims:
        return ""

    def _render_item(claim: object) -> str:
        if isinstance(claim, dict):
            text = claim.get("text", "")
            sources = claim.get("sources", [])
        else:
            text = str(claim)
            sources = []
        rendered = _render_claim(text)
        if sources:
            rendered += _render_source_links(sources, url_to_label)
        return f"<li>{rendered}</li>\n"

    items_html = "".join(_render_item(c) for c in meta_claims)
    return (
        '<div class="key-claims">'
        '<div class="key-claims-label">key claims</div>'
        f"<ol>{items_html}</ol>"
        "</div>\n"
    )


def _render_related(related: list[dict]) -> str:
    """Render related items section."""
    if not related:
        return ""
    entries_html = ""
    for entry in related:
        other = entry["item"]
        shared = ", ".join(entry["shared_tags"])
        entries_html += (
            f'<div class="related-entry">'
            f'<a href="{_item_url(other)}">{escape(other["title"])}</a>'
            f' <span class="related-note">via {escape(shared)}</span>'
            f"</div>\n"
        )
    return (
        '<div class="related-section">'
        '<div class="related-group-label">related items</div>'
        f'<div class="related-group">{entries_html}</div>'
        "</div>\n"
    )


def _render_cites_related(
    item: dict,
    slug_to_item: dict[str, dict],
) -> str:
    """Render cites and frontmatter-related sections for an item page."""
    parts = []

    cites_slugs = item.get("cites") or []
    if cites_slugs:
        entries_html = ""
        for slug in cites_slugs:
            other = slug_to_item.get(slug)
            if other:
                entries_html += (
                    f'<div class="cites-entry">'
                    f'<span class="rel-pill">cites</span> '
                    f'<a href="{_item_url(other)}">'
                    f"{escape(other['title'])}</a>"
                    f"</div>\n"
                )
            else:
                entries_html += (
                    f'<div class="cites-entry">'
                    f'<span class="rel-pill">cites</span> '
                    f"<span>{escape(slug)}</span>"
                    f"</div>\n"
                )
        parts.append(
            f'<div class="cites-section">'
            f'<div class="cites-group-label">cites</div>'
            f"{entries_html}"
            f"</div>\n"
        )

    related_slugs = item.get("related_slugs") or []
    if related_slugs:
        entries_html = ""
        for slug in related_slugs:
            other = slug_to_item.get(slug)
            if other:
                entries_html += (
                    f'<div class="cites-entry">'
                    f'<span class="rel-pill">related</span> '
                    f'<a href="{_item_url(other)}">'
                    f"{escape(other['title'])}</a>"
                    f"</div>\n"
                )
            else:
                entries_html += (
                    f'<div class="cites-entry">'
                    f'<span class="rel-pill">related</span> '
                    f"<span>{escape(slug)}</span>"
                    f"</div>\n"
                )
        parts.append(
            f'<div class="cites-section">'
            f'<div class="cites-group-label">related (frontmatter)</div>'
            f"{entries_html}"
            f"</div>\n"
        )

    supersedes_slug = item.get("supersedes")
    if supersedes_slug:
        other = slug_to_item.get(supersedes_slug)
        if other:
            entry = (
                f'<div class="cites-entry">'
                f'<span class="rel-pill">supersedes</span> '
                f'<a href="{_item_url(other)}">'
                f"{escape(other['title'])}</a>"
                f"</div>\n"
            )
        else:
            entry = (
                f'<div class="cites-entry">'
                f'<span class="rel-pill">supersedes</span> '
                f"<span>{escape(supersedes_slug)}</span>"
                f"</div>\n"
            )
        parts.append(
            f'<div class="cites-section">'
            f'<div class="cites-group-label">supersedes</div>'
            f"{entry}"
            f"</div>\n"
        )

    return "".join(parts)


def _render_versions(item: dict) -> str:
    """Render version history table for an item page."""
    versions = item.get("versions") or []
    if not versions:
        return ""
    commit_base = "https://github.com/davidamitchell/Research/commit/"
    rows = ""
    for v in versions:
        ver = escape(str(v.get("version", "")))
        changed = escape(str(v.get("changed", "")))
        summary = escape(str(v.get("summary", "")))
        sha = str(v.get("sha", "")).strip()
        sha_cell = (
            f'<a href="{commit_base}{escape(sha)}" target="_blank" rel="noopener">'
            f"{escape(sha[:7])}</a>"
            if sha and sha not in ("~", "null", "None")
            else ""
        )
        rows += f"<tr><td>{ver}</td><td>{changed}</td><td>{sha_cell}</td><td>{summary}</td></tr>\n"
    return (
        '<div class="versions-section">'
        '<div class="versions-label">version history</div>'
        "<table><thead><tr>"
        "<th>version</th><th>date</th><th>commit</th><th>summary</th>"
        f"</tr></thead><tbody>{rows}</tbody></table>"
        "</div>\n"
    )


def build_item_page(
    item: dict,
    prev_item: dict | None,
    next_item: dict | None,
    related: list[dict] | None = None,
    meta_claims: list[str] | None = None,
    slug_to_item: dict[str, dict] | None = None,
) -> str:
    """Generate docs/research/<slug>.html."""
    md = _item_markdown()

    title = item["title"]
    wiki_slug = item["slug"]

    tags_html = "".join(
        f'<a class="tag" href="/Research/themes/{quote(page_file(t))}">{escape(t)}</a> '
        for t in item_themes(item)
    ) or "".join(
        f'<a class="tag" href="/Research/tags/{quote(page_file(t))}">{escape(t)}</a> '
        for t in item["tags"]
    )

    # Synthesis badge
    item_type = item.get("item_type", "primary")
    type_class = "badge badge-synthesis" if item_type == "synthesis" else "badge badge-primary"
    synthesis_badge = f'<span class="{type_class}">Type: {escape(item_type)}</span> '

    # Confidence badge
    confidence = item.get("confidence", "medium")
    conf_class = {
        "high": "badge-confidence-high",
        "medium": "badge-confidence-medium",
        "low": "badge-confidence-low",
    }.get(confidence, "badge-confidence-medium")
    confidence_badge = f'<span class="badge {conf_class}">Confidence: {escape(confidence)}</span> '

    # Build source refs for autolinking and citation label lookup
    source_refs = parse_source_refs(item.get("_sources_text", ""))

    # Build url→"Author (Year)" label map from the Sources section display names
    url_to_label = {url: _extract_citation_label(name, url) for name, url in source_refs.items()}

    # Key claims from pre-extracted metadata (clean, source-URL-free sentences)
    key_claims_html = _render_key_claims(meta_claims or [], url_to_label)

    sections_html = ""
    for section_name in SECTIONS_ORDERED:
        content = item["sections"].get(section_name, "")
        if not content:
            continue
        content = strip_evidence_map_table(content)
        content = strip_evidence_labels(content)
        rendered = md.render(content)
        rendered = autolink_html(rendered, source_refs)
        rendered = _STRAY_CLOSE_TAGS_RE.sub("", rendered)
        icon = _SECTION_ICONS.get(section_name, ICON_NOTE_H2)
        sections_html += f"<h2>{icon}{escape(section_name)}</h2>\n{rendered}\n"

    # Render Sources section so links appear as proper <a> tags on the page
    sources_text = item.get("_sources_text", "")
    if sources_text:
        rendered_sources = md.render(sources_text)
        rendered_sources = autolink_html(rendered_sources, source_refs)
        rendered_sources = _STRAY_CLOSE_TAGS_RE.sub("", rendered_sources)
        sections_html += f"<h2>{ICON_TAG_H2}sources</h2>\n{rendered_sources}\n"

    related_html = _render_related(related or [])
    cites_related_html = _render_cites_related(item, slug_to_item or {})
    versions_html = _render_versions(item)

    # Superseded banner
    superseded_by = item.get("superseded_by")
    superseded_html = ""
    if superseded_by:
        other = (slug_to_item or {}).get(superseded_by)
        if other:
            superseded_html = (
                f'<div class="superseded-banner">⚠ This item has been superseded by '
                f'<a href="{_item_url(other)}">'
                f"{escape(other['title'])}</a>. Findings may be out of date.</div>\n"
            )
        else:
            superseded_html = (
                f'<div class="superseded-banner">⚠ This item has been superseded by '
                f"{escape(superseded_by)}. Findings may be out of date.</div>\n"
            )

    # Prev / Next
    prev_html = ""
    next_html = ""
    if prev_item:
        prev_html = (
            f'<div class="item-nav-prev">'
            f'<span class="item-nav-label">← newer</span>'
            f'<a href="{_item_url(prev_item)}">'
            f"{escape(prev_item['title'])}</a>"
            f"</div>"
        )
    if next_item:
        next_html = (
            f'<div class="item-nav-next">'
            f'<span class="item-nav-label">older →</span>'
            f'<a href="{_item_url(next_item)}">'
            f"{escape(next_item['title'])}</a>"
            f"</div>"
        )

    return (
        html_head(f"{escape(title)} — Research", extra_head=_MINI_GRAPH_CSS)
        + html_nav()
        + f"""\
<main>
  <div class="breadcrumb">
    <a href="/Research/">Research</a>
  </div>
  <h1 class="item-title">{ICON_NOTE_H1}{escape(title)}</h1>
  <div class="meta-bar">
    <span>{item["added_str"]}</span>
    <span class="meta-sep">·</span>
    {tags_html}
    <span class="meta-sep">·</span>
    {synthesis_badge}{confidence_badge}
    <span class="meta-sep">·</span>
    <a class="source-link" href="{item["github_url"]}" target="_blank" rel="noopener">source →</a>
    <span class="meta-sep">·</span>
    <a class="source-link" href="https://github.com/davidamitchell/Research/wiki/{wiki_slug}" target="_blank" rel="noopener">wiki →</a>
  </div>
  {superseded_html}  {key_claims_html}
  <div class="item-content">
    {sections_html}
  </div>
  {related_html}
  {cites_related_html}
  {versions_html}
  <div class="item-nav">
    {prev_html}
    {next_html}
  </div>
</main>
"""
        + build_item_graph_section(wiki_slug)
        + html_foot()
    )


def build_tag_page(tag: str, tag_items: list[dict]) -> str:
    """Generate docs/tags/<tag>.html."""
    cards_html = "".join(render_card(item) for item in tag_items)
    count = len(tag_items)
    return (
        html_head(f"Tagged: {escape(tag)} — Research")
        + html_nav("tags")
        + f"""\
<main>
  <div class="tag-page-header">
    <h1>{ICON_TAG_H1}Tagged: {escape(tag)}</h1>
    <p class="page-subtitle">{count} item{"s" if count != 1 else ""}</p>
    <a class="back-link" href="/Research/tags/">← all tags</a>
  </div>
  <div class="card-grid">
    {cards_html}
  </div>
</main>
"""
        + html_foot()
    )


def build_tags_index(tags_map: dict[str, list[dict]]) -> str:
    """Generate docs/tags/index.html — all tags listed alphabetically."""
    sorted_tags = sorted(tags_map.keys())
    rows = "".join(
        f'<li data-tag="{escape(t)}">'
        f'<a class="tag" href="/Research/tags/{quote(page_file(t))}">{escape(t)}</a>'
        f' <span class="tag-count">({len(tags_map[t])})</span></li>\n'
        for t in sorted_tags
    )
    tags_filter_js = """
(function() {
  var input = document.getElementById('tag-filter');
  var items = document.querySelectorAll('#tags-list li');
  if (!input) return;
  input.addEventListener('input', function() {
    var q = input.value.trim().toLowerCase();
    items.forEach(function(li) {
      var tag = li.getAttribute('data-tag') || '';
      li.style.display = (!q || tag.indexOf(q) !== -1) ? '' : 'none';
    });
  });
})();
"""
    return (
        html_head("Tags — Research")
        + html_nav("tags")
        + f"""\
<main>
  <div class="tag-page-header">
    <h1>{ICON_TAG_H1}Tags</h1>
    <p class="page-subtitle">{len(sorted_tags)} tags</p>
  </div>
  <div class="search-wrap" style="margin-bottom:1.5rem">
    <input id="tag-filter" class="search-input" type="text"
           placeholder="filter tags…" autocomplete="off">
  </div>
  <ul id="tags-list" class="tags-list">
    {rows}
  </ul>
</main>
<script>{tags_filter_js}</script>
"""
        + html_foot()
    )


def build_theme_page(theme: str, theme_items: list[dict]) -> str:
    """Generate docs/themes/<theme>.html."""
    cards_html = "".join(render_card(item) for item in theme_items)
    count = len(theme_items)
    return (
        html_head(f"Theme: {escape(theme)} — Research")
        + html_nav("themes")
        + f"""\
<main>
  <div class="tag-page-header">
    <h1>{ICON_TAG_H1}Theme: {escape(theme)}</h1>
    <p class="page-subtitle">{count} item{"s" if count != 1 else ""}</p>
    <a class="back-link" href="/Research/themes/">← all themes</a>
  </div>
  <div class="card-grid">
    {cards_html}
  </div>
</main>
"""
        + html_foot()
    )


def build_themes_index(themes_map: dict[str, list[dict]]) -> str:
    """Generate docs/themes/index.html — all themes listed alphabetically."""
    sorted_themes = sorted(themes_map.keys())
    rows = "".join(
        f'<li data-tag="{escape(t)}">'
        f'<a class="tag" href="/Research/themes/{quote(page_file(t))}">{escape(t)}</a>'
        f' <span class="tag-count">({len(themes_map[t])})</span></li>\n'
        for t in sorted_themes
    )
    themes_filter_js = """
(function() {
  var input = document.getElementById('theme-filter');
  var items = document.querySelectorAll('#themes-list li');
  if (!input) return;
  input.addEventListener('input', function() {
    var q = input.value.trim().toLowerCase();
    items.forEach(function(li) {
      var tag = li.getAttribute('data-tag') || '';
      li.style.display = (!q || tag.indexOf(q) !== -1) ? '' : 'none';
    });
  });
})();
"""
    return (
        html_head("Themes — Research")
        + html_nav("themes")
        + f"""\
<main>
  <div class="tag-page-header">
    <h1>{ICON_TAG_H1}Themes</h1>
    <p class="page-subtitle">{len(sorted_themes)} themes</p>
  </div>
  <div class="search-wrap" style="margin-bottom:1.5rem">
    <input id="theme-filter" class="search-input" type="text"
           placeholder="filter themes…" autocomplete="off">
  </div>
  <ul id="themes-list" class="tags-list">
    {rows}
  </ul>
</main>
<script>{themes_filter_js}</script>
"""
        + html_foot()
    )


def _thread_date_range(items: list[dict]) -> str:
    """Return 'YYYY-MM-DD → YYYY-MM-DD' or single date if all the same."""
    dates = sorted(item["added"] for item in items)
    first = dates[0].date().isoformat()
    last = dates[-1].date().isoformat()
    if first == last:
        return first
    return f"{first} → {last}"


_CONF_RANK = {"high": 3, "medium": 2, "low": 1}


def generate_synthesis_candidates(
    items: list[dict],
    min_shared_themes: int = 2,
    min_cluster_size: int = 2,
) -> list[dict]:
    """Group completed items into synthesis candidate clusters by shared themes.

    Items are grouped by the set of themes they share (≥ min_shared_themes themes
    in common).  Clusters with fewer than min_cluster_size items are excluded.
    Each cluster entry has keys:
        shared_themes  — sorted list of shared theme slugs
        items          — list of item dicts in this cluster
        avg_confidence — mean confidence score (high=3, medium=2, low=1)

    Clusters are returned sorted by descending size, then descending average
    confidence, then alphabetically by first shared theme for determinism.
    """
    # Build theme → item index
    theme_to_items: dict[str, list[dict]] = {}
    for item in items:
        for theme in item_themes(item):
            theme_to_items.setdefault(theme, []).append(item)

    # For each pair of themes, find items that have both
    themes_list = sorted(theme_to_items.keys())
    seen_keys: set[frozenset] = set()
    clusters: list[dict] = []

    from itertools import combinations as _comb

    for theme_combo in _comb(themes_list, min_shared_themes):
        # Items with ALL themes in the combo
        sets = [{it["slug"] for it in theme_to_items[t]} for t in theme_combo]
        shared_slugs = sets[0].intersection(*sets[1:])
        if len(shared_slugs) < min_cluster_size:
            continue
        key = frozenset(shared_slugs)
        if key in seen_keys:
            continue
        seen_keys.add(key)
        cluster_items = [it for it in items if it["slug"] in shared_slugs]
        avg_conf = sum(
            _CONF_RANK.get(it.get("confidence", "medium"), 2) for it in cluster_items
        ) / len(cluster_items)
        clusters.append(
            {
                "shared_themes": sorted(theme_combo),
                "items": sorted(cluster_items, key=lambda x: x["slug"]),
                "avg_confidence": avg_conf,
            }
        )

    # Sort: largest cluster first, then highest avg confidence, then theme label
    clusters.sort(key=lambda c: (-len(c["items"]), -c["avg_confidence"], c["shared_themes"][0]))
    return clusters


def build_synthesis_candidates_page(items: list[dict]) -> str:
    """Generate docs/synthesis-candidates.html.

    Groups items by shared themes (≥2) and renders a browsable page of
    synthesis candidate clusters, each with a call-to-action linking to the
    synthesis-loop.yml dispatch instructions.
    """
    clusters = generate_synthesis_candidates(items)
    count = len(clusters)

    cluster_html = ""
    for cl in clusters:
        themes_html = "".join(
            f'<a class="tag" href="/Research/themes/{quote(page_file(t))}">{escape(t)}</a>'
            for t in cl["shared_themes"]
        )
        n = len(cl["items"])
        conf_str = f"{cl['avg_confidence']:.1f}"
        item_links = "".join(
            f'<li><a href="{_item_url(it)}">{escape(it["title"])}</a></li>' for it in cl["items"]
        )
        cluster_html += f"""\
<div class="thread-card" style="margin-bottom:1.5rem">
  <div class="thread-card-tags">{themes_html}</div>
  <div class="thread-card-meta">{n} item{"s" if n != 1 else ""} · avg confidence {conf_str}</div>
  <ul class="synthesis-cluster-items" style="margin:0.5rem 0 0.5rem 1.2rem;padding:0">
    {item_links}
  </ul>
  <div style="margin-top:0.5rem;font-size:var(--text-sm)">
    <a href="https://github.com/davidamitchell/Research/actions/workflows/synthesis-loop.yml"
       target="_blank" rel="noopener">Synthesise this cluster →</a>
  </div>
</div>
"""

    if not clusters:
        cluster_html = (
            "<p>No synthesis candidates found — run theme enrichment to classify items.</p>"
        )

    return (
        html_head("Synthesis Candidates — Research")
        + html_nav("synthesis-candidates")
        + f"""\
<main>
  <div class="tag-page-header">
    <h1>{ICON_NOTE_H1}Synthesis Candidates</h1>
    <p class="page-subtitle">{count} cluster{"s" if count != 1 else ""} · items sharing ≥2 themes</p>
  </div>
  {cluster_html}
</main>
"""
        + html_foot()
    )


def _thread_date_range_items_check(items: list[dict]) -> str:
    """Alias kept for backwards compatibility — delegates to _thread_date_range."""
    return _thread_date_range(items)


def build_threads_listing(threads: list[dict]) -> str:
    """Generate docs/threads.html — all threads."""
    entries_html = ""
    for idx, t in enumerate(threads):
        n = len(t["items"])
        date_range = _thread_date_range(t["items"])
        meta = f"{n} item{'s' if n != 1 else ''} · {date_range}"
        cluster_labels = t["tag_cluster"] or t.get("concept_cluster", [])
        tag_pills = "".join(f'<span class="tag">{escape(label)}</span>' for label in cluster_labels)
        excerpt = t["items"][0]["question_excerpt"]
        if len(t["items"][0]["question"]) > 200:
            excerpt = excerpt.rstrip() + "…"
        entries_html += (
            f'<a class="thread-card-link" href="/Research/threads/{t["slug"]}.html">'
            f'<div class="thread-card">'
            f'<div class="thread-card-title">{escape(t["title"])}</div>'
            f'<div class="thread-card-meta">{escape(meta)}</div>'
            + (f'<div class="thread-card-tags">{tag_pills}</div>' if tag_pills else "")
            + (f'<div class="thread-card-excerpt">{escape(excerpt)}</div>' if excerpt else "")
            + "</div></a>\n"
        )
        if idx < len(threads) - 1:
            entries_html += '<hr class="thread-card-hr">\n'
    count = len(threads)
    return (
        html_head("Threads — Research")
        + html_nav("threads")
        + f"""\
<main>
  <div class="page-header">
    <h1>{ICON_THREAD_H1}Threads</h1>
    <p class="page-subtitle">{count} thread{"s" if count != 1 else ""}</p>
  </div>
  <div class="thread-list">
    {entries_html}
  </div>
</main>
"""
        + html_foot()
    )


def build_thread_page(thread: dict) -> str:
    """Generate docs/threads/<slug>.html — single thread."""
    items = thread["items"]
    cards_html = ""
    for idx, item in enumerate(items):
        cards_html += render_card(item)
        if idx < len(items) - 1:
            cards_html += '<div class="thread-connector">↓</div>\n'

    tag_cluster_html = ""
    if thread["tag_cluster"]:
        pills = "".join(
            f'<a class="tag-pill-link tag" href="/Research/tags/{quote(page_file(t))}">{escape(t)}</a>'
            for t in thread["tag_cluster"]
        )
        tag_cluster_html = f'<div class="featured-pills" style="margin-bottom:1.5rem">{pills}</div>'
    elif thread.get("concept_cluster"):
        pills = "".join(f'<span class="tag">{escape(c)}</span>' for c in thread["concept_cluster"])
        tag_cluster_html = f'<div class="featured-pills" style="margin-bottom:1.5rem">{pills}</div>'

    return (
        html_head(f"{escape(thread['title'])} — Threads — Research")
        + html_nav("threads")
        + f"""\
<main>
  <div class="breadcrumb">
    <a href="/Research/">Research</a>
    <span>/</span>
    <a href="/Research/threads.html">Threads</a>
    <span>/</span>
    <span>{escape(thread["title"])}</span>
  </div>
  <h1 class="item-title">{ICON_THREAD_H1}{escape(thread["title"])}</h1>
  <p class="page-subtitle" style="margin-bottom:1.5rem">{len(items)} items</p>
  {tag_cluster_html}
  <div class="card-grid">
    {cards_html}
  </div>
  <a class="back-link" href="/Research/threads.html">← all threads</a>
</main>
"""
        + html_foot()
    )


def build_search_page() -> str:
    """Generate docs/search.html."""
    return (
        html_head("Search — Research")
        + html_nav("search")
        + f"""\
<main>
  <div class="search-page-header">
    <h1>{ICON_SEARCH_H1}Search</h1>
  </div>
  <div class="search-wrap">
    <input id="search-input" class="search-input" type="text"
           placeholder="search research items…" autocomplete="off" autofocus>
  </div>
  <div id="results-count" class="search-results-count">Search engine idle.</div>
  <div id="search-results" class="card-grid"></div>
</main>
<script>{SEARCH_JS}</script>
<script type="module" src="/Research/assets/search-runtime.js"></script>
"""
        + html_foot()
    )


def build_search_index(
    items: list[dict],
    metadata: dict,
    slug_to_threads: dict[str, list[str]],
) -> str:
    """Generate docs/search-index.json as a vector payload."""
    enriched_items: list[dict] = []
    for item in items:
        item_copy = dict(item)
        item_copy["findings_excerpt"] = get_findings_excerpt(item, 400)
        enriched_items.append(item_copy)
    return build_vector_search_index(enriched_items, metadata, slug_to_threads)


def copy_search_assets(assets_dir: Path) -> None:
    """Copy bundled vector-search runtime assets into *assets_dir*."""
    assets_dir.mkdir(parents=True, exist_ok=True)
    required = ("search-runtime.js", "search-worker.js")
    missing = [name for name in required if not (SEARCH_ASSETS_SOURCE_DIR / name).exists()]
    if missing:
        missing_str = ", ".join(missing)
        raise RuntimeError(
            f"Missing search assets in {SEARCH_ASSETS_SOURCE_DIR}: {missing_str}. "
            "Run `npm run build:search-assets` first."
        )
    for name in required:
        shutil.copy2(SEARCH_ASSETS_SOURCE_DIR / name, assets_dir / name)


def build_threads_index_json(threads: list[dict]) -> str:
    """Generate docs/threads-index.json."""
    data = [
        {
            "slug": t["slug"],
            "title": t["title"],
            "kind": t["kind"],
            "tag_cluster": t["tag_cluster"],
            "concept_cluster": t.get("concept_cluster", []),
            "item_count": len(t["items"]),
            "items": [
                {"slug": item["slug"], "title": item["title"], "added": item["added_str"]}
                for item in t["items"]
            ],
            "url": f"/Research/threads/{t['slug']}.html",
        }
        for t in threads
    ]
    return json.dumps(data, ensure_ascii=False, allow_nan=False, indent=2)


def build_graph_json(
    all_items: list[dict],
    links: dict[str, list[dict]],
    slug_to_item: dict[str, dict],
) -> str:
    """Serialize the in-memory relationship graph to a JSON string.

    Schema version 1.0.  Output is deterministic: nodes sorted by slug,
    edges sorted by (source, target, rel).

    Edge sources:
    - ``cites`` frontmatter field — directed edge from declaring item to cited slug
    - ``related_slugs`` frontmatter field — directed edge from declaring item to related slug
    - ``links`` (tag-overlap) — undirected; canonical direction is source < target (alphabetical)
    - ``themes`` overlap — undirected; canonical direction is source < target (alphabetical)

    Weighting rationale (W-0075):
    +--------------+--------+-----------------------------------------------+
    | rel          | weight | rationale                                     |
    +--------------+--------+-----------------------------------------------+
    | cites        | 4      | direct intellectual dependency — strongest     |
    | related      | 3      | explicit frontmatter declaration               |
    | tag-overlap  | N      | N = number of shared tags (implicit, 1..N)    |
    | theme-overlap| N      | N = number of shared themes (implicit)        |
    +--------------+--------+-----------------------------------------------+

    Every edge carries:
    - ``weight`` — numeric strength (see table above)
    - ``rel`` — relationship type: "cites" | "related" | "tag-overlap" | "theme-overlap"
    - ``evidence`` — frontmatter field name or comma-joined shared tag list
    - ``provenance`` — slug of the item that declares the relationship
    """
    node_slugs: set[str] = {item["slug"] for item in all_items}

    nodes = sorted(
        [
            {
                "slug": item["slug"],
                "title": item["title"],
                "type": item.get("item_type", "primary"),
                "url": item.get("page_url", f"/Research/research/{item['slug']}.html"),
                "themes": item_themes(item),
            }
            for item in all_items
        ],
        key=lambda n: n["slug"],
    )

    edges: list[dict] = []

    for item in all_items:
        source = item["slug"]

        for target in item.get("cites") or []:
            if target not in node_slugs:
                continue
            edges.append(
                {
                    "source": source,
                    "target": target,
                    "weight": 4,
                    "rel": "cites",
                    "evidence": "frontmatter:cites",
                    "provenance": source,
                }
            )

        for target in item.get("related_slugs") or []:
            if target not in node_slugs:
                continue
            edges.append(
                {
                    "source": source,
                    "target": target,
                    "weight": 3,
                    "rel": "related",
                    "evidence": "frontmatter:related",
                    "provenance": source,
                }
            )

    seen_pairs: set[tuple[str, str]] = set()
    for source_slug, related in links.items():
        for entry in related:
            target_slug = entry["item"]["slug"]
            canonical_a, canonical_b = sorted([source_slug, target_slug])
            if (canonical_a, canonical_b) in seen_pairs:
                continue
            seen_pairs.add((canonical_a, canonical_b))
            shared_tags = entry.get("shared_tags") or []
            edges.append(
                {
                    "source": canonical_a,
                    "target": canonical_b,
                    "weight": max(1, len(shared_tags)),
                    "rel": "tag-overlap",
                    "evidence": ",".join(sorted(shared_tags)),
                    "provenance": source_slug,
                }
            )

    theme_seen_pairs: set[tuple[str, str]] = set()
    for source_slug in sorted(node_slugs):
        source_item = slug_to_item.get(source_slug)
        if not source_item:
            continue
        source_themes = set(item_themes(source_item))
        if not source_themes:
            continue
        for target_slug in sorted(node_slugs):
            if target_slug == source_slug:
                continue
            target_item = slug_to_item.get(target_slug)
            if not target_item:
                continue
            shared_themes = sorted(source_themes & set(item_themes(target_item)))
            if not shared_themes:
                continue
            canonical_a, canonical_b = sorted([source_slug, target_slug])
            if (canonical_a, canonical_b) in theme_seen_pairs:
                continue
            theme_seen_pairs.add((canonical_a, canonical_b))
            edges.append(
                {
                    "source": canonical_a,
                    "target": canonical_b,
                    "weight": len(shared_themes),
                    "rel": "theme-overlap",
                    "evidence": ",".join(shared_themes),
                    "provenance": canonical_a,
                }
            )

    edges.sort(key=lambda e: (e["source"], e["target"], e["rel"]))

    graph: dict = {
        "schema_version": "1.0",
        "generated": datetime.now(tz=UTC).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "node_count": len(nodes),
        "edge_count": len(edges),
        "nodes": nodes,
        "edges": edges,
    }
    errors = _validate_graph(graph)
    if errors:
        raise ValueError("Graph validation failed:\n" + "\n".join(f"  {e}" for e in errors))
    return json.dumps(graph, ensure_ascii=False, allow_nan=False, indent=2)


_GRAPH_RELATION_META: tuple[tuple[str, str, bool], ...] = (
    ("cites", "#2dd4bf", True),
    ("related", "#a78bfa", True),
    ("tag-overlap", "#64748b", False),
    ("theme-overlap", "#f59e0b", False),
)
_GRAPH_RELATION_TYPES: tuple[str, ...] = tuple(
    rel for rel, _color, _default in _GRAPH_RELATION_META
)
_GRAPH_RELATION_TYPE_SET: frozenset[str] = frozenset(_GRAPH_RELATION_TYPES)


def _validate_graph(graph: dict) -> list[str]:
    """Validate a graph dict against the schema-1.0 requirements.

    Returns a (possibly empty) list of human-readable error strings.
    An empty list means the graph is valid.
    """
    errors: list[str] = []
    nodes = graph.get("nodes", [])
    edges = graph.get("edges", [])
    node_slugs = {n["slug"] for n in nodes}

    if graph.get("node_count") != len(nodes):
        errors.append(f"node_count {graph.get('node_count')!r} != actual node count {len(nodes)}")
    if graph.get("edge_count") != len(edges):
        errors.append(f"edge_count {graph.get('edge_count')!r} != actual edge count {len(edges)}")

    for i, edge in enumerate(edges):
        for field in ("weight", "provenance", "rel", "evidence", "source", "target"):
            if field not in edge:
                errors.append(f"edge[{i}] missing required field '{field}'")
        src = edge.get("source", "")
        tgt = edge.get("target", "")
        rel = edge.get("rel", "")
        if rel and rel not in _GRAPH_RELATION_TYPE_SET:
            errors.append(f"edge[{i}] rel '{rel}' is not a supported relationship type")
        if src and src not in node_slugs:
            errors.append(f"edge[{i}] source '{src}' references unknown node")
        if tgt and tgt not in node_slugs:
            errors.append(f"edge[{i}] target '{tgt}' references unknown node")

    return errors


# Graph page inline JS — vanilla force-directed layout, no external library.
# Uses plain string (not f-string) to avoid escaping curly braces.
# Where names go on both graphs, and how they are drawn (W-0098).
_GRAPH_NAMES_JS = """\
  var LINE_HEIGHT = 14;

  // Place a name beside each dot ({x, y, r, textWidth}, in screen pixels) so that it covers
  // no dot and no other name. Earlier dots choose first. A dot with no textWidth
  // gets no name. A name with no free place is null, except that a dot marked
  // `first` (the page's own item, or one selected or searched for) may cover dots.
  function placeNames(dots, width, height) {
    var placed = [];
    function isFree(box, mayCoverDots) {
      if (box.x < 0 || box.y < 0 || box.x + box.w > width || box.y + box.h > height) return false;
      return placed.every(function (o) {
        return box.x >= o.x + o.w || o.x >= box.x + box.w ||
               box.y >= o.y + o.h || o.y >= box.y + box.h;
      }) && (mayCoverDots || dots.every(function (d) {
        return box.x >= d.x + d.r || d.x - d.r >= box.x + box.w ||
               box.y >= d.y + d.r || d.y - d.r >= box.y + box.h;
      }));
    }
    return dots.map(function (d) {
      if (!d.textWidth) return null;
      if (d.x < 0 || d.y < 0 || d.x > width || d.y > height) return null;
      var w = d.textWidth + 4, h = LINE_HEIGHT, gap = d.r + 1;
      var xs = [d.x + gap, d.x - gap - w, d.x - w / 2, d.x, d.x - w];
      var ys = [d.y - h / 2, d.y + gap, d.y - gap - h];
      var boxes = [];
      ys.forEach(function (y) {
        xs.forEach(function (x) { boxes.push({x: x, y: y, w: w, h: h}); });
      });
      var box = boxes.find(function (b) { return isFree(b, false); }) ||
        (d.first && boxes.find(function (b) { return isFree(b, true); })) || null;
      if (box) placed.push(box);
      return box;
    });
  }

  // Draw names last, each on its own patch of background, so no line runs behind the text.
  // Each dot has {x, y, r, name, colour}, in screen pixels; one with no name is only avoided.
  function drawNames(ctx, dpr, dots, width, height) {
    ctx.save();
    ctx.scale(dpr, dpr);
    ctx.font = '11px sans-serif';
    ctx.textBaseline = 'middle';
    dots.forEach(function (d) { d.textWidth = d.name ? ctx.measureText(d.name).width : 0; });
    placeNames(dots, width, height).forEach(function (box, i) {
      if (!box) return;
      ctx.fillStyle = '#0a0f18';
      ctx.fillRect(box.x, box.y, box.w, box.h);
      ctx.fillStyle = dots[i].colour;
      ctx.fillText(dots[i].name, box.x + 2, box.y + box.h / 2);
    });
    ctx.restore();
  }
"""

_GRAPH_JS = (
    """\
(function () {
"""
    + _GRAPH_NAMES_JS
    + """
  var canvas = document.getElementById('graph-canvas');
  var ctx = canvas.getContext('2d');
  var panel = document.getElementById('info-panel');
  var searchInput = document.getElementById('node-search');
  var nodes = [], edges = [], nodeMap = {};
  var transform = {x: 0, y: 0, scale: 1};
  var dragging = false, lastMX = 0, lastMY = 0, clickX = 0, clickY = 0;
  var activePointers = {};
  var selected = null;
  var selectedNeighbors = null;
  var ticks = 0, MAX_TICKS = 300;
  var animRunning = false;
  var searchQuery = '';
  // The buttons say which lines are drawn; the page sets how they start.
  var filters = {};
  document.querySelectorAll('.filter-btn').forEach(function(btn) {
    filters[btn.dataset.rel] = btn.getAttribute('aria-pressed') === 'true';
  });
  var REST = 120;

  function resize() {
    var dpr = window.devicePixelRatio || 1;
    var cssW = canvas.parentElement.clientWidth || 800;
    var cssH = Math.min(680, Math.max(400, window.innerHeight - 240));
    canvas.width = cssW * dpr;
    canvas.height = cssH * dpr;
    canvas.style.width = cssW + 'px';
    canvas.style.height = cssH + 'px';
  }

  function toWorld(cx, cy) {
    return {
      x: (cx - transform.x) / transform.scale,
      y: (cy - transform.y) / transform.scale
    };
  }

  function initNodes(data) {
    var dpr = window.devicePixelRatio || 1;
    var W = canvas.width / dpr, H = canvas.height / dpr;
    REST = Math.max(40, Math.min(W, H) / 5);
    var n = data.nodes.length;
    var r = Math.min(W, H) * 0.42;
    nodes = data.nodes.map(function(nd, i) {
      var angle = (2 * Math.PI * i) / n;
      return Object.assign({}, nd, {
        x: W / 2 + r * Math.cos(angle) + (Math.random() - 0.5) * 30,
        y: H / 2 + r * Math.sin(angle) + (Math.random() - 0.5) * 30,
        vx: 0, vy: 0
      });
    });
    nodeMap = {};
    nodes.forEach(function(nd) { nodeMap[nd.slug] = nd; });
    edges = data.edges.map(function(e) {
      return Object.assign({}, e, {
        sourceNode: nodeMap[e.source],
        targetNode: nodeMap[e.target]
      });
    }).filter(function(e) { return e.sourceNode && e.targetNode; });
    var counts = {cites: 0, related: 0, 'tag-overlap': 0, 'theme-overlap': 0};
    data.edges.forEach(function(e) { if (e.rel in counts) counts[e.rel]++; });
    ['cites', 'related', 'tag-overlap', 'theme-overlap'].forEach(function(rel) {
      var id = 'filter-' + rel.replace('-overlap', '');
      var sp = document.querySelector('#' + id + ' .fcount');
      if (sp) sp.textContent = counts[rel];
    });
  }

  function makeBarnesHut(allNodes, x0, y0, x1, y1) {
    var QX0=0,QY0=1,QX1=2,QY1=3,QCX=4,QCY=5,QM=6,QBODY=7,QCHILD=8;

    function newCell(ax0, ay0, ax1, ay1) {
      return [ax0, ay0, ax1, ay1, 0, 0, 0, -1, null];
    }

    function subdivide(q) {
      var mx = (q[QX0]+q[QX1])*0.5, my = (q[QY0]+q[QY1])*0.5;
      q[QCHILD] = [
        newCell(q[QX0],q[QY0],mx,my),
        newCell(mx,q[QY0],q[QX1],my),
        newCell(q[QX0],my,mx,q[QY1]),
        newCell(mx,my,q[QX1],q[QY1])
      ];
    }

    function insert(q, idx) {
      var n = allNodes[idx];
      if (q[QM] === 0) {
        q[QCX] = n.x; q[QCY] = n.y; q[QM] = 1; q[QBODY] = idx; return;
      }
      if (q[QCHILD] === null) {
        subdivide(q);
        insert(q, q[QBODY]);
        q[QBODY] = -1;
      }
      q[QCX] = (q[QCX]*q[QM] + n.x) / (q[QM]+1);
      q[QCY] = (q[QCY]*q[QM] + n.y) / (q[QM]+1);
      q[QM]++;
      var mx = (q[QX0]+q[QX1])*0.5, my = (q[QY0]+q[QY1])*0.5;
      insert(q[QCHILD][(n.x>=mx?1:0)+(n.y>=my?2:0)], idx);
    }

    var root = newCell(x0, y0, x1, y1);
    allNodes.forEach(function(_, i) { insert(root, i); });

    return function applyRepulsion(n, REPULSION, THETA, DIST_MAX) {
      var stack = [root], q, dx, dy, d2, d, w, f;
      while (stack.length) {
        q = stack.pop();
        if (q[QM] === 0) continue;
        if (q[QCHILD] === null && allNodes[q[QBODY]] === n) continue;
        dx = q[QCX] - n.x; dy = q[QCY] - n.y;
        d2 = dx*dx + dy*dy;
        if (d2 === 0) continue;
        if (d2 > DIST_MAX*DIST_MAX) continue;
        w = q[QX1] - q[QX0];
        if (q[QCHILD] === null || w*w < THETA*THETA*d2) {
          d = Math.sqrt(d2);
          f = REPULSION * q[QM] / (d2 + 1);
          n.vx -= dx/d * f;
          n.vy -= dy/d * f;
        } else {
          for (var ci = 0; ci < 4; ci++) {
            if (q[QCHILD][ci][QM] > 0) stack.push(q[QCHILD][ci]);
          }
        }
      }
    };
  }

  function tick() {
    var progress = ticks / MAX_TICKS;
    var REPULSION = 400, THETA = 0.9, DIST_MAX = 250;
    var SPRING = 0.003 + 0.015 * progress;
    var DAMP = 0.55 + 0.30 * progress;
    var i, j, dx, dy, d, f, fx, fy, e, s, t;

    var x0 = Infinity, y0 = Infinity, x1 = -Infinity, y1 = -Infinity;
    for (i = 0; i < nodes.length; i++) {
      if (nodes[i].x < x0) x0 = nodes[i].x;
      if (nodes[i].y < y0) y0 = nodes[i].y;
      if (nodes[i].x > x1) x1 = nodes[i].x;
      if (nodes[i].y > y1) y1 = nodes[i].y;
    }
    var applyRep = makeBarnesHut(nodes, x0-1, y0-1, x1+1, y1+1);
    for (i = 0; i < nodes.length; i++) {
      applyRep(nodes[i], REPULSION, THETA, DIST_MAX);
    }

    for (i = 0; i < edges.length; i++) {
      e = edges[i]; s = e.sourceNode; t = e.targetNode;
      dx = t.x - s.x; dy = t.y - s.y;
      d = Math.sqrt(dx * dx + dy * dy) || 1;
      var target = REST / Math.sqrt(Math.max(1, e.weight || 1));
      f = (d - target) * SPRING;
      fx = dx / d * f; fy = dy / d * f;
      s.vx += fx; s.vy += fy;
      t.vx -= fx; t.vy -= fy;
    }
    var VMAX = 6;
    for (i = 0; i < nodes.length; i++) {
      nodes[i].vx = Math.max(-VMAX, Math.min(VMAX, nodes[i].vx));
      nodes[i].vy = Math.max(-VMAX, Math.min(VMAX, nodes[i].vy));
      nodes[i].vx *= DAMP; nodes[i].vy *= DAMP;
      nodes[i].x += nodes[i].vx; nodes[i].y += nodes[i].vy;
    }
  }

  var REL_COLORS = {'cites': '#2dd4bf', 'related': '#a78bfa', 'tag-overlap': '#64748b', 'theme-overlap': '#f59e0b'};

  function draw() {
    var dpr = window.devicePixelRatio || 1;
    ctx.clearRect(0, 0, canvas.width, canvas.height);
    ctx.save();
    ctx.scale(dpr, dpr);
    ctx.translate(transform.x, transform.y);
    ctx.scale(transform.scale, transform.scale);
    var showLabels = transform.scale >= 0.55;
    var R = 6 / transform.scale;
    var i, e, s, t, n, isSelected, dim, matched, dots = [];
    var q = searchQuery.trim().toLowerCase();
    for (i = 0; i < edges.length; i++) {
      e = edges[i];
      if (!filters[e.rel]) continue;
      s = e.sourceNode; t = e.targetNode;
      isSelected = (selected === e);
      var adjEdgeDim = selectedNeighbors && !selectedNeighbors['e:' + e.source + '|' + e.target];
      dim = q && s.slug.indexOf(q) < 0 && t.slug.indexOf(q) < 0 &&
            t.title.toLowerCase().indexOf(q) < 0 && s.title.toLowerCase().indexOf(q) < 0;
      ctx.beginPath();
      ctx.moveTo(s.x, s.y); ctx.lineTo(t.x, t.y);
      ctx.strokeStyle = isSelected ? '#f59e0b' : (REL_COLORS[e.rel] || '#64748b');
      ctx.lineWidth = isSelected ? 2.5 / transform.scale : Math.max(0.4, e.weight * 0.35) / transform.scale;
      ctx.globalAlpha = isSelected ? 1.0 : (dim || adjEdgeDim ? 0.04 : 0.22);
      ctx.stroke();
      ctx.globalAlpha = 1.0;
    }
    for (i = 0; i < nodes.length; i++) {
      n = nodes[i]; isSelected = (selected === n);
      matched = q && (n.slug.indexOf(q) >= 0 || n.title.toLowerCase().indexOf(q) >= 0);
      var adjNodeDim = selectedNeighbors && !selectedNeighbors['n:' + n.slug];
      dim = (q && !matched) || adjNodeDim;
      ctx.beginPath();
      ctx.arc(n.x, n.y, isSelected || matched ? R * 1.6 : R, 0, Math.PI * 2);
      ctx.fillStyle = isSelected || matched ? '#f59e0b' : (n.type === 'synthesis' ? '#a78bfa' : '#2dd4bf');
      ctx.globalAlpha = dim ? 0.15 : 1.0;
      ctx.fill();
      ctx.globalAlpha = 1.0;
      dots.push({
        x: n.x * transform.scale + transform.x,
        y: n.y * transform.scale + transform.y,
        r: (isSelected || matched ? R * 1.6 : R) * transform.scale,
        first: isSelected || matched,
        colour: isSelected || matched ? '#f59e0b' : '#94a3b8',
        name: dim ? '' : n.slug.replace(/^\\d{4}-\\d{2}-\\d{2}-/, '').slice(0, 24)
      });
    }
    ctx.restore();
    // While the dots are still moving, names would only flicker.
    if (!showLabels || animRunning) return;
    dots.sort(function(a, b) { return (b.first ? 1 : 0) - (a.first ? 1 : 0); });
    drawNames(ctx, dpr, dots, canvas.width / dpr, canvas.height / dpr);
  }

  function startAnim() {
    if (animRunning) return;
    animRunning = true;
    requestAnimationFrame(animStep);
  }

  function animStep() {
    if (ticks < MAX_TICKS) {
      tick(); ticks++;
      draw();
      requestAnimationFrame(animStep);
    } else {
      animRunning = false;
      draw();
    }
  }

  function redraw() { if (!animRunning) draw(); }

  function fitToView() {
    if (!nodes.length) return;
    var minX = Infinity, minY = Infinity, maxX = -Infinity, maxY = -Infinity;
    nodes.forEach(function(nd) {
      if (nd.x < minX) minX = nd.x; if (nd.y < minY) minY = nd.y;
      if (nd.x > maxX) maxX = nd.x; if (nd.y > maxY) maxY = nd.y;
    });
    var dpr = window.devicePixelRatio || 1;
    var W = canvas.width / dpr, H = canvas.height / dpr, pad = 48;
    var scale = Math.min(W / (maxX - minX + pad * 2), H / (maxY - minY + pad * 2), 4);
    transform.scale = Math.max(scale, 0.05);
    transform.x = W / 2 - ((minX + maxX) / 2) * transform.scale;
    transform.y = H / 2 - ((minY + maxY) / 2) * transform.scale;
    draw();
  }

  function hitNode(wx, wy) {
    var R = 22 / transform.scale;
    var i, nd, dx, dy;
    for (i = nodes.length - 1; i >= 0; i--) {
      nd = nodes[i]; dx = wx - nd.x; dy = wy - nd.y;
      if (dx * dx + dy * dy <= R * R) return nd;
    }
    return null;
  }

  function hitEdge(wx, wy) {
    var THRESH = 6 / transform.scale, i, e, s, t, dx, dy, len2, tp, px, py, cx, cy;
    for (i = 0; i < edges.length; i++) {
      e = edges[i];
      if (!filters[e.rel]) continue;
      s = e.sourceNode; t = e.targetNode;
      dx = t.x - s.x; dy = t.y - s.y; len2 = dx * dx + dy * dy;
      if (len2 < 1) continue;
      tp = Math.max(0, Math.min(1, ((wx - s.x) * dx + (wy - s.y) * dy) / len2));
      px = s.x + tp * dx; py = s.y + tp * dy;
      cx = wx - px; cy = wy - py;
      if (cx * cx + cy * cy < THRESH * THRESH) return e;
    }
    return null;
  }

  function esc(v) {
    return String(v).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');
  }

  function showPanel(obj) {
    selected = obj;
    if (!obj) {
      selectedNeighbors = null;
      panel.innerHTML = '<p class="panel-hint">Click a node or edge to inspect. Drag to pan \xb7 Scroll or pinch to zoom.</p>';
      redraw(); return;
    }
    if (obj.sourceNode) {
      selectedNeighbors = null;
      var srcNode = nodeMap[obj.source], tgtNode = nodeMap[obj.target];
      panel.innerHTML =
        '<div class="panel-row"><span class="panel-label">Relationship</span>' +
        '<span class="panel-rel panel-rel-' + esc(obj.rel) + '">' + esc(obj.rel) + '</span></div>' +
        '<div class="panel-row"><span class="panel-label">Evidence</span><code>' + esc(obj.evidence) + '</code></div>' +
        '<div class="panel-row"><span class="panel-label">From</span>' +
        '<a href="' + esc(srcNode ? srcNode.url : '#') + '">' + esc(obj.source) + '</a></div>' +
        '<div class="panel-row"><span class="panel-label">To</span>' +
        '<a href="' + esc(tgtNode ? tgtNode.url : '#') + '">' + esc(obj.target) + '</a></div>';
    } else {
      selectedNeighbors = {};
      selectedNeighbors['n:' + obj.slug] = true;
      edges.forEach(function(e) {
        if (e.sourceNode === obj || e.targetNode === obj) {
          selectedNeighbors['e:' + e.source + '|' + e.target] = true;
          selectedNeighbors['n:' + e.source] = true;
          selectedNeighbors['n:' + e.target] = true;
        }
      });
      panel.innerHTML =
        '<div class="panel-row"><span class="panel-label">Item</span>' +
        '<a class="panel-item-link" href="' + esc(obj.url) + '">' + esc(obj.title) + ' →</a></div>' +
        '<div class="panel-row"><span class="panel-label">Type</span>' + esc(obj.type) + '</div>' +
        '<div class="panel-row"><span class="panel-label">Slug</span><code>' + esc(obj.slug) + '</code></div>';
    }
    redraw();
  }

  canvas.addEventListener('pointerdown', function(e) {
    e.preventDefault();
    canvas.setPointerCapture(e.pointerId);
    activePointers[e.pointerId] = {x: e.clientX, y: e.clientY};
    if (Object.keys(activePointers).length === 1) {
      dragging = true;
      lastMX = e.clientX; lastMY = e.clientY;
      clickX = e.clientX; clickY = e.clientY;
    } else {
      dragging = false;
    }
  });

  canvas.addEventListener('pointermove', function(e) {
    e.preventDefault();
    var ids = Object.keys(activePointers);
    if (ids.length === 0) {
      if (e.pointerType === 'mouse') {
        var rect = canvas.getBoundingClientRect();
        var w = toWorld(e.clientX - rect.left, e.clientY - rect.top);
        canvas.style.cursor = hitNode(w.x, w.y) ? 'pointer' : 'grab';
      }
      return;
    }
    var prev = activePointers[e.pointerId] || {x: e.clientX, y: e.clientY};
    activePointers[e.pointerId] = {x: e.clientX, y: e.clientY};
    ids = Object.keys(activePointers);
    if (ids.length === 1) {
      transform.x += e.clientX - prev.x;
      transform.y += e.clientY - prev.y;
      lastMX = e.clientX; lastMY = e.clientY;
      redraw();
    } else {
      var id0 = ids[0], id1 = ids[1];
      var p0old = (id0 === String(e.pointerId)) ? prev : activePointers[id0];
      var p1old = (id1 === String(e.pointerId)) ? prev : activePointers[id1];
      var p0new = activePointers[id0], p1new = activePointers[id1];
      var oldDist = Math.hypot(p1old.x - p0old.x, p1old.y - p0old.y);
      var newDist = Math.hypot(p1new.x - p0new.x, p1new.y - p0new.y);
      if (oldDist > 0) {
        var mx = (p0new.x + p1new.x) / 2 - canvas.getBoundingClientRect().left;
        var my = (p0new.y + p1new.y) / 2 - canvas.getBoundingClientRect().top;
        var factor = newDist / oldDist;
        transform.x = mx - (mx - transform.x) * factor;
        transform.y = my - (my - transform.y) * factor;
        transform.scale = Math.max(0.05, Math.min(10, transform.scale * factor));
        redraw();
      }
    }
  });

  canvas.addEventListener('pointerup', function(e) {
    e.preventDefault();
    var moved = Math.abs(e.clientX - clickX) + Math.abs(e.clientY - clickY);
    var prevCount = Object.keys(activePointers).length;
    delete activePointers[e.pointerId];
    var remaining = Object.keys(activePointers).length;
    if (remaining === 0) {
      dragging = false;
      canvas.style.cursor = 'grab';
      if (prevCount === 1 && moved < 8) {
        var rect = canvas.getBoundingClientRect();
        var w = toWorld(e.clientX - rect.left, e.clientY - rect.top);
        showPanel(hitNode(w.x, w.y) || hitEdge(w.x, w.y) || null);
      }
    } else if (remaining === 1) {
      dragging = true;
      var rem = activePointers[Object.keys(activePointers)[0]];
      lastMX = rem.x; lastMY = rem.y;
    }
  });

  canvas.addEventListener('pointercancel', function(e) {
    delete activePointers[e.pointerId];
    if (Object.keys(activePointers).length === 0) dragging = false;
  });

  canvas.addEventListener('wheel', function(e) {
    e.preventDefault();
    var rect = canvas.getBoundingClientRect();
    var mx = e.clientX - rect.left, my = e.clientY - rect.top;
    var factor = e.deltaY < 0 ? 1.18 : 0.847;
    transform.x = mx - (mx - transform.x) * factor;
    transform.y = my - (my - transform.y) * factor;
    transform.scale = Math.max(0.05, Math.min(10, transform.scale * factor));
    redraw();
  }, {passive: false});

  window.addEventListener('resize', function() { resize(); redraw(); });

  document.querySelectorAll('.filter-btn').forEach(function(btn) {
    btn.addEventListener('click', function() {
      var rel = btn.dataset.rel;
      filters[rel] = !filters[rel];
      btn.setAttribute('aria-pressed', String(filters[rel]));
      redraw();
    });
  });

  var fitBtn = document.getElementById('btn-fit');
  if (fitBtn) fitBtn.addEventListener('click', fitToView);

  if (searchInput) {
    searchInput.addEventListener('input', function() {
      searchQuery = searchInput.value;
      redraw();
    });
  }

  resize();
  fetch('/Research/data/graph.json')
    .then(function(r) { return r.json(); })
    .then(function(data) {
      initNodes(data);
      showPanel(null);
      document.getElementById('graph-stats').textContent =
        data.node_count + ' nodes \xb7 ' + data.edge_count + ' edges';
      startAnim();
    })
    .catch(function() {
      panel.innerHTML = '<p class="panel-hint">graph.json not found \u2014 run the site build to generate it.</p>';
    });
})();
"""
)


# ---------------------------------------------------------------------------
# Mini ego-graph — shown at the bottom of each research-item page.
# Plain string (not f-string) to avoid curly-brace escaping.
# ---------------------------------------------------------------------------

_MINI_GRAPH_CSS = """\
<style>
#mini-graph-section { margin-top: 2rem; padding-top: 1.5rem;
  border-top: 1px solid var(--border); }
#mini-graph-section h2 { font-size: var(--text-base); color: var(--text-muted);
  font-weight: 500; margin: 0 0 0.25rem; }
.mini-graph-meta { font-size: var(--text-xs); color: var(--text-muted); margin: 0 0 0.5rem; }
.mini-graph-wrap { width: 100%; }
#mini-graph-canvas { width: 100%; display: block; background: #0a0f18;
  border: 1px solid var(--border); border-radius: 6px;
  cursor: grab; touch-action: none;
  user-select: none; -webkit-tap-highlight-color: transparent;
  aspect-ratio: 16/9; max-height: 280px; }
#mini-graph-canvas:active { cursor: grabbing; }
.view-full-graph { display: inline-block; margin-top: 0.5rem;
  font-size: var(--text-xs); color: var(--text-muted); text-decoration: none; }
.view-full-graph:hover { color: var(--text); }
</style>
"""

# Which items the item-page graph shows. A plain function, so tests can run it without a browser.
_MINI_GRAPH_CHOICE_JS = """\
  // The items this one cites or is related to. If there are none, the closest by shared
  // themes and tags. Never more than the graph has lines of text for, strongest first.
  function chooseNeighbours(allEdges, focal, height) {
    var declared = {}, overlap = {};
    allEdges.forEach(function (e) {
      if (e.source !== focal && e.target !== focal) return;
      var other = e.source === focal ? e.target : e.source;
      if (other === focal) return;
      var group = (e.rel === 'cites' || e.rel === 'related') ? declared : overlap;
      group[other] = Math.max(group[other] || 0, e.weight || 1);
    });
    var isDeclared = Object.keys(declared).length > 0;
    var group = isDeclared ? declared : overlap;
    var slugs = Object.keys(group).sort(function (a, b) {
      return group[b] - group[a] || (a < b ? -1 : 1);
    });
    var shown = slugs.slice(0, Math.floor(height / LINE_HEIGHT));
    var isShown = {};
    shown.forEach(function (slug) { isShown[slug] = true; });
    isShown[focal] = true;
    var edges = allEdges.filter(function (e) {
      if (!isShown[e.source] || !isShown[e.target]) return false;
      if (isDeclared) return e.rel === 'cites' || e.rel === 'related';
      return e.source === focal || e.target === focal;
    });
    var kind = isDeclared ? 'linked item' : 'item';
    var text = (shown.length < slugs.length ? shown.length + ' of ' : '') + slugs.length + ' ' +
      kind + (slugs.length === 1 ? '' : 's') + (isDeclared ? '' : ' with a shared theme or tag');
    return {isShown: isShown, edges: edges, text: text};
  }
"""

_MINI_GRAPH_JS = (
    """\
(function () {
"""
    + _GRAPH_NAMES_JS
    + _MINI_GRAPH_CHOICE_JS
    + """
  var FOCAL = window.GRAPH_FOCAL_SLUG;
  var canvas = document.getElementById('mini-graph-canvas');
  if (!canvas || !FOCAL) return;
  var ctx = canvas.getContext('2d');
  var nodes = [], edges = [], nodeMap = {};
  var transform = {x: 0, y: 0, scale: 1};
  var dragging = false, lastMX = 0, lastMY = 0, clickX = 0, clickY = 0;
  var activePointers = {};
  var REST = 80;
  var ticks = 0, MAX_TICKS = 200, animRunning = false;

  function resize() {
    var dpr = window.devicePixelRatio || 1;
    var cssW = canvas.clientWidth || 640;
    var cssH = canvas.clientHeight || 280;
    canvas.width = cssW * dpr;
    canvas.height = cssH * dpr;
    canvas.style.width = cssW + 'px';
    canvas.style.height = cssH + 'px';
  }

  function toWorld(cx, cy) {
    return {
      x: (cx - transform.x) / transform.scale,
      y: (cy - transform.y) / transform.scale
    };
  }

  function initNodes(data) {
    var dpr = window.devicePixelRatio || 1;
    var W = canvas.width / dpr, H = canvas.height / dpr;
    REST = Math.max(40, Math.min(W, H) / 5);
    var choice = chooseNeighbours(data.edges, FOCAL, H);
    var localNodes = data.nodes.filter(function(n) { return choice.isShown[n.slug]; });
    var n = localNodes.length;
    var r = Math.min(W, H) * 0.40;
    nodes = localNodes.map(function(nd, i) {
      var isFocal = nd.slug === FOCAL;
      var angle = (2 * Math.PI * i) / n;
      return Object.assign({}, nd, {
        x: isFocal ? W / 2 : W / 2 + r * Math.cos(angle) + (Math.random() - 0.5) * 20,
        y: isFocal ? H / 2 : H / 2 + r * Math.sin(angle) + (Math.random() - 0.5) * 20,
        vx: 0, vy: 0, isFocal: isFocal
      });
    });
    nodeMap = {};
    nodes.forEach(function(nd) { nodeMap[nd.slug] = nd; });
    edges = choice.edges.map(function(e) {
      return Object.assign({}, e, {
        sourceNode: nodeMap[e.source],
        targetNode: nodeMap[e.target]
      });
    }).filter(function(e) { return e.sourceNode && e.targetNode; });
    var countEl = document.getElementById('mini-graph-count');
    if (countEl) countEl.textContent = choice.text;
  }

  function tick() {
    var progress = ticks / MAX_TICKS;
    var REPULSION = 3000, DIST_MAX = 200;
    var SPRING = 0.005 + 0.020 * progress;
    var DAMP = 0.50 + 0.35 * progress;
    var i, j, a, b, dx, dy, d2, f, d, fx, fy, e, s, t;
    for (i = 0; i < nodes.length; i++) {
      for (j = i + 1; j < nodes.length; j++) {
        a = nodes[i]; b = nodes[j];
        dx = b.x - a.x; dy = b.y - a.y;
        d2 = dx * dx + dy * dy + 1;
        if (d2 > DIST_MAX * DIST_MAX) continue;
        f = REPULSION / d2;
        if (!a.isFocal) { a.vx -= dx * f; a.vy -= dy * f; }
        if (!b.isFocal) { b.vx += dx * f; b.vy += dy * f; }
      }
    }
    for (i = 0; i < edges.length; i++) {
      e = edges[i]; s = e.sourceNode; t = e.targetNode;
      dx = t.x - s.x; dy = t.y - s.y;
      d = Math.sqrt(dx * dx + dy * dy) || 1;
      f = (d - REST) * SPRING;
      fx = dx / d * f; fy = dy / d * f;
      if (!s.isFocal) { s.vx += fx; s.vy += fy; }
      if (!t.isFocal) { t.vx -= fx; t.vy -= fy; }
    }
    for (i = 0; i < nodes.length; i++) {
      if (!nodes[i].isFocal) {
        nodes[i].vx *= DAMP; nodes[i].vy *= DAMP;
        nodes[i].x += nodes[i].vx; nodes[i].y += nodes[i].vy;
      }
    }
  }

  var REL_COLORS = {'cites': '#2dd4bf', 'related': '#a78bfa', 'tag-overlap': '#475569', 'theme-overlap': '#f59e0b'};

  function draw() {
    var dpr = window.devicePixelRatio || 1;
    var W = canvas.width / dpr, H = canvas.height / dpr;
    ctx.clearRect(0, 0, canvas.width, canvas.height);
    ctx.save();
    ctx.scale(dpr, dpr);
    ctx.translate(transform.x, transform.y);
    ctx.scale(transform.scale, transform.scale);
    var R = 7 / transform.scale;
    var i, e, s, t, n;
    for (i = 0; i < edges.length; i++) {
      e = edges[i]; s = e.sourceNode; t = e.targetNode;
      ctx.beginPath();
      ctx.moveTo(s.x, s.y); ctx.lineTo(t.x, t.y);
      ctx.strokeStyle = REL_COLORS[e.rel] || '#475569';
      ctx.lineWidth = Math.max(0.5, e.weight * 0.4) / transform.scale;
      ctx.globalAlpha = 0.5;
      ctx.stroke();
      ctx.globalAlpha = 1.0;
    }
    var dots = [];
    for (i = 0; i < nodes.length; i++) {
      n = nodes[i];
      var nr = n.isFocal ? R * 2.2 : R;
      ctx.beginPath();
      ctx.arc(n.x, n.y, nr, 0, Math.PI * 2);
      ctx.fillStyle = n.isFocal ? '#f59e0b' : (n.type === 'synthesis' ? '#a78bfa' : '#2dd4bf');
      ctx.fill();
      dots.push({
        x: n.x * transform.scale + transform.x,
        y: n.y * transform.scale + transform.y,
        r: nr * transform.scale,
        first: n.isFocal,
        colour: n.isFocal ? '#fbbf24' : '#94a3b8',
        name: n.slug.replace(/^\\d{4}-\\d{2}-\\d{2}-/, '').slice(0, 26)
      });
    }
    ctx.restore();
    dots.sort(function(a, b) { return (b.first ? 1 : 0) - (a.first ? 1 : 0); });
    drawNames(ctx, dpr, dots, W, H);
  }

  function startAnim() {
    if (animRunning) return;
    animRunning = true;
    requestAnimationFrame(animStep);
  }

  function animStep() {
    if (ticks < MAX_TICKS) {
      tick(); ticks++;
      draw();
      requestAnimationFrame(animStep);
    } else {
      fitToView();
      animRunning = false;
    }
  }

  function fitToView() {
    if (!nodes.length) return;
    var minX = Infinity, minY = Infinity, maxX = -Infinity, maxY = -Infinity;
    nodes.forEach(function(nd) {
      if (nd.x < minX) minX = nd.x; if (nd.y < minY) minY = nd.y;
      if (nd.x > maxX) maxX = nd.x; if (nd.y > maxY) maxY = nd.y;
    });
    var dpr = window.devicePixelRatio || 1;
    var W = canvas.width / dpr, H = canvas.height / dpr, pad = 56;
    var scale = Math.min(W / (maxX - minX + pad * 2), H / (maxY - minY + pad * 2), 4);
    transform.scale = Math.max(scale, 0.1);
    transform.x = W / 2 - ((minX + maxX) / 2) * transform.scale;
    transform.y = H / 2 - ((minY + maxY) / 2) * transform.scale;
    draw();
  }

  function hitNode(wx, wy) {
    var R = 22 / transform.scale;
    var i, nd, dx, dy;
    for (i = nodes.length - 1; i >= 0; i--) {
      nd = nodes[i]; dx = wx - nd.x; dy = wy - nd.y;
      if (dx * dx + dy * dy <= R * R) return nd;
    }
    return null;
  }

  function redraw() { if (!animRunning) draw(); }

  canvas.addEventListener('pointerdown', function(e) {
    e.preventDefault();
    canvas.setPointerCapture(e.pointerId);
    activePointers[e.pointerId] = {x: e.clientX, y: e.clientY};
    if (Object.keys(activePointers).length === 1) {
      dragging = true;
      lastMX = e.clientX; lastMY = e.clientY;
      clickX = e.clientX; clickY = e.clientY;
    } else {
      dragging = false;
    }
  });

  canvas.addEventListener('pointermove', function(e) {
    e.preventDefault();
    var ids = Object.keys(activePointers);
    if (ids.length === 0) {
      if (e.pointerType === 'mouse') {
        var rect = canvas.getBoundingClientRect();
        var w = toWorld(e.clientX - rect.left, e.clientY - rect.top);
        var nd = hitNode(w.x, w.y);
        canvas.style.cursor = (nd && !nd.isFocal) ? 'pointer' : 'grab';
      }
      return;
    }
    var prev = activePointers[e.pointerId] || {x: e.clientX, y: e.clientY};
    activePointers[e.pointerId] = {x: e.clientX, y: e.clientY};
    ids = Object.keys(activePointers);
    if (ids.length === 1) {
      transform.x += e.clientX - prev.x;
      transform.y += e.clientY - prev.y;
      lastMX = e.clientX; lastMY = e.clientY;
      redraw();
    } else {
      var id0 = ids[0], id1 = ids[1];
      var p0old = (id0 === String(e.pointerId)) ? prev : activePointers[id0];
      var p1old = (id1 === String(e.pointerId)) ? prev : activePointers[id1];
      var p0new = activePointers[id0], p1new = activePointers[id1];
      var oldDist = Math.hypot(p1old.x - p0old.x, p1old.y - p0old.y);
      var newDist = Math.hypot(p1new.x - p0new.x, p1new.y - p0new.y);
      if (oldDist > 0) {
        var mx = (p0new.x + p1new.x) / 2 - canvas.getBoundingClientRect().left;
        var my = (p0new.y + p1new.y) / 2 - canvas.getBoundingClientRect().top;
        var factor = newDist / oldDist;
        transform.x = mx - (mx - transform.x) * factor;
        transform.y = my - (my - transform.y) * factor;
        transform.scale = Math.max(0.1, Math.min(10, transform.scale * factor));
        redraw();
      }
    }
  });

  canvas.addEventListener('pointerup', function(e) {
    e.preventDefault();
    var moved = Math.abs(e.clientX - clickX) + Math.abs(e.clientY - clickY);
    var prevCount = Object.keys(activePointers).length;
    delete activePointers[e.pointerId];
    var remaining = Object.keys(activePointers).length;
    if (remaining === 0) {
      dragging = false;
      canvas.style.cursor = 'grab';
      if (prevCount === 1 && moved < 8) {
        var rect = canvas.getBoundingClientRect();
        var w = toWorld(e.clientX - rect.left, e.clientY - rect.top);
        var nd = hitNode(w.x, w.y);
        if (nd && !nd.isFocal) window.location.href = nd.url;
      }
    } else if (remaining === 1) {
      dragging = true;
      var rem = activePointers[Object.keys(activePointers)[0]];
      lastMX = rem.x; lastMY = rem.y;
    }
  });

  canvas.addEventListener('pointercancel', function(e) {
    delete activePointers[e.pointerId];
    if (Object.keys(activePointers).length === 0) dragging = false;
  });

  canvas.addEventListener('wheel', function(e) {
    e.preventDefault();
    var rect = canvas.getBoundingClientRect();
    var mx = e.clientX - rect.left, my = e.clientY - rect.top;
    var factor = e.deltaY < 0 ? 1.18 : 0.847;
    transform.x = mx - (mx - transform.x) * factor;
    transform.y = my - (my - transform.y) * factor;
    transform.scale = Math.max(0.1, Math.min(10, transform.scale * factor));
    if (!animRunning) draw();
  }, {passive: false});

  window.addEventListener('resize', function() { resize(); redraw(); });

  resize();
  fetch('/Research/data/graph.json')
    .then(function(r) { return r.json(); })
    .then(function(data) {
      initNodes(data);
      if (nodes.length > 1) {
        startAnim();
      } else {
        var sect = document.getElementById('mini-graph-section');
        if (sect) sect.style.display = 'none';
      }
    })
    .catch(function() {
      var sect = document.getElementById('mini-graph-section');
      if (sect) sect.style.display = 'none';
    });
})();
"""
)


def build_graph_page() -> str:
    """Generate docs/graph.html — an interactive force-directed graph view.

    Loads docs/data/graph.json (produced by build_graph_json) and renders
    nodes and edges on an HTML5 canvas using a vanilla-JS force simulation.
    No external JS library is required (see ADR-0016).
    """
    extra_css = textwrap.dedent("""\
        <style>
        .graph-wrap { display: flex; flex-direction: column; gap: 0.75rem; }
        #graph-canvas { width: 100%; background: #0a0f18;
          border: 1px solid var(--border); border-radius: 6px;
          cursor: grab; display: block;
          user-select: none; -webkit-tap-highlight-color: transparent; }
        #graph-canvas:active { cursor: grabbing; }
        .graph-controls { display: flex; flex-wrap: wrap; gap: 0.5rem;
          align-items: center; padding: 0.5rem 0; }
        .filter-btn { display: inline-flex; align-items: center; gap: 0.4rem;
          padding: 0.25rem 0.65rem; border: 1px solid var(--border);
          border-radius: 4px; background: var(--surface-2);
          color: var(--text); font-family: inherit; font-size: var(--text-xs);
          cursor: pointer; transition: opacity 0.15s; }
        .filter-btn:hover { border-color: var(--text-muted); }
        .filter-btn[aria-pressed="false"] { color: var(--text-muted); border-style: dashed; }
        .filter-btn[aria-pressed="false"] .fdot { opacity: 0.3; }
        .filter-btn .fdot { width: 8px; height: 8px; border-radius: 50%;
          display: inline-block; flex-shrink: 0; }
        .fcount { color: var(--text-muted); }
        .ctrl-sep { width: 1px; height: 1.4rem; background: var(--border); margin: 0 0.25rem; }
        #btn-fit { padding: 0.25rem 0.65rem; border: 1px solid var(--border);
          border-radius: 4px; background: var(--surface-2);
          color: var(--text-muted); font-family: inherit;
          font-size: var(--text-xs); cursor: pointer; }
        #btn-fit:hover { color: var(--text); border-color: var(--text-muted); }
        #node-search { padding: 0.25rem 0.6rem; border: 1px solid var(--border);
          border-radius: 4px; background: var(--surface-2);
          color: var(--text); font-family: inherit; font-size: var(--text-xs);
          width: 14rem; }
        #node-search::placeholder { color: var(--text-muted); }
        #info-panel { background: var(--surface); border: 1px solid var(--border);
          border-radius: 6px; padding: 1rem; min-height: 4.5rem;
          font-size: var(--text-sm); }
        .panel-hint { color: var(--text-muted); margin: 0; }
        .panel-row { display: flex; gap: 0.75rem; padding: 0.3rem 0;
          border-bottom: 1px solid var(--border); align-items: baseline; }
        .panel-row:last-child { border-bottom: none; }
        .panel-label { min-width: 6rem; color: var(--text-muted);
          font-size: var(--text-xs); text-transform: uppercase;
          letter-spacing: 0.05em; flex-shrink: 0; }
        .panel-rel { font-weight: 600; }
        .panel-rel-cites { color: #2dd4bf; }
        .panel-rel-related { color: #a78bfa; }
        .panel-rel-tag-overlap { color: #94a3b8; }
        .panel-rel-theme-overlap { color: #f59e0b; }
        #graph-stats { font-size: var(--text-xs); color: var(--text-muted); }
        #graph-canvas { touch-action: none; }
        .panel-item-link { font-weight: 600; }
        @media (max-width: 600px) {
          .graph-controls { gap: 0.35rem; }
          #node-search { width: 100%; }
          .ctrl-sep { display: none; }
        }
        </style>
        """)

    buttons: list[str] = []
    for rel, color, is_on in _GRAPH_RELATION_META:
        slug = rel.replace("-overlap", "")
        buttons.append(
            f'<button class="filter-btn" id="filter-{slug}" data-rel="{rel}"'
            f' aria-pressed="{str(is_on).lower()}">'
            f'<span class="fdot" style="background:{color}"></span>'
            f'{rel} <span class="fcount">…</span></button>'
        )
    controls_html = (
        '<div class="graph-controls">'
        + "".join(buttons)
        + '<span class="ctrl-sep"></span>'
        + '<button id="btn-fit">fit</button>'
        + '<span class="ctrl-sep"></span>'
        + '<input id="node-search" type="search" placeholder="Search nodes…" />'
        + "</div>"
    )

    return (
        html_head("Knowledge Graph", extra_head=extra_css)
        + html_nav("graph")
        + textwrap.dedent("""\
            <div class="page-wrap">
              <h1>Knowledge Graph</h1>
              <p id="graph-stats">Loading&hellip;</p>
            """)
        + controls_html
        + textwrap.dedent("""\
              <div class="graph-wrap">
                <canvas id="graph-canvas"></canvas>
                <div id="info-panel"><p class="panel-hint">Loading graph&hellip;</p></div>
              </div>
            </div>
            """)
        + f"<script>\n{_GRAPH_JS}\n</script>\n"
        + html_foot()
    )


def build_item_graph_section(slug: str) -> str:
    """Return HTML + JS for the mini ego-graph section injected into item pages."""
    return (
        '<section id="mini-graph-section">\n'
        "<h2>Connected items</h2>\n"
        '<p class="mini-graph-meta" id="mini-graph-count">Loading\u2026</p>\n'
        '<div class="mini-graph-wrap">\n'
        '<canvas id="mini-graph-canvas"></canvas>\n'
        "</div>\n"
        '<a class="view-full-graph" href="/Research/graph.html">View full knowledge graph \u2192</a>\n'
        "</section>\n"
        f'<script>window.GRAPH_FOCAL_SLUG = "{slug}";</script>\n'
        f"<script>\n{_MINI_GRAPH_JS}\n</script>\n"
    )


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------


def generate_site(docs_dir: Path) -> None:
    """Write every generated site file under *docs_dir*, without checking any of them."""
    print("Loading research items…")
    items, excl_stats = load_items()
    print(f"  {len(items)} items loaded")
    print(f"  {excl_stats['meta_infra']} items excluded (meta/infra)")

    print("Loading synthesis (Knowledge/) items…")
    knowledge_items = load_knowledge_items()
    print(f"  {len(knowledge_items)} synthesis items loaded")

    # Singleton tag filtering — applied to research items only
    tags_to_drop, n_dropped, n_retained = filter_singleton_tags(items)
    for item in items:
        item["tags"] = [t for t in item["tags"] if t not in tags_to_drop]
    print(f"  {n_dropped} singleton tags dropped, {n_retained} retained (sole tag for item)")

    metadata = load_metadata()

    print("Building relationship graph…")
    links = load_links(items)
    total_edges = sum(len(v) for v in links.values())

    print("Detecting threads…")
    threads = detect_threads(items, metadata)
    n_explicit = sum(1 for t in threads if t["kind"] == "explicit")
    n_implicit = sum(1 for t in threads if t["kind"] == "implicit")
    n_concept = sum(1 for t in threads if t["kind"] == "concept")
    print(
        f"  {len(threads)} threads detected "
        f"({n_explicit} explicit, {n_implicit} tag, {n_concept} concept)"
    )

    # Shared-source relationships
    shared = detect_shared_sources(items)
    n_shared = sum(len(v) for v in shared.values())

    # Build slug -> thread slugs mapping
    slug_to_threads: dict[str, list[str]] = {}
    for thread in threads:
        for item in thread["items"]:
            slug_to_threads.setdefault(item["slug"], []).append(thread["slug"])

    # slug_to_item covers both research and knowledge items so cites/related
    # links resolve correctly across the two collections.
    slug_to_item: dict[str, dict] = {item["slug"]: item for item in items}
    slug_to_item.update({item["slug"]: item for item in knowledge_items})

    # Merged list used for tag pages and all-items (research + knowledge)
    all_items = items + knowledge_items

    for name in ("data", *OWNED_DIRS):
        (docs_dir / name).mkdir(parents=True)
    copy_search_assets(docs_dir / "assets")

    # Graph artifact — serialized after singleton-tag filter and slug_to_item are ready
    print("Building graph.json…")
    (docs_dir / "data" / "graph.json").write_text(
        build_graph_json(all_items, links, slug_to_item), encoding="utf-8"
    )

    print("Building graph.html…")
    (docs_dir / "graph.html").write_text(build_graph_page(), encoding="utf-8")

    pages_written = 0

    # 1. index.html (landing) — research items only (synthesis shown separately)
    print("Building index.html…")
    (docs_dir / "index.html").write_text(build_landing(items, threads), encoding="utf-8")
    pages_written += 1

    # 2. browse.html (filterable grid) — research items only
    print("Building browse.html…")
    (docs_dir / "browse.html").write_text(build_browse(items), encoding="utf-8")
    pages_written += 1

    # 3. all-items.html (complete list, newest first) — research + knowledge
    print("Building all-items.html…")
    (docs_dir / "all-items.html").write_text(build_all_items_page(all_items), encoding="utf-8")
    pages_written += 1

    # 4. backlog.html
    print("Building backlog.html…")
    backlog_items = load_backlog_items()
    (docs_dir / "backlog.html").write_text(build_backlog_page(backlog_items), encoding="utf-8")
    pages_written += 1

    # 5. research-master.html
    print("Building research-master.html…")
    (docs_dir / "research-master.html").write_text(build_research_master_page(), encoding="utf-8")
    pages_written += 1

    # 6. Individual research item pages
    print(f"Building {len(items)} research item pages…")
    for i, item in enumerate(items):
        prev_item = items[i - 1] if i > 0 else None
        next_item = items[i + 1] if i < len(items) - 1 else None
        related = links.get(item["slug"], [])
        meta_claims = metadata.get("items", {}).get(item["slug"], {}).get("key_claims", [])
        html = build_item_page(item, prev_item, next_item, related, meta_claims, slug_to_item)
        (docs_dir / "research" / f"{item['slug']}.html").write_text(html, encoding="utf-8")
        pages_written += 1

    # 7. Knowledge (synthesis) item pages + index
    print(f"Building knowledge index + {len(knowledge_items)} synthesis item pages…")
    (docs_dir / "knowledge" / "index.html").write_text(
        build_knowledge_index_page(knowledge_items), encoding="utf-8"
    )
    pages_written += 1
    for i, item in enumerate(knowledge_items):
        prev_item = knowledge_items[i - 1] if i > 0 else None
        next_item = knowledge_items[i + 1] if i < len(knowledge_items) - 1 else None
        html = build_item_page(item, prev_item, next_item, None, None, slug_to_item)
        (docs_dir / "knowledge" / f"{item['slug']}.html").write_text(html, encoding="utf-8")
        pages_written += 1

    # 8. Tag pages — include both research and knowledge items
    tags_map: dict[str, list[dict]] = {}
    for item in all_items:
        for tag in item["tags"]:
            tags_map.setdefault(tag, []).append(item)
    print(f"Building tags index + {len(tags_map)} tag pages…")
    (docs_dir / "tags" / "index.html").write_text(build_tags_index(tags_map), encoding="utf-8")
    pages_written += 1
    for tag, tag_items in tags_map.items():
        html = build_tag_page(tag, tag_items)
        (docs_dir / "tags" / page_file(tag)).write_text(html, encoding="utf-8")
        pages_written += 1

    # 8b. Theme pages — canonical vocabulary (themes: field)
    themes_map: dict[str, list[dict]] = {}
    for item in all_items:
        for theme in item_themes(item):
            themes_map.setdefault(theme, []).append(item)
    print(f"Building themes index + {len(themes_map)} theme pages…")
    (docs_dir / "themes" / "index.html").write_text(
        build_themes_index(themes_map), encoding="utf-8"
    )
    pages_written += 1
    for theme, theme_items in themes_map.items():
        html = build_theme_page(theme, theme_items)
        (docs_dir / "themes" / page_file(theme)).write_text(html, encoding="utf-8")
        pages_written += 1

    # 9. Thread pages
    print(f"Building threads.html + {len(threads)} thread pages…")
    (docs_dir / "threads.html").write_text(build_threads_listing(threads), encoding="utf-8")
    pages_written += 1
    for thread in threads:
        html = build_thread_page(thread)
        (docs_dir / "threads" / f"{thread['slug']}.html").write_text(html, encoding="utf-8")
        pages_written += 1

    # 10. search.html
    print("Building search.html…")
    (docs_dir / "search.html").write_text(build_search_page(), encoding="utf-8")
    pages_written += 1

    # 10b. synthesis-candidates.html — items grouped by shared themes (≥2)
    print("Building synthesis-candidates.html…")
    (docs_dir / "synthesis-candidates.html").write_text(
        build_synthesis_candidates_page(items), encoding="utf-8"
    )
    pages_written += 1

    # 11. search-index.json — includes both research and knowledge items
    print("Building search-index.json…")
    (docs_dir / "search-index.json").write_text(
        build_search_index(all_items, metadata, slug_to_threads), encoding="utf-8"
    )

    # 12. threads-index.json
    print("Building threads-index.json…")
    (docs_dir / "threads-index.json").write_text(
        build_threads_index_json(threads), encoding="utf-8"
    )

    # 13. .nojekyll
    (docs_dir / ".nojekyll").write_text("", encoding="utf-8")

    unique_tags = len({t for item in all_items for t in item["tags"]})
    n_with_claims = sum(
        1 for item in items if metadata.get("items", {}).get(item["slug"], {}).get("key_claims")
    )

    print("\nGenerated.")
    print(f"  {len(items)} research items processed")
    print(f"  {len(knowledge_items)} synthesis items processed")
    print(f"  {excl_stats['meta_infra']} items excluded (meta/infra)")
    print(f"  {pages_written} pages written")
    print(f"  {unique_tags} unique tags (after singleton filtering)")
    print(f"  {n_dropped} singleton tags dropped / {n_retained} retained")
    print(
        f"  {len(threads)} threads ({n_explicit} explicit, {n_implicit} tag, {n_concept} concept)"
    )
    print(f"  {total_edges} edges loaded")
    print(f"  {n_shared} shared-source relationships added")
    print(f"  {n_with_claims} items with key claims")


def publish_site(staging_dir: Path, docs_dir: Path) -> None:
    """Swap a checked build into place as *docs_dir*.

    Files the builder does not own (the vocabularies) are carried over. The swap is two
    renames, so a failure at any point leaves the old site whole. *staging_dir* must be on
    the same disk as *docs_dir*.
    """
    for path in docs_dir.rglob("*"):
        name = path.relative_to(docs_dir)
        kept = staging_dir / name
        if path.is_file() and name.parts[0] not in OWNED_DIRS and not kept.exists():
            kept.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(path, kept)
    previous_dir = staging_dir.with_name("previous")
    docs_dir.rename(previous_dir)
    try:
        staging_dir.rename(docs_dir)
    except BaseException:
        previous_dir.rename(docs_dir)
        raise


def main() -> None:
    """Build the site, check every file, and publish to docs/ only when all are valid.

    Exits with an error, and leaves docs/ as it was, when any file is invalid.
    """
    with tempfile.TemporaryDirectory(dir=DOCS_DIR.parent, prefix=".site-build-") as tmp:
        staging_dir = Path(tmp) / "docs"
        generate_site(staging_dir)
        print("Checking every generated file…")
        try:
            validate_output(staging_dir)
        except InvalidOutputError as exc:
            sys.exit(f"ERROR: nothing published. {exc}")
        publish_site(staging_dir, DOCS_DIR)
    print(f"\nBuild complete: all files valid, published to {DOCS_DIR}.")


if __name__ == "__main__":
    main()
