"""Tests for the site builder's output check (scripts/validate_output.py, W-0088)."""

from __future__ import annotations

import os
import re
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent.parent / "scripts"))

import build_site
import validate_output
from validate_output import VNU_JAR, InvalidOutputError

# In CI the checker must be installed: a missing checker fails there and never skips.
pytestmark = pytest.mark.skipif(
    not VNU_JAR.exists() and not os.getenv("CI"),
    reason="needs `npm install` (the Nu Html Checker)",
)

VALID_PAGE = (
    '<!DOCTYPE html>\n<html lang="en"><head><title>T</title></head>'
    "<body><p>Hello</p>{}</body></html>\n"
)


def _write_site(root: Path, body: str = "", **files: str) -> Path:
    root.mkdir(exist_ok=True)
    (root / "index.html").write_text(VALID_PAGE.format(body), encoding="utf-8")
    for name, text in files.items():
        (root / name.replace("__", ".")).write_text(text, encoding="utf-8")
    return root


def test_valid_site_passes(tmp_path: Path) -> None:
    root = _write_site(
        tmp_path / "site",
        '<script>var a = "x < y";</script><script type="module">import "./a.js";</script>',
        data__json='{"a": 1.5}',
        module__js="export const a = 1;",
        __nojekyll="",
    )
    validate_output.validate_output(root)


def test_every_broken_syntax_rule_is_reported_against_its_file(tmp_path: Path) -> None:
    """One invalid sample per rule: the check must name each file it breaks."""
    pages = {
        "nested_link": '<a href="/x">card <a href="/y">tag</a></a>',
        "button_in_link": '<a href="/x"><button>b</button></a>',
        "block_in_inline": "<span><div>d</div></span>",
        "unclosed": "<div><p>text</p>",
        "bad_reference": "<p>a &gt b</p>",
        "bad_href": '<p><a href="https://example.com/a]">a</a></p>',
        "duplicate_attribute": '<p class="a" class="b">x</p>',
        "bad_script": "<script>var a = ;</script>",
        "bad_module": '<script type="module">import from;</script>',
        "bad_data_block": '<script type="application/json">{"a": }</script>',
        "unknown_script": '<script type="text/x-unknown">?</script>',
    }
    root = _write_site(
        tmp_path / "site",
        nan__json='{"a": NaN}',
        cut__json='{"a": 1',
        broken__js="export const = 1;",
        feed__xml="<rss/>",
    )
    for name, body in pages.items():
        (root / f"{name}.html").write_text(VALID_PAGE.format(body), encoding="utf-8")

    errors = validate_output.find_errors(root)

    expected = {f"{name}.html" for name in pages}
    expected |= {"nan.json", "cut.json", "broken.js", "feed.xml"}
    assert {error.split(":")[0] for error in errors} == expected
    with pytest.raises(InvalidOutputError, match=r"nested_link\.html"):
        validate_output.validate_output(root)


@pytest.mark.parametrize("missing", ["checker", "java", "pages"])
def test_a_check_that_cannot_run_is_a_failure(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, missing: str
) -> None:
    root = _write_site(tmp_path / "site")
    if missing == "checker":
        monkeypatch.setattr(validate_output, "VNU_JAR", tmp_path / "absent.jar")
    elif missing == "java":
        monkeypatch.setenv("PATH", str(tmp_path))
    else:
        (root / "index.html").unlink()
    with pytest.raises(InvalidOutputError):
        validate_output.validate_output(root)


