# 2026-12-26 -- The site builder checks its own output (W-0087 to W-0091)

**Completed:**
- W-0087: links made from web addresses are valid. Addresses that are not valid stay as text.
- W-0088: `scripts/validate_output.py`, ADR-0020. The builder publishes nothing when any file is invalid.
- W-0089: a test that every card holds its own title.
- W-0090: CI builds and checks the whole site.
- W-0091: post-mortem corrected.
- Two independent reviews. The code review passed it and found that ordinary item text, such as a placeholder address or `List<string>`, could stop the whole site. Fixed, with tests, along with its smaller findings. The document review found wrong statements in the post-mortem, the ADR and the Skills bump notes. Corrected.
- A third independent review checked those fixes and failed them: the same text still stopped the site through `research-master.html`, which copies item text and used its own renderer. Both now share one renderer. It also found that a web address with an apostrophe lost its link, and a tag containing a space made an invalid link. Fixed, with tests.
- A fourth review of those fixes failed them on rarer input: the same anchor tag in two items, or a tag containing a slash (`ci/cd`), still stopped the build, and hiding long comments could hide real text. Fixed, with tests. Comments across several paragraphs are now shown.
- W-0092 to W-0095: added to the backlog, not started.

## Mini-Retro

1. **Did the process work?** Yes. Running the strict validator on the whole site found 45 invalid pages that the first fix and its tests had passed. The third review found what the second round of tests missed.
2. **What slowed down or went wrong?** W-0087 first blamed one function for all 45 pages; the validator showed a second source in the metadata extractor. For W-0088 the code was written before its tests, against the `tdd` skill, so the tests were proved afterwards by breaking the output. The review fixes were written test first.
3. **What single change would prevent this next time?** Run the validator before naming the cause, not after.
4. **Is this a pattern?** Yes: checks that look for text and not for valid output. Now in the patterns table.
5. **Does any documentation need updating?** Done: ADR-0020, the changelog and the repository layout.
6. **Do the default instructions need updating?** Done: one row in the patterns table.
