#!/usr/bin/env python3
"""Check that every generated site file obeys the syntax rules of its format.

Each format is judged by a strict checker that is independent of the generator:

  .html           the Nu Html Checker (vnu), the reference HTML validator
  inline scripts  node's JavaScript parser (JSON data blocks: the JSON parser)
  .js             node's JavaScript parser, as ES modules
  .json           Python's JSON parser, refusing NaN and Infinity

A file in any other format is reported as an error, because nothing here can check it.

Usage:
  python scripts/validate_output.py <directory>

Requires: Java 11+, Node 20+ and `npm install` (vnu is a pinned npm dependency).
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlparse

REPO_ROOT = Path(__file__).parent.parent
VNU_JAR = REPO_ROOT / "node_modules" / "vnu-jar" / "build" / "dist" / "vnu.jar"
MAX_ERRORS_SHOWN = 20

_CLASSIC_SCRIPT_TYPES = frozenset({"", "text/javascript", "application/javascript"})
_JSON_SCRIPT_TYPES = frozenset({"application/json", "application/ld+json", "importmap"})

# Parses each [name, code] pair on stdin as a classic script and prints the failures.
_CHECK_SCRIPTS_JS = """
const vm = require('node:vm');
const failures = [];
for (const [name, code] of JSON.parse(require('node:fs').readFileSync(0, 'utf8'))) {
  try { new vm.Script(code); } catch (error) { failures.push([name, String(error)]); }
}
console.log(JSON.stringify(failures));
"""


class InvalidOutputError(Exception):
    """Generated output breaks the syntax rules of its format, or could not be checked."""


class _ScriptCollector(HTMLParser):
    """Collect the type and source of every inline <script>."""

    def __init__(self) -> None:
        super().__init__()
        self.scripts: list[tuple[str, str]] = []
        self._type: str | None = None
        self._code: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag == "script" and "src" not in dict(attrs):
            self._type = (dict(attrs).get("type") or "").strip().lower()
            self._code = []

    def handle_data(self, data: str) -> None:
        if self._type is not None:
            self._code.append(data)

    def handle_endtag(self, tag: str) -> None:
        if tag == "script" and self._type is not None:
            self.scripts.append((self._type, "".join(self._code)))
            self._type = None


def _run(command: list[str], stdin: str | None = None) -> subprocess.CompletedProcess[str]:
    # Java drops files whose names the locale cannot spell, so never inherit an ASCII one.
    env = os.environ | {"LC_ALL": "C.UTF-8"}
    try:
        return subprocess.run(
            command, input=stdin, capture_output=True, encoding="utf-8", check=False, env=env
        )
    except FileNotFoundError as exc:
        raise InvalidOutputError(f"cannot check the output: {command[0]} is missing") from exc


def _json_error(text: str) -> str | None:
    """Return why *text* is not valid JSON, or None when it is."""

    def refuse(constant: str) -> None:
        raise ValueError(f"{constant} is not valid JSON")

    try:
        json.loads(text, parse_constant=refuse)
    except ValueError as exc:
        return str(exc)
    return None


def _html_errors(root: Path) -> list[str]:
    """Run the Nu Html Checker over every HTML file under *root*."""
    if not VNU_JAR.exists():
        raise InvalidOutputError(f"cannot check HTML: {VNU_JAR} is missing, run `npm install`")
    # A deeper stack than Java's default: the longest page nests past it.
    command = ["java", "-Xss8m", "-jar", str(VNU_JAR)]
    command += ["--errors-only", "--exit-zero-always", "--format", "json"]
    result = _run([*command, "--skip-non-html", str(root)])
    # Java may print its own notices on lines before the report.
    report = next((line for line in result.stderr.split("\n") if line.startswith("{")), "")
    if result.returncode != 0 or not report:
        raise InvalidOutputError(f"the HTML checker failed: {result.stderr.strip()[-1000:]}")
    errors = []
    for message in json.loads(report)["messages"]:
        if message["type"] == "info":
            continue
        name = Path(unquote(urlparse(message.get("url", "")).path))
        where = name.relative_to(root) if name.is_relative_to(root) else name
        errors.append(f"{where}:{message.get('lastLine', '?')}: {message.get('message')}")
    return errors


def _module_errors(name: str, code: str) -> list[str]:
    """Check one ES module with node."""
    with tempfile.TemporaryDirectory() as tmp:
        module = Path(tmp) / "module.mjs"
        module.write_text(code, encoding="utf-8")
        result = _run(["node", "--check", str(module)])
    if result.returncode == 0:
        return []
    reason = [line for line in result.stderr.splitlines() if "Error" in line]
    return [f"{name}: {reason[0] if reason else result.stderr.strip()[:300]}"]


def _inline_script_errors(root: Path, pages: list[Path]) -> list[str]:
    """Check every inline script in *pages*; identical scripts are parsed once."""
    errors: list[str] = []
    classic: dict[str, str] = {}
    modules: dict[str, str] = {}
    for page in pages:
        collector = _ScriptCollector()
        collector.feed(page.read_text(encoding="utf-8"))
        collector.close()
        name = f"{page.relative_to(root)}: inline script"
        for script_type, code in collector.scripts:
            if script_type in _CLASSIC_SCRIPT_TYPES:
                classic.setdefault(code, name)
            elif script_type == "module":
                modules.setdefault(code, name)
            elif script_type in _JSON_SCRIPT_TYPES:
                if reason := _json_error(code):
                    errors.append(f"{name}: {reason}")
            else:
                errors.append(f"{name}: no checker for script type {script_type!r}")
    for code, name in modules.items():
        errors += _module_errors(name, code)
    if classic:
        pairs = json.dumps([[name, code] for code, name in classic.items()])
        result = _run(["node", "-e", _CHECK_SCRIPTS_JS], stdin=pairs)
        if result.returncode != 0:
            raise InvalidOutputError(f"the script checker failed: {result.stderr.strip()[-1000:]}")
        errors += [f"{name}: {reason}" for name, reason in json.loads(result.stdout)]
    return errors


def find_errors(root: Path) -> list[str]:
    """Return one line per syntax error in the files under *root*."""
    root = root.resolve()
    files = sorted(path for path in root.rglob("*") if path.is_file())
    pages = [path for path in files if path.suffix == ".html"]
    if not pages:
        raise InvalidOutputError(f"no HTML pages to check in {root}")
    errors = _html_errors(root) + _inline_script_errors(root, pages)
    for path in files:
        name = str(path.relative_to(root))
        if path.suffix == ".json":
            if reason := _json_error(path.read_text(encoding="utf-8")):
                errors.append(f"{name}: {reason}")
        elif path.suffix == ".js":
            errors += _module_errors(name, path.read_text(encoding="utf-8"))
        elif path.suffix != ".html" and path.stat().st_size > 0:
            errors.append(f"{name}: no checker for this format")
    return errors


def validate_output(root: Path) -> None:
    """Raise InvalidOutputError, naming each file and rule broken, unless all is valid."""
    errors = find_errors(root)
    if errors:
        shown = "\n".join(f"  {error}" for error in errors[:MAX_ERRORS_SHOWN])
        more = len(errors) - MAX_ERRORS_SHOWN
        tail = f"\n  … and {more} more" if more > 0 else ""
        raise InvalidOutputError(f"{len(errors)} syntax error(s) in the output:\n{shown}{tail}")


if __name__ == "__main__":
    try:
        validate_output(Path(sys.argv[1]))
    except InvalidOutputError as exc:
        sys.exit(f"ERROR: {exc}")