def test_invalid_page_is_found_whatever_its_name_and_locale(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    root = _write_site(tmp_path / "site")
    (root / "é.html").write_text(VALID_PAGE.format("<div>"), encoding="utf-8")
    monkeypatch.setenv("LC_ALL", "C")
    assert {error.split(":")[0] for error in validate_output.find_errors(root)} == {"é.html"}


def _fake_checker(monkeypatch: pytest.MonkeyPatch, tmp_path: Path, report: str, code: int) -> None:
    """Put a `java` first on PATH that prints *report* and exits with *code*."""
    fake = tmp_path / "bin" / "java"
    fake.parent.mkdir()
    fake.write_text(f"#!/bin/sh\ncat >&2 <<'END'\n{report}\nEND\nexit {code}\n", encoding="utf-8")
    fake.chmod(0o755)
    monkeypatch.setenv("PATH", f"{fake.parent}{os.pathsep}{os.environ['PATH']}")


@pytest.mark.parametrize(("report", "code"), [('{"messages":[]}', 3), ("crashed", 0)])
def test_checker_that_fails_is_never_read_as_valid(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, report: str, code: int
) -> None:
    root = _write_site(tmp_path / "site")
    _fake_checker(monkeypatch, tmp_path, report, code)
    with pytest.raises(InvalidOutputError, match="the HTML checker failed"):
        validate_output.validate_output(root)


@pytest.mark.parametrize("kind", ["error", "non-document-error"])
def test_every_kind_of_checker_error_is_reported(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, kind: str
) -> None:
    """U+2028 can appear in the report; it does not end the line."""
    root = _write_site(tmp_path / "site")
    report = f'{{"messages":[{{"type":"{kind}","message":"left\u2028right"}}]}}'
    _fake_checker(monkeypatch, tmp_path, report, 0)
    (error,) = validate_output.find_errors(root)
    assert "left\u2028right" in error


def _use_generated_page(monkeypatch: pytest.MonkeyPatch, docs: Path, body: str) -> None:
    def generate(staging: Path) -> None:
        assert staging.parent.parent == docs.parent, "a rename needs the same disk"
        _write_site(staging, body)
        (staging / "research").mkdir()
        (staging / "research" / "new.html").write_text(VALID_PAGE.format(""), encoding="utf-8")

    monkeypatch.setattr(build_site, "generate_site", generate)
    monkeypatch.setattr(build_site, "DOCS_DIR", docs)


def _published(docs: Path) -> dict[str, str]:
    return {
        str(path.relative_to(docs)): path.read_text(encoding="utf-8")
        for path in docs.rglob("*")
        if path.is_file()
    }


def _existing_docs(tmp_path: Path) -> Path:
    docs = tmp_path / "docs"
    (docs / "research").mkdir(parents=True)
    (docs / "index.html").write_text("old", encoding="utf-8")
    (docs / "research" / "stale.html").write_text("old", encoding="utf-8")
    (docs / "tag-vocabulary.md").write_text("kept", encoding="utf-8")
    return docs


def test_build_with_an_invalid_page_publishes_nothing(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    docs = _existing_docs(tmp_path)
    before = _published(docs)
    _use_generated_page(monkeypatch, docs, '<a href="/x">card <a href="/y">tag</a></a>')

    with pytest.raises(SystemExit) as stopped:
        build_site.main()

    # sys.exit with a message prints it and gives the process exit status 1.
    assert re.search(r"nothing published.*index\.html.*“a”", str(stopped.value.code), re.DOTALL)
    assert _published(docs) == before
    assert [path.name for path in tmp_path.iterdir()] == ["docs"]


@pytest.mark.parametrize("failure", [OSError, KeyboardInterrupt])
def test_publish_that_fails_part_way_leaves_the_old_site_whole(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, failure: type[BaseException]
) -> None:
    docs = _existing_docs(tmp_path)
    before = _published(docs)
    _use_generated_page(monkeypatch, docs, "")
    rename = Path.rename

    def fail_on_new_site(path: Path, target: Path) -> Path:
        if target == docs and "Hello" in (path / "index.html").read_text(encoding="utf-8"):
            raise failure
        return rename(path, target)

    monkeypatch.setattr(Path, "rename", fail_on_new_site)
    with pytest.raises(failure):
        build_site.main()

    assert _published(docs) == before


def test_valid_build_replaces_generated_pages_and_keeps_other_files(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    docs = _existing_docs(tmp_path)
    _use_generated_page(monkeypatch, docs, "")

    build_site.main()

    published = _published(docs)
    assert set(published) == {"index.html", "research/new.html", "tag-vocabulary.md"}
    assert "Hello" in published["index.html"]
