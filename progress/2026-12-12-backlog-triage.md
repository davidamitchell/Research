# 2026-12-12: BACKLOG.md triage and W-0036 setup

## What was done
- Checked every open and ready item in `BACKLOG.md` against `main`.
- Already satisfied, now marked done with evidence: W-0069 (themes on all 480 completed items; field renamed from `ai_themes`), W-0035 and W-0037 (findings exist under different filenames), W-0085 (Belief-R venue already corrected).
- W-0036 (and W-0004 with it): the dev container, `copilot-setup-steps.yml` and `research-loop.yml` all install with `make dev-install`; the dev container also initialises `.github/skills`; `copilot-instructions.md` opens with the setup commands.

## Mini-Retro
- What went well: a triage pass first found five items already done, which a straight top-to-bottom pass would have spent effort re-doing.
- What to change: Outcomes that name an exact output filename went stale when the research item was saved under another name; name the question, not the filename.
- Not verified: the dev container was not built in a Codespace.
