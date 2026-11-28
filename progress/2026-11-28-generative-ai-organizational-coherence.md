# 2026-11-28 — Generative AI and organizational coherence questions

**Completed:**
- Scoped three research backlog items for issue #697: common ground, cognitive labor and coordination, and the gap between local output and organizational value.
- Preserved the supplied source links as research leads and requested a mechanism-based comparison of supporting and contrary evidence. The final question calls for integrating the other two findings.
- The picker uses `blocks` as a sorting tie-break, not a hard dependency gate; the final item's constraints therefore also state that the other two should be completed first.
- The research workflow tests passed (123 tests). Full pytest: 624 passed, two skipped, one failed because `TAVILY_API_KEY` was absent. `make check` passed lint but failed format checking on the same four unrelated completed items reported by the recent main-branch CI run.

## Mini-Retro

1. **Did the process work?** Yes: the research-question skill separated the issue into three answerable, bounded investigations without conducting the research.
2. **What slowed down or went wrong?** The local environment initially lacked the declared development tools and the test credential. A recent main-branch CI run also failed on formatting in unrelated completed research items.
3. **What single change would prevent this next time?** Provision the project's development dependencies before running checks.
4. **Is this a pattern?** The main-branch formatting failure matches the documented full-repository lint-scope pattern; no unrelated historical items were edited.
5. **Does any documentation need updating?** No; the questions and source leads are recorded in the backlog items.
6. **Do the default instructions need updating?** No new convention was established.

## Related

- [Common ground in organizations](../Research/backlog/2026-11-28-generative-ai-common-ground.md)
- [Cognitive labor and coordination](../Research/backlog/2026-11-28-generative-ai-cognitive-labor-coordination.md)
- [Output and organizational value](../Research/backlog/2026-11-28-generative-ai-output-organizational-value.md)
