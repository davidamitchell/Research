# 2026-12-23 -- Post-mortem: item titles missing on the all-items page

Status: written after the fix in PR #711. Claims are labelled **[fact]** (verified against code, git history, or the live site), **[inference]** (reasoned from facts, not directly confirmed), or **[unknown]** (not established).

## Summary

On the published GitHub Pages site, cards on `all-items.html` (and every other page that renders cards) lost their visible titles. The cause was a two-stage defect in `scripts/build_site.py`:

1. A May change nested `<a class="tag">` elements inside the card's outer `<a class="card">`. Nested anchors are invalid HTML, so browsers split each card into several sibling nodes.
2. A December change to `BROWSE_JS` re-appended every `.card` node in search-score order. Only the title/date fragment carried the `.card` class, so only that fragment moved, and titles ended up at the bottom of the grid.

Nothing between a commit and publication parses or renders the generated HTML, so neither stage was caught.

## Impact

- **[fact]** Every page rendered through `render_card` is affected: all-items, browse, landing recent list, knowledge index, tag pages, theme pages and thread pages.
- **[fact]** Live DOM on all-items showed 1,452 children in `.card-grid` (three per card), with the first child a `card-tags` element, not a card.
- **[fact]** The raw HTML contained every title. The titles were present in the source and were lost by the parser and the JS, which is why a source-level check looked fine.
- **[unknown]** When users first saw the breakage, and how many were affected.

## Timeline

