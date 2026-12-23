# 2026-12-23 -- Fix card titles missing on all-items page

**Completed:**
- `scripts/build_site.py` — `render_card` theme badges are `<span class="tag">` again. Commit `14a485ae` (W-0079) made them `<a>` inside the card's own `<a>`; nested anchors are invalid HTML, so browsers split the card and the title/date disappeared on every page using `render_card` (all-items, browse, knowledge, tag, theme, thread pages).
- `tests/test_build_site.py` — nested-anchor regression tests for `render_card` and `build_all_items_page` (failed before the fix).

## Mini-Retro

1. **Did the process work?** Yes. The raw HTML contained the titles, so a screenshot of the live page was what exposed the broken DOM.
2. **What slowed down or went wrong?** The local clone was shallow, and pip ran out of disk in the shared environment. `build_site.py` also needs prebuilt search assets, so a full local build failed.
3. **What single change would prevent this next time?** Keep the nested-anchor check for rendered pages in the test suite (added for cards).
4. **Is this a pattern?** Not yet; HTML validity was never tested before.
5. **Does any documentation need updating?** No.
6. **Do the default instructions need updating?** No.
