# 2026-12-23 -- Fix card titles missing on the All Items and Browse pages

**Completed:**
- `scripts/build_site.py`: `render_card` theme badges are `<span class="tag">` again. Commit `14a485ae` (W-0079) had made them links inside the card's own link, which HTML forbids, so browsers split each card. Commit `88efc024` (W-0084) then moved the split-off titles to the bottom of All Items and Browse.
- `tests/test_build_site.py`: regression tests for the card pages (failed before the fix). W-0088 and W-0089 later replaced them with a strict validator and a card title test.

Corrected 2026-12-26 (W-0091): the first version named only the May commit, and said titles disappeared on every page with cards. The full account is in `2026-12-23-postmortem-card-nested-anchor.md`.

## Mini-Retro

1. **Did the process work?** Partly. A screenshot of the live page exposed the broken page that the HTML source hid, but the log named half the cause.
2. **What slowed down or went wrong?** The local clone was shallow, and pip ran out of disk in the shared environment. `build_site.py` also needs prebuilt search assets, so a full local build failed.
3. **What single change would prevent this next time?** Have the builder check its own output (W-0088).
4. **Is this a pattern?** Yes; see the post-mortem.
5. **Does any documentation need updating?** Yes; done under W-0088 and W-0091.
6. **Do the default instructions need updating?** Yes; done under W-0091.
