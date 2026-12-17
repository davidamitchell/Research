---
review_count: 2
title: "Do specialised AI assistants create smaller organisational context silos, and what counteracts it?"
added: 2026-12-17T00:00:00+00:00
status: completed
priority: medium
blocks: []
depends_on: []
themes: [memory-context, knowledge-management, enterprise-adoption, ai-architecture, multi-agent]
tags: [ai-context-silos, knowledge-fragmentation, shared-context-layer, enterprise-ai]
started: 2026-12-17T07:05:23+00:00
completed: 2026-12-17T07:11:18+00:00
output: [knowledge]
cites: [2026-03-03-knowledge-linking-connected-corpus, 2026-03-03-knowledge-representation-agent-context, 2026-03-02-agent-memory-management-context-injection, 2026-03-15-context-compression-rag-enterprise-knowledge, 2026-03-08-servicenow-ai-knowledge-rag-agents, 2026-10-01-thinnest-viable-internal-platform-standard]
related: [2026-03-08-context-engineering-first-principles, 2026-03-08-servicenow-platform-strategy, 2026-03-08-servicenow-csdm-data-modelling, 2026-04-30-claude-vs-m365-copilot-cowork-comparison, 2026-03-08-ai-coding-harnesses-agent-philosophy]
superseded_by: ~
supersedes: ~
item_type: primary
confidence: medium
gaps:
  - "What is the measured cost, in inconsistent answers and duplicated work, of separate team-owned AI assistant contexts compared with a shared context layer?"
  - "Do Model Context Protocol federation and semantic-layer standards such as Open Semantic Interchange produce consistent answers across assistants in production, and under what governance conditions do they fail?"
  - "Which context should stay local to an AI assistant by design, and which must be shared across teams?"
versions: []
---

# Do specialised AI assistants create smaller organisational context silos, and what counteracts it?

## Research Question

How and to what extent does the proliferation of specialised Artificial Intelligence (AI) assistants and agents, each grounded primarily in its own application, data domain, or team workflow, increase the fragmentation of organisational knowledge and context (creating smaller, less permeable "AI/context silos"), and under what conditions do shared context layers, orchestration mechanisms, or platform standards successfully counteract that fragmentation?

## Scope

**In scope:**
- Observable patterns of knowledge and context fragmentation when teams adopt domain- or tool-specific AI surfaces (for example Microsoft 365 Copilot, ServiceNow Now Assist, Atlassian Rovo, data-platform copilots, coding agents, standalone enterprise LLM workspaces).
- Mechanisms that reduce permeability: separate embeddings and indexes, private semantic models, permission boundaries, divergent ontologies, local knowledge bases, team-level process capture.
- Counter-mechanisms: federation and connectors, shared context or knowledge spines, multi-agent orchestration, enterprise semantic layers, Model Context Protocol (MCP)-style standards, and thinnest-viable internal platforms.
- Evidence of effects on decision consistency, duplicated work, agent reliability, and cross-team coordination (2024–2026 sources preferred).

**Out of scope:**
- Model-capability comparisons or benchmarks of individual Large Language Models (LLMs).
- Vendor product roadmaps or pricing.
- Consumer or non-enterprise AI use.
- Organisational-change or culture programmes unrelated to knowledge and context architecture.

**Constraints:** Prefer primary or high-quality secondary sources (surveys, architecture analyses, case evidence) over opinion. Treat named platforms as instances of the general pattern, not the object of study. State confidence levels and gaps where evidence is thin.

## Context

Enterprises already had information silos. Embedding AI assistants into every system of record and work produces second-order fragmentation: each assistant keeps its own context store, retrieval index, and local understanding, and teams capture processes and knowledge in whichever surface is convenient. The answer informs whether specialised AI surfaces should be treated as inevitable local optimisations that need an explicit shared-context overlay, and what minimum federation or platform practices keep organisational knowledge permeable.

## Approach

1. What evidence exists that domain-specific AI assistants fragment context and knowledge (separate indexes, ontologies, permission boundaries, process capture)?
2. What measurable effects does this have on decision consistency, duplicated work, agent reliability, and cross-team coordination?
3. Which counter-mechanisms (federation/connectors, shared context layers, enterprise semantic layers, MCP-style standards, multi-agent orchestration, thinnest-viable platforms) have evidence of restoring permeability, and under what conditions do they fail?
4. What minimum viable shared-context practices follow for internal AI/knowledge platform standards?

## Sources

