# 2026-12-17 -- Stop research-request agents asking for confirmation

**Completed:**
- `.github/copilot-instructions.md` — research-request section now forbids asking for confirmation, and lists `themes` alongside `tags`. Root cause of the empty PR #708 (issue #707): the agent asked permission to create files and the session ended.

## Mini-Retro

1. **Did the process work?** Yes; the session log showed the exact stalling message.
2. **What slowed down or went wrong?** General "STOP and ask" rules were applied to ordinary deliverables.
3. **What single change would prevent this next time?** The explicit no-confirmation rule added here.
4. **Is this a pattern?** One occurrence so far.
5. **Does any documentation need updating?** Done in this change.
6. **Do the default instructions need updating?** Done in this change.
