# ADR-0020: The site builder validates its output before publishing

Date: 2026-12-26
Status: accepted

## Context

`scripts/build_site.py` builds HTML by joining strings and wrote it straight into `docs/`, where GitHub Pages serves it. Nothing checked the result. On 2026-05-23 a change put links inside links, which HTML forbids, and on 2026-12-12 a second change moved the titles of the already broken cards to the bottom of `all-items.html` and `browse.html` (see `progress/2026-12-23-postmortem-card-nested-anchor.md`). A strict check of the repaired site still found invalid links on 45 of 606 pages.

New research reaches the site through workflows that push to `main` without a pull request, so a check that runs only on pull requests would not see it.

The owner's rule is that whatever produces output ensures that output is syntactically valid (the Output Rule in the `swe` skill).

## Decision

1. The builder generates the whole site in a temporary directory beside `docs/`, checks every file with `scripts/validate_output.py`, and swaps it into place, by renaming, only when every file is valid. Otherwise it exits with an error naming each file and rule broken, and `docs/` keeps its previous content.
2. HTML is checked by the Nu Html Checker, installed as the pinned npm dependency `vnu-jar`. Scripts are checked by node's own parser and JSON by Python's, refusing `NaN` and `Infinity`.
3. A missing checker, or a file in a format with no checker, is an error. It is never skipped.
4. Ordinary item text does not stop the site, on an item's own page or on `research-master.html`, which copies it. A placeholder or malformed address, or an HTML tag other than `<br>`, is shown as text, and a heading that skips a level is raised to the next one. A comment written across several paragraphs is shown too, so that an unclosed one cannot hide the text after it.
5. CI builds and checks the whole site on every push and pull request.

## Consequences

### Positive
- Invalid output cannot be published, whichever change or research item causes it.
- The rules come from the format's reference checker, so the repo does not maintain its own list.

### Negative / Trade-offs
- One invalid page stops the whole site from updating until it is fixed. The site keeps serving the last valid build.
- A build needs Java 11 or later, and takes about 20 seconds longer.
- A newer `vnu-jar` can report errors the old one did not, so its version is pinned exactly.

### Not covered
- Whether the content is correct or complete: that needs its own tests.
- What a script does to a page after it loads: that needs a browser test (W-0092).
- JavaScript in `on…` attributes and `javascript:` links, HTML inside `srcdoc`, and duplicate keys or unpaired surrogates in JSON.
- Unusual content the builder does not expect can still stop a build. The error names the file and the rule.
- Control characters pasted into an item still stop the build, because the item file itself needs repairing.

## Alternatives considered

- **html5lib in strict mode.** Python only and faster, but it reports parse errors, not every nesting rule: a button inside a link passes.
- **A hand-written nesting check.** It would catch only the rules someone thought to write down.
- **Replace string joining with an HTML builder or templates.** Escaping would improve, but most builders still allow illegal nesting, so the finished pages would need the same check. It would also mean rewriting about 4,400 lines.
- **Check only in CI.** Research commits go straight to `main` and would bypass it.