- [x] Prior local research (seeds), cited as: [Knowledge linking connected corpus](https://davidamitchell.github.io/Research/research/2026-03-03-knowledge-linking-connected-corpus.html); [Knowledge representation for agent context](https://davidamitchell.github.io/Research/research/2026-03-03-knowledge-representation-agent-context.html); [Context engineering first principles](https://davidamitchell.github.io/Research/research/2026-03-08-context-engineering-first-principles.html); [Agent memory management and context injection](https://davidamitchell.github.io/Research/research/2026-03-02-agent-memory-management-context-injection.html); [Context compression and retrieval-augmented generation for enterprise knowledge](https://davidamitchell.github.io/Research/research/2026-03-15-context-compression-rag-enterprise-knowledge.html); [ServiceNow artificial intelligence, knowledge, retrieval, and agents](https://davidamitchell.github.io/Research/research/2026-03-08-servicenow-ai-knowledge-rag-agents.html); [ServiceNow platform strategy](https://davidamitchell.github.io/Research/research/2026-03-08-servicenow-platform-strategy.html); [ServiceNow common service data model](https://davidamitchell.github.io/Research/research/2026-03-08-servicenow-csdm-data-modelling.html); [Thinnest viable internal platform standard](https://davidamitchell.github.io/Research/research/2026-10-01-thinnest-viable-internal-platform-standard.html); [Claude vs Microsoft 365 Copilot Cowork comparison](https://davidamitchell.github.io/Research/research/2026-04-30-claude-vs-m365-copilot-cowork-comparison.html); [Coding harnesses and agent philosophy](https://davidamitchell.github.io/Research/research/2026-03-08-ai-coding-harnesses-agent-philosophy.html)
- [x] [Model Context Protocol (2025) Specification, version 2025-06-18](https://modelcontextprotocol.io/specification/2025-06-18)
- [x] [Salesforce (2026) Multi-Agent Adoption to Surge 67% by 2027, 11th Annual Connectivity Benchmark Report announcement](https://www.salesforce.com/news/stories/connectivity-report-announcement-2026/)
- [x] [Microsoft (2026) Microsoft 365 Copilot connectors overview](https://learn.microsoft.com/en-us/plugins/overview-copilot-connector)
- [x] [Microsoft (2026) Data, Privacy, and Security for Microsoft Copilot](https://learn.microsoft.com/en-us/copilot/plan/microsoft-365-copilot-privacy)
- [x] [Cemri et al. (2025) Why Do Multi-Agent LLM Systems Fail?](https://arxiv.org/abs/2503.13657)
- [x] [Xu et al. (2024) Knowledge Conflicts for LLMs: A Survey](https://arxiv.org/abs/2403.08319)
- [x] [Yan (2025) Don't Build Multi-Agents](https://cognition.com/blog/dont-build-multi-agents)
- [x] [Anthropic (2025) How we built our multi-agent research system](https://www.anthropic.com/research/multi-agent-research-system)
- [x] [Fowler (2022) Conway's Law](https://martinfowler.com/bliki/ConwaysLaw.html)
- [x] [Snowflake (2026) Open Semantic Interchange specification finalized](https://www.snowflake.com/en/blog/open-semantic-interchanges-specs-finalized/)
- [x] [Snowflake (2025) Snowflake, Salesforce, dbt Labs, and More Launch the Open Semantic Interchange Initiative](https://www.snowflake.com/en/news/press-releases/snowflake-salesforce-dbt-labs-and-more-revolutionize-data-readiness-for-ai-with-open-semantic-interchange-initiative/)

---

## Research Skill Output

### §0 Initialise

```text
Question: How far do specialised AI assistants fragment organisational context, and when do shared context layers, orchestration, or standards counteract it?
Scope: enterprise assistants and agents; mechanisms, measured effects, counter-mechanisms, minimum shared-context practices; 2024-2026 sources preferred
Out of scope: model benchmarks, vendor roadmaps and pricing, consumer use, culture programmes
Output: knowledge
Working definition: a context silo is a boundary (index, permission scope, vocabulary, or memory store) beyond which an assistant cannot retrieve or write context
```

Prior-work cross-reference (repository items found by searching `Research/completed/`):

- Prediction: fragmentation is real as a mechanism but under-measured as an effect. [assumption; source: https://davidamitchell.github.io/Research/research/2026-03-08-context-engineering-first-principles.html] The first-principles item frames a model's behaviour as a function of the tokens placed in its context window, which makes the set of tokens a surface can reach the natural unit of a silo. [inference; source: https://davidamitchell.github.io/Research/research/2026-03-08-context-engineering-first-principles.html]
- The agent-memory item reports that Letta and Anthropic independently reframe memory as context engineering and that larger context windows do not remove the need for curation. [fact; source: https://davidamitchell.github.io/Research/research/2026-03-02-agent-memory-management-context-injection.html]

### §1 Question Decomposition

```text
A1: What mechanisms make a domain-specific assistant's context less permeable? (Approach 1)
A2: What measured effects follow for consistency, duplication, reliability, and coordination? (Approach 2)
A3: Which counter-mechanisms restore permeability, and when do they fail? (Approach 3)
A4: What minimum shared-context practices follow? (Approach 4)
```

### §2 Investigation

#### A1: Mechanisms of reduced permeability

```text
prediction: each assistant ships with its own retrieval index, permission scope, and vocabulary, so boundaries follow the product, not the organisation
refuter: evidence that major assistants already read from one shared index and permission model
held: partly; Microsoft 365 Copilot does centralise on one index (Microsoft Graph) inside its own estate, so the silo boundary sits at the vendor or suite edge, not at each assistant
```

Microsoft Copilot grounds answers in Microsoft Graph content that the user has permission to access, so its context boundary is the Graph plus the permissions attached to it. [fact; source: https://learn.microsoft.com/en-us/copilot/plan/microsoft-365-copilot-privacy]

Content outside that boundary reaches Copilot only through connectors, which come in two models: synced connectors copy content into Microsoft Graph and index it semantically, while federated connectors fetch content at query time through the Model Context Protocol (MCP) without indexing it. [fact; source: https://learn.microsoft.com/en-us/plugins/overview-copilot-connector]

The connector design shows that a suite boundary is a real boundary that needs deliberate bridging per source, and that the bridging choice trades semantic indexing against data staying in place. [inference; source: https://learn.microsoft.com/en-us/plugins/overview-copilot-connector]

Salesforce's survey of 1,050 enterprise information technology (IT) leaders reports that existing agents were built as prebuilt Software as a Service (SaaS) agents (36%), agents embedded in enterprise platforms (34%), and custom in-house agents (30%). [fact; source: https://www.salesforce.com/news/stories/connectivity-report-announcement-2026/]

Because 70% of those agents originate inside vendor products, the context boundary of most agents is set by the vendor that embeds them rather than by the organisation's own information architecture. [inference; source: https://www.salesforce.com/news/stories/connectivity-report-announcement-2026/]

Conway's 1968 law, quoted by Martin Fowler, states that an organisation that designs a system produces a design that copies the organisation's communication structure. [fact; source: https://martinfowler.com/bliki/ConwaysLaw.html]

Applied to assistants, this predicts that team-scoped assistants will mirror team boundaries in what they index and remember; no cited source tests that prediction for AI assistants directly. [inference; source: https://martinfowler.com/bliki/ConwaysLaw.html]

Access note: Conway (1968) primary paper at melconway.com not retrievable in this session; the law is taken from Fowler's verbatim quotation.

Local coding agents show the same pattern at small scale: the repository's harness item found file-based project-context injection (AGENTS.md or CLAUDE.md style files) converging across tools. [fact; source: https://davidamitchell.github.io/Research/research/2026-03-08-ai-coding-harnesses-agent-philosophy.html]

Per-tool context files are team-local process capture, and convergence on a file convention is a low-cost way to keep that capture readable across tools. [inference; source: https://davidamitchell.github.io/Research/research/2026-03-08-ai-coding-harnesses-agent-philosophy.html]

The repository's comparison of Claude and Microsoft 365 Copilot Cowork found that each product inherits a different administrative and data boundary: Microsoft's inherits Microsoft 365 audit and policy controls, while Anthropic's offers cross-platform access under its own administration. [inference; source: https://davidamitchell.github.io/Research/research/2026-04-30-claude-vs-m365-copilot-cowork-comparison.html]

The ServiceNow items add a vocabulary-level boundary: the Common Service Data Model (CSDM) separates Business Application, Application Service, and Technical Service into distinct tables with distinct owners, and AI grounding quality depends on that model and on knowledge-base governance. [fact; source: https://davidamitchell.github.io/Research/research/2026-03-08-servicenow-csdm-data-modelling.html; https://davidamitchell.github.io/Research/research/2026-03-08-servicenow-ai-knowledge-rag-agents.html]

A platform-local ontology of this kind gives its assistant precise grounding inside the platform and a vocabulary other surfaces do not share. [inference; source: https://davidamitchell.github.io/Research/research/2026-03-08-servicenow-platform-strategy.html]

#### A2: Measured effects

```text
prediction: published measurements of decision-consistency or duplicated-work effects from AI context silos are scarce; evidence is survey-based and mechanism-level
refuter: a controlled study or audited case quantifying inconsistent answers or duplicated work caused by separate assistant contexts
held: yes; no such study found
```

The Salesforce survey reports that 50% of agents operate in isolated silos instead of as part of a multi-agent system, with respondents describing the result as disconnected workflows, redundant automations, and shadow AI (AI tools adopted outside central governance). [fact; source: https://www.salesforce.com/news/stories/connectivity-report-announcement-2026/]

The same report projects the average agent count to climb 67% within two years and gives an average of 12 agents per organisation, 957 applications of which 27% are integrated, and 86% of IT leaders concerned that agents will add more complexity than value without integration. [fact; source: https://www.salesforce.com/news/stories/connectivity-report-announcement-2026/]

The survey is run by a vendor that sells integration and agent products and reports respondent perception, so it evidences how IT leaders perceive silos and not the size of any consistency or duplication cost. [inference; source: https://www.salesforce.com/news/stories/connectivity-report-announcement-2026/]

Cemri et al. analysed more than 1,600 annotated traces across 7 multi-agent frameworks and identified 14 failure modes clustered into system design issues, inter-agent misalignment, and task verification. [fact; source: https://arxiv.org/abs/2503.13657]

That taxonomy establishes inter-agent misalignment as a documented failure category inside multi-agent systems, which is the closest measured analogue to cross-surface context mismatch; the paper studies agents cooperating on one task and not separate assistants owned by separate teams. [inference; source: https://arxiv.org/abs/2503.13657]

Yan's Cognition essay argues that subagents that do not see each other's full traces produce mutually inconsistent work, and states the principle "share context, and share full agent traces, not just individual messages". [fact; source: https://cognition.com/blog/dont-build-multi-agents]

The essay is a practitioner argument built on illustrative examples, so it supports the mechanism and does not quantify it. [inference; source: https://cognition.com/blog/dont-build-multi-agents]

Xu et al. classify knowledge conflicts for Large Language Models (LLMs) into context-memory, inter-context, and intra-memory conflict, and report that these affect trustworthiness. [fact; source: https://arxiv.org/abs/2403.08319]

When two assistants hold different versions of the same fact, a user or orchestrator that combines their outputs faces the inter-context conflict category, although the survey does not study enterprise silos. [inference; source: https://arxiv.org/abs/2403.08319]

The repository's Retrieval-Augmented Generation (RAG) item concludes that retrieval quality is bounded by source-document quality and that no retrieval technique compensates for outdated or contradictory organisational knowledge. [fact; source: https://davidamitchell.github.io/Research/research/2026-03-15-context-compression-rag-enterprise-knowledge.html]

Separate team-owned indexes multiply the number of corpora that must each be kept current, so the quality bound applies once per silo. [inference; source: https://davidamitchell.github.io/Research/research/2026-03-15-context-compression-rag-enterprise-knowledge.html]

Failed search: query "enterprise AI assistants context silo decision consistency measured study"; outcome: vendor surveys and commentary only, no controlled or audited measurement.

#### A3: Counter-mechanisms and failure conditions

```text
prediction: federation via open protocols restores access but not shared meaning; orchestration helps only when context is shared in full; shared layers fail without governed content
refuter: evidence that protocol-level connection alone produced consistent answers across surfaces
held: yes; no such evidence found, and the protocol specification itself scopes MCP to access and capability exchange
```

The MCP specification defines a protocol in which hosts connect to servers that expose resources (context and data), prompts, and tools over JavaScript Object Notation Remote Procedure Call (JSON-RPC) 2.0 messages. [fact; source: https://modelcontextprotocol.io/specification/2025-06-18]

The specification standardises how context is exposed and requested and does not define a shared business vocabulary or conflict-resolution rules between servers. [inference; source: https://modelcontextprotocol.io/specification/2025-06-18]

Microsoft's federated connectors use MCP so that regulated or fast-changing content stays in the source system and is fetched at query time. [fact; source: https://learn.microsoft.com/en-us/plugins/overview-copilot-connector]

This is evidence that an open protocol can lower the cost of bridging a suite boundary while keeping source permissions in place, and no cited source reports consistency outcomes from doing so. [inference; source: https://learn.microsoft.com/en-us/plugins/overview-copilot-connector]

The Open Semantic Interchange (OSI) specification, led by Snowflake with Salesforce, dbt Labs and others, defines a vendor-neutral model for semantic layer constructs such as data sets, metrics, dimensions, relationships, and contexts, so that tools and agentic applications interpret them consistently. [fact; source: https://www.snowflake.com/en/blog/open-semantic-interchanges-specs-finalized/; https://www.snowflake.com/en/news/press-releases/snowflake-salesforce-dbt-labs-and-more-revolutionize-data-readiness-for-ai-with-open-semantic-interchange-initiative/]

OSI targets shared meaning for governed data and metrics, which complements MCP's access role, but both sources are announcements by participating vendors and report no adoption or outcome data. [inference; source: https://www.snowflake.com/en/blog/open-semantic-interchanges-specs-finalized/]

Anthropic reports that a multi-agent research system with a lead agent and subagents outperformed a single agent by 90.2% on its internal research evaluation, and that token usage alone explained 80% of the variance on the BrowseComp evaluation. [fact; source: https://www.anthropic.com/research/multi-agent-research-system]

That result comes from one vendor's internal evaluation of breadth-first search tasks inside a single orchestrated system, so it supports orchestration as a way to spend more context on a task and does not show that orchestration repairs silos between independently owned assistants. [inference; source: https://www.anthropic.com/research/multi-agent-research-system]

Read together, Cognition and Anthropic describe a conditional: parallel agents help where subtasks are independent and fail where subtasks carry implicit shared decisions, and the repository's agent-memory item reaches the same use-case split. [inference; source: https://cognition.com/blog/dont-build-multi-agents; https://www.anthropic.com/research/multi-agent-research-system; https://davidamitchell.github.io/Research/research/2026-03-02-agent-memory-management-context-injection.html]

The Salesforce respondents report turning to Application Programming Interface (API) driven architectures to connect, orchestrate, and govern agents, and only 54% report a centralised governance framework for agentic capabilities. [fact; source: https://www.salesforce.com/news/stories/connectivity-report-announcement-2026/]

The repository's knowledge-representation item recommends a layered stack (raw text, extractive, abstractive, graph nodes, domain schema) with pull-based injection at the depth each agent intent needs. [fact; source: https://davidamitchell.github.io/Research/research/2026-03-03-knowledge-representation-agent-context.html]

That layering suggests a shared context layer can be thin at the upper levels (schema, identifiers, summaries) while raw content stays with its owner. [inference; source: https://davidamitchell.github.io/Research/research/2026-03-03-knowledge-representation-agent-context.html]

The repository's knowledge-linking item describes a typed-link index derived by scanning sources without writing into the referenced files, which is a working pattern for a shared layer that leaves owners in control. [fact; source: https://davidamitchell.github.io/Research/research/2026-03-03-knowledge-linking-connected-corpus.html]

The ServiceNow items add the failure condition that a shared or platform-grounded layer produces confident wrong answers when the underlying model and knowledge base are not governed. [fact; source: https://davidamitchell.github.io/Research/research/2026-03-08-servicenow-ai-knowledge-rag-agents.html]

#### A4: Minimum viable shared-context practices

```text
prediction: the minimum is an inventory, permission-preserving federation, a small shared vocabulary, and an owner; more than that fails the thinnest-viable test
refuter: evidence that a thick central context platform beats federation on adoption or outcomes
held: yes; no such evidence found
```

The repository's thinnest-viable-platform item defines a satisfiable platform as one that removes a verified, previously shared burden from consuming teams at a cost below the burden removed, with voluntary adoption as a diagnostic signal. [fact; source: https://davidamitchell.github.io/Research/research/2026-10-01-thinnest-viable-internal-platform-standard.html]

Applying that test, a shared context layer is justified only for context that several teams currently re-create or reconcile by hand, and a layer that mandates adoption without removing that burden fails the test. [inference; source: https://davidamitchell.github.io/Research/research/2026-10-01-thinnest-viable-internal-platform-standard.html]

The cited evidence together supports a short practice list, each item an inference and not a tested standard: keep an inventory of assistants and their context stores; federate at query time through an open protocol before copying data; share a small governed vocabulary for the entities and metrics that cross teams; require provenance on shared outputs; name an owner for the shared layer; and measure re-created work. [inference; source: https://modelcontextprotocol.io/specification/2025-06-18; https://www.snowflake.com/en/blog/open-semantic-interchanges-specs-finalized/; https://davidamitchell.github.io/Research/research/2026-10-01-thinnest-viable-internal-platform-standard.html]

### §3 Reasoning

1. Assistants embedded in products take their context boundary from the product's index and permissions. [inference; source: https://learn.microsoft.com/en-us/copilot/plan/microsoft-365-copilot-privacy; https://www.salesforce.com/news/stories/connectivity-report-announcement-2026/]
2. Boundaries that follow products and teams, not shared information architecture, predict context that is local and uneven in currency. [inference; source: https://martinfowler.com/bliki/ConwaysLaw.html; https://davidamitchell.github.io/Research/research/2026-03-15-context-compression-rag-enterprise-knowledge.html]
3. Perceived silo and redundancy effects are reported by surveys, and mechanism-level failures are documented in multi-agent traces, while an organisation-level cost is unmeasured. [inference; source: https://www.salesforce.com/news/stories/connectivity-report-announcement-2026/; https://arxiv.org/abs/2503.13657]
4. Federation protocols restore access, semantic standards target meaning, and governance determines whether the shared content is trustworthy. [inference; source: https://modelcontextprotocol.io/specification/2025-06-18; https://www.snowflake.com/en/blog/open-semantic-interchanges-specs-finalized/; https://davidamitchell.github.io/Research/research/2026-03-08-servicenow-ai-knowledge-rag-agents.html]
5. A thin layer that removes a demonstrated reconciliation burden is the supportable minimum. [inference; source: https://davidamitchell.github.io/Research/research/2026-10-01-thinnest-viable-internal-platform-standard.html]

### §4 Consistency Check

```text
contradiction_scan: resolved
tension_1: Microsoft centralises on one index (reduces silo inside suite) vs fragmentation claim; resolved by placing the boundary at the suite or vendor edge
tension_2: Cognition (avoid multi-agent) vs Anthropic (multi-agent wins); resolved as use-case split per the agent-memory item
confidence_adjustment: effect-size claims held at low; mechanism claims at medium
scope_guardrail: maintained; named platforms treated as instances
```

### §5 Depth and Breadth Expansion

Economic lens: a vendor that sells integration software benefits from reports that agent silos are widespread, so the 50% figure carries a sponsor-incentive risk. [inference; source: https://www.salesforce.com/news/stories/connectivity-report-announcement-2026/]

Technical lens: a synced connector gains semantic indexing at the cost of copying data, and a federated connector keeps data in place at the cost of query-time dependency on the source. [inference; source: https://learn.microsoft.com/en-us/plugins/overview-copilot-connector]

Regulatory and risk lens: permission-preserving retrieval keeps source access rules in force, which is why federation is the safer default for regulated content. [inference; source: https://learn.microsoft.com/en-us/plugins/overview-copilot-connector; https://learn.microsoft.com/en-us/copilot/plan/microsoft-365-copilot-privacy]

Counter-argument lens: some local context is a deliberate benefit, since scoping an agent's context keeps its window small and its behaviour predictable, a point the agent-memory item makes about curation. [inference; source: https://davidamitchell.github.io/Research/research/2026-03-02-agent-memory-management-context-injection.html]

Behavioural lens: teams capture process in whichever surface is convenient, and the thinnest-viable item's voluntary-adoption signal implies a shared layer must be easier than local capture to win. [inference; source: https://davidamitchell.github.io/Research/research/2026-10-01-thinnest-viable-internal-platform-standard.html]

### §6 Synthesis

#### Executive Summary

Specialised AI assistants fragment organisational context along product and vendor boundaries, while fragmentation along team boundaries is predicted by Conway's law but untested for assistants, and the size of the resulting cost in inconsistent decisions and duplicated work has not been measured in any source found, so the claim rests on mechanism evidence and vendor-run surveys. [inference; source: https://www.salesforce.com/news/stories/connectivity-report-announcement-2026/; https://learn.microsoft.com/en-us/plugins/overview-copilot-connector]

A 1,050-leader Salesforce survey reports that 50% of enterprise agents operate in isolated silos and that only 27% of applications are integrated. [fact; source: https://www.salesforce.com/news/stories/connectivity-report-announcement-2026/]

Open protocols such as the Model Context Protocol (MCP) restore access to context across surfaces, semantic standards such as the Open Semantic Interchange (OSI) target shared meaning, and neither is shown by a cited outcome study to produce consistent answers. [inference; source: https://modelcontextprotocol.io/specification/2025-06-18; https://www.snowflake.com/en/blog/open-semantic-interchanges-specs-finalized/]

The supportable minimum is a thin shared layer: an inventory of assistants and their context stores, query-time federation that preserves source permissions, a small governed vocabulary for cross-team entities, provenance on shared outputs, and a named owner. [inference; source: https://learn.microsoft.com/en-us/plugins/overview-copilot-connector; https://davidamitchell.github.io/Research/research/2026-10-01-thinnest-viable-internal-platform-standard.html]

The main uncertainty is that effect sizes and the conditions under which these counter-mechanisms succeed remain unmeasured. [inference; source: https://arxiv.org/abs/2503.13657; https://www.salesforce.com/news/stories/connectivity-report-announcement-2026/]

#### Key Findings

1. Salesforce's 2026 survey of 1,050 enterprise information technology leaders reports that 50% of agents operate in isolated silos, that organisations average 12 agents, and that only 27% of 957 applications are integrated, which documents perceived agent fragmentation from one vendor-run source. ([fact]; medium confidence; source: https://www.salesforce.com/news/stories/connectivity-report-announcement-2026/)
2. Seventy percent of agents in that survey were built as prebuilt Software as a Service agents (36%) or agents embedded in enterprise platforms (34%), which implies that vendor products, not the organisation's information architecture, set the context boundary for most agents. ([inference]; medium confidence; source: https://www.salesforce.com/news/stories/connectivity-report-announcement-2026/)
3. Microsoft Copilot grounds answers in Microsoft Graph content the user can access and reaches outside content only through synced or federated connectors, which makes the suite edge a deliberate boundary that needs bridging source by source. ([inference]; medium confidence; source: https://learn.microsoft.com/en-us/copilot/plan/microsoft-365-copilot-privacy; https://learn.microsoft.com/en-us/plugins/overview-copilot-connector)
4. Conway's law, as quoted by Fowler, predicts that team-scoped assistants will mirror team communication structure in what they index and remember, although no cited source tests this prediction for AI assistants directly. ([inference]; low confidence; source: https://martinfowler.com/bliki/ConwaysLaw.html)
5. No source found quantifies decision inconsistency or duplicated work caused by separate assistant contexts; the nearest measured evidence is the multi-agent failure taxonomy of Cemri et al., which names inter-agent misalignment as one of three failure categories across more than 1,600 traces. ([inference]; low confidence; source: https://arxiv.org/abs/2503.13657; https://www.salesforce.com/news/stories/connectivity-report-announcement-2026/)
6. Practitioner and survey literature supports the mechanism by which unshared context yields inconsistent output: Cognition argues that agents without each other's full traces produce conflicting work, and Xu et al. classify inter-context conflict as a distinct knowledge-conflict category. ([inference]; medium confidence; source: https://cognition.com/blog/dont-build-multi-agents; https://arxiv.org/abs/2403.08319)
7. The MCP specification standardises how hosts request resources, prompts, and tools from servers and defines no shared business vocabulary, so protocol adoption restores access to context and does not by itself align meaning across surfaces. ([inference]; medium confidence; source: https://modelcontextprotocol.io/specification/2025-06-18)
8. Microsoft's federated connectors keep data in the source system and fetch it through MCP at query time, while synced connectors copy and semantically index it, so the choice trades permission and residency control against semantic indexing. ([fact]; medium confidence; source: https://learn.microsoft.com/en-us/plugins/overview-copilot-connector)
9. Orchestration evidence is conditional: Anthropic reports a 90.2% gain from a lead-agent and subagent design on its internal research evaluation, while Cognition reports fragility when subtasks carry implicit shared decisions, so orchestration helps where context is shared in full and does not repair separately owned silos. ([inference]; medium confidence; source: https://www.anthropic.com/research/multi-agent-research-system; https://cognition.com/blog/dont-build-multi-agents)
10. A shared layer inherits the quality of its content: the repository's retrieval and ServiceNow items conclude that retrieval and grounding quality are bounded by governed source knowledge, so a shared layer over ungoverned content spreads wrong answers instead of fixing them. ([inference]; medium confidence; source: https://davidamitchell.github.io/Research/research/2026-03-15-context-compression-rag-enterprise-knowledge.html; https://davidamitchell.github.io/Research/research/2026-03-08-servicenow-ai-knowledge-rag-agents.html)
11. The thinnest-viable-platform test supports a minimal shared-context practice set, namely an inventory, query-time federation, a small governed vocabulary, provenance, and an owner, justified only where several teams currently reconcile the same context by hand. ([inference]; medium confidence; source: https://davidamitchell.github.io/Research/research/2026-10-01-thinnest-viable-internal-platform-standard.html; https://modelcontextprotocol.io/specification/2025-06-18)

#### Evidence Map

| Claim | Source | Confidence | Notes |
|---|---|---|---|
| [fact] 50% of agents in silos; 12 agents average; 27% of 957 applications integrated | https://www.salesforce.com/news/stories/connectivity-report-announcement-2026/ | medium | vendor survey, 1,050 leaders |
| [inference] Vendor products set the context boundary for most agents | https://www.salesforce.com/news/stories/connectivity-report-announcement-2026/ | medium | 36% plus 34% share |
| [inference] Suite edge is a boundary bridged per source | https://learn.microsoft.com/en-us/copilot/plan/microsoft-365-copilot-privacy; https://learn.microsoft.com/en-us/plugins/overview-copilot-connector | medium | one vendor |
| [inference] Team-scoped assistants mirror team structure | https://martinfowler.com/bliki/ConwaysLaw.html | low | untested for AI |
| [inference] No measured effect size; nearest is failure taxonomy | https://arxiv.org/abs/2503.13657; https://www.salesforce.com/news/stories/connectivity-report-announcement-2026/ | low | gap |
| [inference] Unshared context yields inconsistent output | https://cognition.com/blog/dont-build-multi-agents; https://arxiv.org/abs/2403.08319 | medium | mechanism only |
| [inference] MCP restores access, not shared meaning | https://modelcontextprotocol.io/specification/2025-06-18 | medium | specification scope |
| [fact] Federated vs synced connector trade-off | https://learn.microsoft.com/en-us/plugins/overview-copilot-connector | medium | one vendor |
| [inference] Orchestration is conditional on full context sharing | https://www.anthropic.com/research/multi-agent-research-system; https://cognition.com/blog/dont-build-multi-agents | medium | internal evaluation |
| [inference] Shared layer inherits content quality | https://davidamitchell.github.io/Research/research/2026-03-15-context-compression-rag-enterprise-knowledge.html; https://davidamitchell.github.io/Research/research/2026-03-08-servicenow-ai-knowledge-rag-agents.html | medium | repository items |
| [inference] Minimal practice set follows thinnest-viable test | https://davidamitchell.github.io/Research/research/2026-10-01-thinnest-viable-internal-platform-standard.html; https://modelcontextprotocol.io/specification/2025-06-18 | medium | design synthesis |

#### Assumptions

The item assumes that a vendor survey's self-reported silo share reflects a real fragmentation pattern even though the sponsor sells integration products. [assumption; source: https://www.salesforce.com/news/stories/connectivity-report-announcement-2026/] The justification is that the figure is the only quantified cross-vendor estimate found and is used here only as a perception indicator. [assumption; source: https://www.salesforce.com/news/stories/connectivity-report-announcement-2026/]

Mechanisms observed in multi-agent systems on one task are taken to transfer, in weaker form, to separately owned assistants. [assumption; source: https://arxiv.org/abs/2503.13657] The justification is that both involve agents acting on context the other cannot see, though no cited study tests the transfer. [assumption; source: https://cognition.com/blog/dont-build-multi-agents]

Microsoft's connector design is treated as one instance of a general suite-boundary pattern. [assumption; source: https://learn.microsoft.com/en-us/plugins/overview-copilot-connector] The justification is that the scope asks for platforms to be treated as instances and the same two-model trade-off (copy versus fetch) applies to any retrieval layer. [assumption; source: https://learn.microsoft.com/en-us/plugins/overview-copilot-connector]

#### Analysis

The evidence separates into a well-supported mechanism and an unmeasured effect. [inference; source: https://learn.microsoft.com/en-us/plugins/overview-copilot-connector; https://www.salesforce.com/news/stories/connectivity-report-announcement-2026/] The mechanism is documented in vendor architecture pages and in the failure taxonomy of multi-agent traces, while effect sizes rest on a single vendor survey of perception. [inference; source: https://arxiv.org/abs/2503.13657; https://www.salesforce.com/news/stories/connectivity-report-announcement-2026/]

A rival explanation is that agent silos are a transitional symptom of rapid adoption and will close as suites consolidate, which would make a shared layer unnecessary. [inference; source: https://www.salesforce.com/news/stories/connectivity-report-announcement-2026/] The Salesforce data cut against full consolidation, since respondents report a mix of prebuilt, embedded, and custom agents and a projected 67% rise in the average agent count within two years, and the repository's comparison of two vendors shows that each suite has its own boundary. [inference; source: https://www.salesforce.com/news/stories/connectivity-report-announcement-2026/; https://davidamitchell.github.io/Research/research/2026-04-30-claude-vs-m365-copilot-cowork-comparison.html]

A second rival remedy is a thick central platform that copies all context into one index. [inference; source: https://learn.microsoft.com/en-us/plugins/overview-copilot-connector] Synced connectors implement that remedy for suite content and give semantic indexing, and the cost is copying data and carrying the quality bound of every source corpus, so the thin option is preferred where permissions and currency matter. [inference; source: https://learn.microsoft.com/en-us/plugins/overview-copilot-connector; https://davidamitchell.github.io/Research/research/2026-03-15-context-compression-rag-enterprise-knowledge.html]

Orchestration is a third remedy and the evidence on it is conditional, because the strongest reported gain comes from one vendor's internal evaluation inside a single system. [inference; source: https://www.anthropic.com/research/multi-agent-research-system] Competing claims from Cognition resolve as a use-case split in which shared full context is the deciding condition. [inference; source: https://cognition.com/blog/dont-build-multi-agents; https://davidamitchell.github.io/Research/research/2026-03-02-agent-memory-management-context-injection.html]

Local context is not purely a defect, since a scoped context window keeps an agent's behaviour predictable, so the target is permeability for the context that crosses teams and not removal of all local context. [inference; source: https://davidamitchell.github.io/Research/research/2026-03-08-context-engineering-first-principles.html; https://davidamitchell.github.io/Research/research/2026-03-02-agent-memory-management-context-injection.html]

The typed-link index pattern in the repository's knowledge-linking item and the layered representation in its knowledge-representation item show how a shared layer can be derived from, and leave control with, source owners. [inference; source: https://davidamitchell.github.io/Research/research/2026-03-03-knowledge-linking-connected-corpus.html; https://davidamitchell.github.io/Research/research/2026-03-03-knowledge-representation-agent-context.html]

Platform-local data models such as the ServiceNow Common Service Data Model give precise grounding inside the platform and need an explicit mapping to be read elsewhere, which is the job a shared vocabulary performs. [inference; source: https://davidamitchell.github.io/Research/research/2026-03-08-servicenow-csdm-data-modelling.html; https://davidamitchell.github.io/Research/research/2026-03-08-servicenow-platform-strategy.html]

#### Risks, Gaps, and Uncertainties

- No source found measures decision inconsistency, duplicated work, or reliability loss attributable to separate assistant contexts; the cost claim is therefore unverified. [inference; source: https://www.salesforce.com/news/stories/connectivity-report-announcement-2026/; https://arxiv.org/abs/2503.13657]
- The principal quantified source is a survey run by a vendor that sells integration products, so sponsor incentive may inflate the silo share. [inference; source: https://www.salesforce.com/news/stories/connectivity-report-announcement-2026/]
- MCP and OSI evidence is limited to a specification and vendor announcements, with no adoption or outcome data. [inference; source: https://modelcontextprotocol.io/specification/2025-06-18; https://www.snowflake.com/en/blog/open-semantic-interchanges-specs-finalized/]
- Conway's law is cited through Fowler's quotation and the 1968 primary paper was not independently opened, and the law has not been tested for AI assistants. [inference; source: https://martinfowler.com/bliki/ConwaysLaw.html]
- The Anthropic and Cognition positions come from practitioner writing and one internal evaluation, not independent replication. [inference; source: https://www.anthropic.com/research/multi-agent-research-system; https://cognition.com/blog/dont-build-multi-agents]
- Two sceptic objections remain partly unresolved: that fragmentation may fall as suites consolidate, and that a survey of IT leaders may overstate silos relative to user experience. [inference; source: https://www.salesforce.com/news/stories/connectivity-report-announcement-2026/]

#### Open Questions

- What is the measured cost, in inconsistent answers and duplicated work, of separate team-owned assistant contexts compared with a shared context layer?
- Do MCP-based federation and semantic-layer standards such as OSI produce consistent answers across assistants in production, and under what governance conditions do they fail?
- Which context should stay local to an assistant by design, and which must be shared across teams?

### §7 Recursive Review

```text
review_result: pass
acronym_audit: passed
parity_check: passed
label_audit: passed
```

## Findings

### Executive Summary

Specialised AI assistants fragment organisational context along product and vendor boundaries, while fragmentation along team boundaries is predicted by Conway's law but untested for assistants, and the size of the resulting cost in inconsistent decisions and duplicated work has not been measured in any source found, so the claim rests on mechanism evidence and vendor-run surveys. [inference; source: https://www.salesforce.com/news/stories/connectivity-report-announcement-2026/; https://learn.microsoft.com/en-us/plugins/overview-copilot-connector]

A 1,050-leader Salesforce survey reports that 50% of enterprise agents operate in isolated silos and that only 27% of applications are integrated. [fact; source: https://www.salesforce.com/news/stories/connectivity-report-announcement-2026/]

Open protocols such as the Model Context Protocol (MCP) restore access to context across surfaces, semantic standards such as the Open Semantic Interchange (OSI) target shared meaning, and neither is shown by a cited outcome study to produce consistent answers. [inference; source: https://modelcontextprotocol.io/specification/2025-06-18; https://www.snowflake.com/en/blog/open-semantic-interchanges-specs-finalized/]

The supportable minimum is a thin shared layer: an inventory of assistants and their context stores, query-time federation that preserves source permissions, a small governed vocabulary for cross-team entities, provenance on shared outputs, and a named owner. [inference; source: https://learn.microsoft.com/en-us/plugins/overview-copilot-connector; https://davidamitchell.github.io/Research/research/2026-10-01-thinnest-viable-internal-platform-standard.html]

The main uncertainty is that effect sizes and the conditions under which these counter-mechanisms succeed remain unmeasured. [inference; source: https://arxiv.org/abs/2503.13657; https://www.salesforce.com/news/stories/connectivity-report-announcement-2026/]

### Key Findings

1. Salesforce's 2026 survey of 1,050 enterprise information technology leaders reports that 50% of agents operate in isolated silos, that organisations average 12 agents, and that only 27% of 957 applications are integrated, which documents perceived agent fragmentation from one vendor-run source. ([fact]; medium confidence; source: https://www.salesforce.com/news/stories/connectivity-report-announcement-2026/)
2. Seventy percent of agents in that survey were built as prebuilt Software as a Service agents (36%) or agents embedded in enterprise platforms (34%), which implies that vendor products, not the organisation's information architecture, set the context boundary for most agents. ([inference]; medium confidence; source: https://www.salesforce.com/news/stories/connectivity-report-announcement-2026/)
3. Microsoft Copilot grounds answers in Microsoft Graph content the user can access and reaches outside content only through synced or federated connectors, which makes the suite edge a deliberate boundary that needs bridging source by source. ([inference]; medium confidence; source: https://learn.microsoft.com/en-us/copilot/plan/microsoft-365-copilot-privacy; https://learn.microsoft.com/en-us/plugins/overview-copilot-connector)
4. Conway's law, as quoted by Fowler, predicts that team-scoped assistants will mirror team communication structure in what they index and remember, although no cited source tests this prediction for AI assistants directly. ([inference]; low confidence; source: https://martinfowler.com/bliki/ConwaysLaw.html)
5. No source found quantifies decision inconsistency or duplicated work caused by separate assistant contexts; the nearest measured evidence is the multi-agent failure taxonomy of Cemri et al., which names inter-agent misalignment as one of three failure categories across more than 1,600 traces. ([inference]; low confidence; source: https://arxiv.org/abs/2503.13657; https://www.salesforce.com/news/stories/connectivity-report-announcement-2026/)
6. Practitioner and survey literature supports the mechanism by which unshared context yields inconsistent output: Cognition argues that agents without each other's full traces produce conflicting work, and Xu et al. classify inter-context conflict as a distinct knowledge-conflict category. ([inference]; medium confidence; source: https://cognition.com/blog/dont-build-multi-agents; https://arxiv.org/abs/2403.08319)
7. The MCP specification standardises how hosts request resources, prompts, and tools from servers and defines no shared business vocabulary, so protocol adoption restores access to context and does not by itself align meaning across surfaces. ([inference]; medium confidence; source: https://modelcontextprotocol.io/specification/2025-06-18)
8. Microsoft's federated connectors keep data in the source system and fetch it through MCP at query time, while synced connectors copy and semantically index it, so the choice trades permission and residency control against semantic indexing. ([fact]; medium confidence; source: https://learn.microsoft.com/en-us/plugins/overview-copilot-connector)
9. Orchestration evidence is conditional: Anthropic reports a 90.2% gain from a lead-agent and subagent design on its internal research evaluation, while Cognition reports fragility when subtasks carry implicit shared decisions, so orchestration helps where context is shared in full and does not repair separately owned silos. ([inference]; medium confidence; source: https://www.anthropic.com/research/multi-agent-research-system; https://cognition.com/blog/dont-build-multi-agents)
10. A shared layer inherits the quality of its content: the repository's retrieval and ServiceNow items conclude that retrieval and grounding quality are bounded by governed source knowledge, so a shared layer over ungoverned content spreads wrong answers instead of fixing them. ([inference]; medium confidence; source: https://davidamitchell.github.io/Research/research/2026-03-15-context-compression-rag-enterprise-knowledge.html; https://davidamitchell.github.io/Research/research/2026-03-08-servicenow-ai-knowledge-rag-agents.html)
11. The thinnest-viable-platform test supports a minimal shared-context practice set, namely an inventory, query-time federation, a small governed vocabulary, provenance, and an owner, justified only where several teams currently reconcile the same context by hand. ([inference]; medium confidence; source: https://davidamitchell.github.io/Research/research/2026-10-01-thinnest-viable-internal-platform-standard.html; https://modelcontextprotocol.io/specification/2025-06-18)

### Evidence Map

| Claim | Source | Confidence | Notes |
|---|---|---|---|
| [fact] 50% of agents in silos; 12 agents average; 27% of 957 applications integrated | https://www.salesforce.com/news/stories/connectivity-report-announcement-2026/ | medium | vendor survey, 1,050 leaders |
| [inference] Vendor products set the context boundary for most agents | https://www.salesforce.com/news/stories/connectivity-report-announcement-2026/ | medium | 36% plus 34% share |
| [inference] Suite edge is a boundary bridged per source | https://learn.microsoft.com/en-us/copilot/plan/microsoft-365-copilot-privacy; https://learn.microsoft.com/en-us/plugins/overview-copilot-connector | medium | one vendor |
| [inference] Team-scoped assistants mirror team structure | https://martinfowler.com/bliki/ConwaysLaw.html | low | untested for AI |
| [inference] No measured effect size; nearest is failure taxonomy | https://arxiv.org/abs/2503.13657; https://www.salesforce.com/news/stories/connectivity-report-announcement-2026/ | low | gap |
| [inference] Unshared context yields inconsistent output | https://cognition.com/blog/dont-build-multi-agents; https://arxiv.org/abs/2403.08319 | medium | mechanism only |
| [inference] MCP restores access, not shared meaning | https://modelcontextprotocol.io/specification/2025-06-18 | medium | specification scope |
| [fact] Federated vs synced connector trade-off | https://learn.microsoft.com/en-us/plugins/overview-copilot-connector | medium | one vendor |
| [inference] Orchestration is conditional on full context sharing | https://www.anthropic.com/research/multi-agent-research-system; https://cognition.com/blog/dont-build-multi-agents | medium | internal evaluation |
| [inference] Shared layer inherits content quality | https://davidamitchell.github.io/Research/research/2026-03-15-context-compression-rag-enterprise-knowledge.html; https://davidamitchell.github.io/Research/research/2026-03-08-servicenow-ai-knowledge-rag-agents.html | medium | repository items |
| [inference] Minimal practice set follows thinnest-viable test | https://davidamitchell.github.io/Research/research/2026-10-01-thinnest-viable-internal-platform-standard.html; https://modelcontextprotocol.io/specification/2025-06-18 | medium | design synthesis |

### Assumptions

The item assumes that a vendor survey's self-reported silo share reflects a real fragmentation pattern even though the sponsor sells integration products. [assumption; source: https://www.salesforce.com/news/stories/connectivity-report-announcement-2026/] The justification is that the figure is the only quantified cross-vendor estimate found and is used here only as a perception indicator. [assumption; source: https://www.salesforce.com/news/stories/connectivity-report-announcement-2026/]

Mechanisms observed in multi-agent systems on one task are taken to transfer, in weaker form, to separately owned assistants. [assumption; source: https://arxiv.org/abs/2503.13657] The justification is that both involve agents acting on context the other cannot see, though no cited study tests the transfer. [assumption; source: https://cognition.com/blog/dont-build-multi-agents]

Microsoft's connector design is treated as one instance of a general suite-boundary pattern. [assumption; source: https://learn.microsoft.com/en-us/plugins/overview-copilot-connector] The justification is that the scope asks for platforms to be treated as instances and the same two-model trade-off (copy versus fetch) applies to any retrieval layer. [assumption; source: https://learn.microsoft.com/en-us/plugins/overview-copilot-connector]

### Analysis

The evidence separates into a well-supported mechanism and an unmeasured effect. [inference; source: https://learn.microsoft.com/en-us/plugins/overview-copilot-connector; https://www.salesforce.com/news/stories/connectivity-report-announcement-2026/] The mechanism is documented in vendor architecture pages and in the failure taxonomy of multi-agent traces, while effect sizes rest on a single vendor survey of perception. [inference; source: https://arxiv.org/abs/2503.13657; https://www.salesforce.com/news/stories/connectivity-report-announcement-2026/]

A rival explanation is that agent silos are a transitional symptom of rapid adoption and will close as suites consolidate, which would make a shared layer unnecessary. [inference; source: https://www.salesforce.com/news/stories/connectivity-report-announcement-2026/] The Salesforce data cut against full consolidation, since respondents report a mix of prebuilt, embedded, and custom agents and a projected 67% rise in the average agent count within two years, and the repository's comparison of two vendors shows that each suite has its own boundary. [inference; source: https://www.salesforce.com/news/stories/connectivity-report-announcement-2026/; https://davidamitchell.github.io/Research/research/2026-04-30-claude-vs-m365-copilot-cowork-comparison.html]

A second rival remedy is a thick central platform that copies all context into one index. [inference; source: https://learn.microsoft.com/en-us/plugins/overview-copilot-connector] Synced connectors implement that remedy for suite content and give semantic indexing, and the cost is copying data and carrying the quality bound of every source corpus, so the thin option is preferred where permissions and currency matter. [inference; source: https://learn.microsoft.com/en-us/plugins/overview-copilot-connector; https://davidamitchell.github.io/Research/research/2026-03-15-context-compression-rag-enterprise-knowledge.html]

Orchestration is a third remedy and the evidence on it is conditional, because the strongest reported gain comes from one vendor's internal evaluation inside a single system. [inference; source: https://www.anthropic.com/research/multi-agent-research-system] Competing claims from Cognition resolve as a use-case split in which shared full context is the deciding condition. [inference; source: https://cognition.com/blog/dont-build-multi-agents; https://davidamitchell.github.io/Research/research/2026-03-02-agent-memory-management-context-injection.html]

Local context is not purely a defect, since a scoped context window keeps an agent's behaviour predictable, so the target is permeability for the context that crosses teams and not removal of all local context. [inference; source: https://davidamitchell.github.io/Research/research/2026-03-08-context-engineering-first-principles.html; https://davidamitchell.github.io/Research/research/2026-03-02-agent-memory-management-context-injection.html]

The typed-link index pattern in the repository's knowledge-linking item and the layered representation in its knowledge-representation item show how a shared layer can be derived from, and leave control with, source owners. [inference; source: https://davidamitchell.github.io/Research/research/2026-03-03-knowledge-linking-connected-corpus.html; https://davidamitchell.github.io/Research/research/2026-03-03-knowledge-representation-agent-context.html]

Platform-local data models such as the ServiceNow Common Service Data Model give precise grounding inside the platform and need an explicit mapping to be read elsewhere, which is the job a shared vocabulary performs. [inference; source: https://davidamitchell.github.io/Research/research/2026-03-08-servicenow-csdm-data-modelling.html; https://davidamitchell.github.io/Research/research/2026-03-08-servicenow-platform-strategy.html]

### Risks, Gaps, and Uncertainties

- No source found measures decision inconsistency, duplicated work, or reliability loss attributable to separate assistant contexts; the cost claim is therefore unverified. [inference; source: https://www.salesforce.com/news/stories/connectivity-report-announcement-2026/; https://arxiv.org/abs/2503.13657]
- The principal quantified source is a survey run by a vendor that sells integration products, so sponsor incentive may inflate the silo share. [inference; source: https://www.salesforce.com/news/stories/connectivity-report-announcement-2026/]
- MCP and OSI evidence is limited to a specification and vendor announcements, with no adoption or outcome data. [inference; source: https://modelcontextprotocol.io/specification/2025-06-18; https://www.snowflake.com/en/blog/open-semantic-interchanges-specs-finalized/]
- Conway's law is cited through Fowler's quotation and the 1968 primary paper was not independently opened, and the law has not been tested for AI assistants. [inference; source: https://martinfowler.com/bliki/ConwaysLaw.html]
- The Anthropic and Cognition positions come from practitioner writing and one internal evaluation, not independent replication. [inference; source: https://www.anthropic.com/research/multi-agent-research-system; https://cognition.com/blog/dont-build-multi-agents]
- Two sceptic objections remain partly unresolved: that fragmentation may fall as suites consolidate, and that a survey of IT leaders may overstate silos relative to user experience. [inference; source: https://www.salesforce.com/news/stories/connectivity-report-announcement-2026/]

### Open Questions

- What is the measured cost, in inconsistent answers and duplicated work, of separate team-owned assistant contexts compared with a shared context layer?
- Do MCP-based federation and semantic-layer standards such as OSI produce consistent answers across assistants in production, and under what governance conditions do they fail?
- Which context should stay local to an assistant by design, and which must be shared across teams?

---

## Output

- Type: knowledge
- Description: Evidence-weighted answer on how specialised AI assistants fragment organisational context and a minimum thin shared-context practice set, with effect sizes flagged as unmeasured. [inference; source: https://www.salesforce.com/news/stories/connectivity-report-announcement-2026/; https://learn.microsoft.com/en-us/plugins/overview-copilot-connector]
- Links:
  - https://www.salesforce.com/news/stories/connectivity-report-announcement-2026/
  - https://learn.microsoft.com/en-us/plugins/overview-copilot-connector
  - https://arxiv.org/abs/2503.13657
