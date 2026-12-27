# 2026-12-27 -- Readable graph names, honest filter buttons, complete agent setup (W-0098 to W-0100)

**Completed:**
- W-0098: names on both graphs are placed so that none covers another, each on its own patch of background. The item-page graph shows cited and related items, or the closest by theme when there are none, up to what fits. Measured in Chromium on 18 item pages and the graph page, at 390 and 1280 pixels wide: no name below 7.4 to 1.
- W-0099: each filter button carries its own state, and the script reads it from there, so the two cannot disagree at the start.
- W-0100: `make dev-install` runs `npm ci`. The Copilot setup and the dev container provide Node and Java. The setup workflow runs the checker's tests.
- The independent review found the code sound, one description of the item-page graph wrong, and tests missing. Corrected. Writing the browser test showed that the older "graph stays visible" test counted empty pixels, so it could never fail. That is fixed too.
- W-0097 corrected: it had claimed all grey text passed.

## Mini-Retro

1. **Did the process work?** Yes; a review of the finished PR found what the item's own check had missed.
2. **What slowed down or went wrong?** W-0097 compared the text colour with the plain background and not with what is drawn behind the text.
3. **What single change would prevent this next time?** Measure text drawn on a canvas from the pixels behind it.
4. **Is this a pattern?** Not known from this session.
5. **Does any documentation need updating?** Done: the setup line in the instructions.
6. **Do the default instructions need updating?** No.
