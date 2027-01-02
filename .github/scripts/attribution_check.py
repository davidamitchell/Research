"""Fail on AI session links and AI credit lines in commits, titles and added lines; strip them from descriptions.

As `attribution_check.py strip <file>` it removes them from a commit message, for workflows that commit.

Reads the GitHub event that started the workflow. Used by .github/workflows/no-ai-attribution.yml, which other
repositories call.
"""

from __future__ import annotations

import json
import os
import re
import subprocess
import sys
import urllib.request

# A link with a real session id, anywhere. Naming a pattern in prose does not match.
LINKS = [
    r"claude\.ai/code/(?:session_[A-Za-z0-9]{12,}|project/chan_[A-Za-z0-9]{8,})",
    r"github\.com/copilot/tasks/[0-9a-f-]{20,}",
    r"github\.com/[\w.-]+/[\w.-]+/sessions/[0-9a-f-]{20,}",
    r"claude\.ai/(?:share|chat)/[0-9a-f-]{20,}",
    r"chatgpt\.com/(?:share|codex/tasks)/[\w-]{12,}",
    r"jules\.google\.com/task/\d{6,}",
]
# Lines the tools add to messages and descriptions.
CREDITS = [
    r"^\s*(?:Claude-Session|Agent-Logs-Url):",
    r"^\s*Co-authored-by:.*(?:\bClaude\b|Copilot|\bCodex\b|\bGemini\b|\bCursor\b|\baider\b|\bDevin\b"
    r"|google-labs-jules|@anthropic\.com|@openai\.com)",
    r"^(?:[\s_*>-]|<!--)*(?:\U0001F916\s*)?(?:Generated|Created) (?:with|by|using) \[?"
    r"(?:Claude Code|Claude\b|(?:GitHub )?Copilot|Codex|Gemini|Cursor|Devin|Jules)",
]
FLAGS = re.IGNORECASE | re.MULTILINE


def found(text: str, rules: list[str] = LINKS + CREDITS) -> str | None:
    for rule in rules:
        match = re.search(rule, text or "", FLAGS)
        if match:
            return match.group(0).strip()
    return None


def strip_description(body: str) -> str:
    """The description without credit lines and session links. A link inside a sentence goes; the sentence stays."""
    kept = []
    for line in body.replace("\r\n", "\n").split("\n"):
        if found(line, CREDITS):
            continue
        for rule in LINKS:
            line = re.sub(
                r"(?:https?://)?(?:www\.)?" + rule + r"\S*?(?=[)\]>\s,.]|$)", "(link removed)", line
            )
        kept.append(line)
    text = "\n".join(kept).rstrip()
    while text.endswith("\n---") or text == "---":
        text = text[:-3].rstrip()
    return text


def strip_message(path: str) -> int:
    """A commit-msg hook for automated workflows: drop the lines before they are committed."""
    with open(path, encoding="utf-8") as handle:
        message = handle.read()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(strip_description(message) + "\n")
    return 0


def git(*args: str) -> str:
    return subprocess.run(
        ["git", *args], check=True, capture_output=True, text=True, errors="replace"
    ).stdout


def commit_failures(shas: list[str]) -> list[str]:
    failures = []
    for sha in shas:
        hit = found(git("log", "-1", "--format=%B", sha))
        if hit:
            failures.append(f'commit {sha[:7]}: its message holds "{hit}"')
        diff = git("show", "--no-color", "-U0", "--format=", sha)
        lines = "\n".join(
            line[1:]
            for line in diff.splitlines()
            if line.startswith("+") and not line.startswith("+++")
        )
        hit = found(lines, LINKS)
        if hit:
            failures.append(f'commit {sha[:7]}: an added line holds "{hit}"')
    return failures


def patch_description(url: str, body: str, token: str) -> None:
    request = urllib.request.Request(
        url,
        data=json.dumps({"body": body}).encode(),
        method="PATCH",
        headers={"Authorization": f"Bearer {token}", "Accept": "application/vnd.github+json"},
    )
    urllib.request.urlopen(request, timeout=30).close()


def main() -> int:
    with open(os.environ["GITHUB_EVENT_PATH"], encoding="utf-8") as handle:
        event = json.load(handle)
    failures: list[str] = []
    pull = event.get("pull_request")
    if pull:
        shas = git("rev-list", f"{pull['base']['sha']}..{pull['head']['sha']}").split()
        hit = found(pull["title"])
        if hit:
            failures.append(f'the title holds "{hit}"')
        body = pull.get("body") or ""
        if found(body):
            try:
                patch_description(pull["url"], strip_description(body), os.environ["GITHUB_TOKEN"])
                print("Removed session links and credit lines from the description.")
            except OSError as error:
                failures.append(
                    f'the description holds "{found(body)}" and could not be edited: {error}'
                )
    else:
        before, after = event["before"], event["after"]
        span = after if set(before) == {"0"} else f"{before}..{after}"
        shas = git("rev-list", "--max-count=250", span).split()
    failures += commit_failures(shas)
    for failure in failures:
        print(f"::error::{failure}")
    if failures:
        print(
            "\nRewrite the commit or title without that text. See the rule in this repository's backlog."
        )
        return 1
    print(f"Checked {len(shas)} commit(s): no session links or credit lines.")
    return 0


if __name__ == "__main__":
    sys.exit(strip_message(sys.argv[2]) if sys.argv[1:2] == ["strip"] else main())
