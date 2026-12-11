# 2026-12-12 -- Align Research with the Skills PR #43 changes

**Completed:**
- Mapped every place Research reads a skill. Nothing parses skill text; skills reach Research only as agent instructions, through the weekly submodule sync (Monday 06:00 UTC, `[skip ci]`). Completed items are never re-reviewed automatically.
- `research-review-prompt.md`: a missing skill now gives `CANNOT_AUDIT` and `OVERALL: FAIL` instead of a pass; an incomplete item gives `ITEM_INCOMPLETE` with an `OVERALL` line; labels follow speculation-control's table, with `Speculation:` and `Opinion:` only where the question invites them; every claim still carries a label (this repo's convention, so the skill's common-knowledge exemption does not apply); only `SKILL.md` files under `.github/skills/` apply.
- `research-review.yml`: passes an item only on an explicit `OVERALL: PASS` line (fail closed).
- `research-prompt.md`: Step 4 names the three pre-output checks the research skill lists and leaves `peer-reviewer` to the review gate; Step 2 records the skill's per-question prediction as a fenced metadata block; Step 8 states that the review cap governs completion.
- `Research/_template.md`, `.github/copilot-instructions.md`: no longer promote "What is the best X"; the Skills repository's own agent files do not apply here; process-not-source wording.
- `scripts/build_site.py`: two-author sources rendered as the second author ("Smith and Jones (2021)" became "Jones (2021)"); three listed authors rendered as the last. Fixed, with tests: 313 of 12,198 source labels across completed items change, all to the correct authors.

## Mini-Retro

1. **Did the process work?** Yes; two independent agents mapped the impact from different framings and agreed on the main contradictions.
2. **What slowed down or went wrong?** The review prompt restated skill rules inline, so every skill change silently diverged from it.
3. **What single change would prevent this next time?** Keep repository conventions in the prompt and defer method to the skills, as now stated at the top of the review prompt.
4. **Is this a pattern?** Yes: create-skills-pr.yml also patches a skill section that no longer exists; left for the owner to decide.
5. **Does any documentation need updating?** Done in this change.
6. **Do the default instructions need updating?** Done in this change.
