# 2026-12-26 -- Full titles and readable grey text (W-0096, W-0097)

**Completed:**
- W-0096: every page and the search results show the whole title. `make_display_title` and the separate `full_title` search field are gone. Item pages show the title once, in the heading. On phones the heading is smaller, because the longest title has 366 characters.
- W-0097: the shared grey is `#8c8c8c`, at least 5.1 to 1 on all three backgrounds. On the graph page, node names and the tag-overlap label are lighter, and filters that are switched off are grey instead of faded.
- Checked in Chromium on 14 built pages at 390 and 1280 pixels wide: no page text below 4.5 to 1, and no title ending in "…". That check cannot see text drawn on the graph canvas. The independent review found the node names there at 4.0 to 1; their new grey is 7.5 to 1, worked out from the colours.

## Mini-Retro

1. **Did the process work?** Yes; both items went on the backlog before the change.
2. **What slowed down or went wrong?** The request named titles ending in "…". As many again were cut at the colon with no sign of it.
3. **What single change would prevent this next time?** Measure contrast and cut text on the built pages, not by eye.
4. **Is this a pattern?** Not known from this session.
5. **Does any documentation need updating?** No.
6. **Do the default instructions need updating?** No.
