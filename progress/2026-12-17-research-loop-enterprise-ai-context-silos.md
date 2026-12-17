# 2026-12-17 -- Research Loop (enterprise-ai-context-silos)

**Completed:**

Research item:
- `Research/completed/2026-12-17-enterprise-ai-context-silos.md` -- completed; specialised AI assistants fragment context along product and vendor boundaries (mechanism well supported, effect size unmeasured). Open protocols such as MCP restore access but not shared meaning; a thin shared layer (inventory, query-time federation, small governed vocabulary, provenance, owner) is the supportable minimum.

Sources consulted:
- https://www.salesforce.com/news/stories/connectivity-report-announcement-2026/ (vendor survey: 50% of agents in silos)
- https://learn.microsoft.com/en-us/plugins/overview-copilot-connector (synced vs federated connectors)
- https://arxiv.org/abs/2503.13657 (multi-agent failure taxonomy)
- https://modelcontextprotocol.io/specification/2025-06-18 (MCP specification)
- https://cognition.com/blog/dont-build-multi-agents and https://www.anthropic.com/research/multi-agent-research-system (orchestration trade-offs)

Review: two audited passes. Pass 1 flagged an unsupported "rising count" claim and an overstated Executive Summary (both fixed). Pass 2 flagged [fact] labels on Key Findings 1 and 8 that end in interpretive clauses and a Conway's-law [fact] resting on Fowler only; the cap auto-passed the item. Learnings thread 16 updated.

## Mini-Retro

1. **Did the process work?** Yes; the draft passed the pre-review self-checks and the first review failed on two violations only.
2. **What slowed down or went wrong?** Two Key Findings collapsed a factual clause and an interpretive clause under one [fact] label, and the Conway primary source was unreachable.
3. **What single change would prevent this next time?** Before draft, grep every Key Finding labelled [fact] for trailing "which"/"so"/"implies" clauses and split or relabel them.
4. **Is this a pattern?** Yes, it matches the known pattern of Key Findings collapsing fact and inference under one label; no new table entry needed.