| Date | Commit / event | What happened |
|---|---|---|
| 2026-05-23 | `14a485ae` (PR #592, W-0079, bundled with W-0076 to W-0081) | **[fact]** `render_card` badges changed from `<span class="tag">` to `<a class="tag" href="/Research/themes/...">` inside `<a class="card">`. Tests added checked substring presence. The progress log retro states TDD was applied and does not mention `swe` or `code-review`. |
| 2026-05-23 | Same PR's retro | **[fact]** The retro (`progress/2026-05-23-w-0076-through-w-0081-themes.md`, lines 45 to 53) names "tests check presence but not structure" as a pattern and recommends structural assertions. The lesson was not applied to the card markup. |
| 2026-12-12 | `88efc024` (W-0083/W-0084, inside PR #704 "BACKLOG triage") | **[fact]** `applyFilters()` in `BROWSE_JS` now sorts cards by score and `appendChild`s each `.card`. Tests: scorer unit tests, `assert ".sort(" in BROWSE_JS`, and a Playwright check of `data-*` attributes on the first visible `.card`. All pass on the split DOM. No progress log entry exists for this commit. |
| 2026-12-23 | Reported by owner | Investigation, fix (PR #711), post-mortem. |

## Root cause analysis

### Mechanism
- **[fact]** HTML parsers close an open `<a>` when another `<a>` starts. The card therefore became: a `.card` fragment holding the title and date, then separate `card-tags` and `card-excerpt` siblings.
- **[inference]** Before December the split probably already degraded layout and click behaviour (the card was no longer one link). The reorder made the loss of titles visible. I have not reproduced both revisions in a browser, so the 203 days between the two commits is the interval between commits, not proven symptom-free time.

### Five-plus whys
1. **Why did titles vanish?** The browse script moved only the title/date fragments to the bottom of the grid. **[fact]**
2. **Why were only fragments moved?** Each card had been split by the parser, and only the first fragment kept the `.card` class. **[fact]**
3. **Why was the card split?** Theme badges were anchors nested inside the card anchor, which is invalid HTML. **[fact]**
4. **Why did invalid HTML ship and stay?** No automated step between commit and publication parses or renders the output. **[fact]**
   - CI (`ci.yml`) runs ruff and pytest only.
   - The Playwright spec (`tests/ui/site-ui.spec.js`) is not run by any workflow, and its browse check never asserts a visible `.card-title`.
   - `build_site.yml` builds and commits `docs/` with `[skip ci]` and no validation or smoke test.
   - Unit tests at both commits asserted substrings, `data-*` attributes, or JS source strings, all of which pass on the split DOM.
5. **Why is there no such check?** Two contributing causes.
   - **[fact]** The generator is about 4,390 lines of f-string HTML with embedded CSS and JS, 66 top-level functions and no structural representation of HTML. It has no single point where output could be validated.
   - **[inference]** The repo's gates (checklist, `swe`/`tdd`/`code-review`, failure-pattern table, retro questions) are tuned to research prose and code logic. None names "a component that produces a file must ensure the file is valid". `tdd` and `code-review` require oracles and correctness checks, but neither prescribes validity of generated artefacts.
6. **Why did the later JS change not surface it?** It was a cross-component coupling: JS assumes one `.card` equals one DOM node, while Python markup elsewhere decides that. **[fact]** The change was bundled in a large triage PR with no log of its own. **[unknown]** whether any review or branch protection ran on PR #704.
7. **Why does the process not learn?** **[fact]** The May retro identified "presence not structure" and proposed a convention, yet nothing converted it into a test, gate or checklist item. **[inference]** Retros in this repo produce notes, not enforcement, and the retro questions ask "did the process work", not "what would have caught a rendering regression".

### Claims examined and withdrawn
- "The `tdd` carve-out for generated code with no testable logic caused this." Withdrawn. **[fact]** The carve-out concerns generated code without testable logic, and conditional generated code is not exempt. **[unknown]** whether the author invoked it.
- "The design step or the trivial exemption was skipped." Withdrawn. **[unknown]**; agent session logs for #592 and #704 were not inspected.
- "The skills update would have helped." **[fact]** False. The 22 upstream commits (`f1c8c45` to `63c74db`) touch only backlog-manager, backlog-worker, README, CHANGELOG and `work/`; `tdd`, `code-review` and `swe` are unchanged.

## What went well
- The raw-HTML check against the live site plus a Playwright DOM inspection located the real cause quickly.
- The fix was small and the regression tests fail on the pre-fix code.

## What is not known
- Whether `swe`, `tdd` or `code-review` were applied in PR #592 or #704, and whether reviews or required checks ran.
- Whether the Playwright spec was ever run locally.
- Why #592 chose anchors for badges (the intent was presumably direct theme navigation).
- Whether other builders have nested anchors. Investigators found none across 15 builders on real data, but `build_item_page` (which uses `autolink_html`) was not completed, and four other `class="tag"` anchor sites (near lines 2525, 2528, 2690, 2759, 2883) were not confirmed to sit outside another anchor.

## Adversarial review outcomes

Two reviewers attacked the draft. Accepted changes:
- Trigger and mechanism are stated as supported by the DOM inspection but not by a before/after reproduction.
- The 203 days is described as an interval between commits.
- The `tdd` carve-out and skipped-step claims were removed.
- The retro-learning gap was added (the lesson was written down and not enforced).
- Playwright assertion design was tightened: one visible title is not enough, because a title can exist after being moved away from its badges and excerpt.
- The test helper is described as a nested-anchor and tag-balance check, not a conformance validator.
- The fix has a user-facing cost, recorded below.

## Fix and trade-off

- **[fact]** PR #711 renders card theme badges as `<span class="tag">` again. The existing `.card .tag { cursor: default }` CSS already expected that.
- **[fact]** This removes direct theme navigation from cards. Themes remain reachable via the Themes nav and item pages.
- **[unknown]** Whether direct badge links are a requirement. If they are, use sibling links inside a non-anchor card container.

## Actions

Priority order. None below the first has been done.

1. **Tests (PR #711).** Well-formedness helper (`_assert_well_formed_html`: nested `<a>`, mismatched or unclosed tags) with a parametrized test over `build_all_items_page`, `build_browse`, `build_knowledge_index_page`, `build_tag_page`, `build_theme_page`. All six tests failed before the fix. Follow-ups: rename the helper to reflect what it checks, and extend it to item, thread and landing pages.
2. **Post-build scan.** Validate every emitted page after the build, with an html5lib strict-mode trial. Treat a single write choke point as optional; a templating migration is not needed to prevent recurrence.
3. **Browser smoke test gating publication.** Serve the already-built output with server reuse disabled and assert that every card has a non-empty title linking to the right item, grouped with its own badges and excerpt, both initially and after filtering. Run it on PRs and in `build_site.yml` before publishing. Serialise builds so validated output matches the committed parent.
4. **Repo instructions.** Add a checklist item ("a component that produces a file must validate that file, with observable red/green evidence"), a failure-pattern row, and a retro question ("what would have caught a rendering regression?", with the answer required to become a test or gate). Require focused PRs or explicit independent review for bundled changes.
5. **Skills repo (separate PR to `davidamitchell/Skills`).** `tdd`: oracle guidance for generated artefacts, and clarify the carve-out. `code-review`: add a producer-output question beside the input-validation one. The submodule is read-only here.
6. **Decide on badge links** (see trade-off above).

## Mini-Retro

1. **Did the process work?** Partly. The investigation was evidence-led once I stopped asserting causes I had not verified.
2. **What slowed down or went wrong?** I first named the wrong commit as the cause of the visible bug, then presented unverified claims about skill usage as fact. The user caught both.
3. **What single change would prevent this next time?** Label each claim fact, inference or unknown as it is written, and run a browser against the output before calling a rendering fix done.
4. **Is this a pattern?** Yes. "Tests check presence, not structure" is the same pattern as the May retro, now seen twice.
5. **Does any documentation need updating?** Yes, see actions 4 and 5. `.github/copilot-instructions.md` and the Skills repo are not changed in this PR.
6. **Do the default instructions need updating?** Yes, action 4. Held back because this PR is the post-mortem and the fix, and the instruction change deserves its own review.
