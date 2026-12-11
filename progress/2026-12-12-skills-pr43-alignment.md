# 2026-12-12 -- Align Research with the Skills PR #43 changes

**Completed:**
- Mapped every place Research reads a skill. Nothing parses skill text; skills reach Research only as agent instructions, through the weekly submodule sync (Monday 06:00 UTC, `[skip ci]`). Completed items are never re-reviewed automatically.
- `research-review-prompt.md`: a missing skill now gives `CANNOT_AUDIT` and `OVERALL: FAIL` instead of a pass; an incomplete item gives `ITEM_INCOMPLETE` with an `OVERALL` line; labels follow speculation-control's table, with `Speculation:` and `Opinion:` only where the question invites them; every claim still carries a label (this repo's convention, so the skill's common-knowledge exemption does not apply); only `SKILL.md` files under `.github/skills/` apply.
- `research-review.yml` and new `scripts/review_verdict.sh`: the verdict is PASS only when the last `OVERALL` line is `OVERALL: PASS` and no check says `CANNOT_AUDIT` or `ITEM_INCOMPLETE` (fail closed); tested on ten sample reports.
- `research-prompt.md` Step 8 and `src/research/cli.py`: an unaudited review (`CANNOT_AUDIT`, `ITEM_INCOMPLETE`, or no `OVERALL` line) never completes an item, even at the review cap. The cap's auto-pass is otherwise unchanged.
- `scripts/review_verdict.sh` and `research-review.yml`: the verdict is PASS, FAIL or UNAUDITED. An unaudited run (a skill could not be audited, the item is incomplete, no `OVERALL` line, no report, or the agent failed) is not counted toward `review_count`, so it can never reach the cap's auto-pass. Re-trigger after fixing the cause.
- `review_verdict.sh` matches positively: each of the seven checks must appear once with PASS or FAIL and there must be one OVERALL line with PASS or FAIL; anything else is UNAUDITED. Step 8 and `cli.py` now read the workflow's per-item verdict line (`PASSED`, `FAILED`, `UNAUDITED`) from the run triggered in Step 7, so an unaudited run is visible to the agent. Step 8 reads the verdict at every count and applies ordered rules; an unaudited run blocks completion first, and a second unaudited run (or any cause outside the item) stops with an issue instead of looping. Step 8 finds the newest run that printed a verdict for this item (not just the latest run), and FAILED with a count of 0 (the workflow's push failed) stops with an issue.
- `research-prompt.md`: Step 4 names the three pre-output checks the research skill lists and leaves `peer-reviewer` to the review gate; Step 2 records the skill's per-question prediction as a fenced metadata block, which the review prompt exempts like `Access note:` bullets; writers use `Opinion:` and `Speculation:` only when the question invites them; source display names follow the one, two and three-plus author rules.
- `Research/_template.md`, `.github/copilot-instructions.md`: no longer promote "What is the best X"; the Skills repository's own agent files do not apply here; process-not-source wording.
- `scripts/build_site.py`: two-author sources rendered as the second author ("Smith and Jones (2021)" became "Jones (2021)"); three listed authors rendered as the last. Fixed, with tests; "&" is kept as written so organisation names such as "Bain & Company" are not rewritten. Counted over the `## Sources` section of 477 completed items: 267 of 7,735 source labels change, each to the correct first author, or both authors for two.

## Mini-Retro

1. **Did the process work?** Yes; two independent agents mapped the impact from different framings and agreed on the main contradictions.
2. **What slowed down or went wrong?** The review prompt restated skill rules inline, so every skill change silently diverged from it.
3. **What single change would prevent this next time?** Keep repository conventions in the prompt and defer method to the skills, as now stated at the top of the review prompt.
4. **Is this a pattern?** Yes: create-skills-pr.yml also patches a skill section that no longer exists; left for the owner to decide.
5. **Does any documentation need updating?** Done in this change.
6. **Do the default instructions need updating?** Done in this change.
