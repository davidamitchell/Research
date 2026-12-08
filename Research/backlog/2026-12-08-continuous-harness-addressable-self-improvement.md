---
title: "Continuous self-improvement of agent harnesses and addressable content"
added: 2026-12-08T19:02:29+00:00
status: backlog
priority: medium
blocks: []
themes: [agentic-ai, memory-context, benchmarks-eval, tools-infrastructure, knowledge-management]
started: ~
completed: ~
output: []
cites: []
related:
  - 2026-08-20-execution-harness-closed-loop-performance
  - 2026-09-14-higher-order-agentic-ai-platform-patterns
  - 2026-07-20-privacy-preserving-agent-long-term-memory
  - 2026-07-20-episodic-semantic-consolidation-agents
  - 2026-10-17-optionality-control-model-stages
  - 2026-10-17-agent-runtime-placement-criteria
superseded_by: ~
supersedes: ~
item_type: primary
confidence: medium
versions: []
---

# Continuous self-improvement of agent harnesses and addressable content

## Research Question

Which continuous improvement techniques for agent harnesses and addressable content most effectively and practically improve interaction quality and reliability for a practitioner who cannot change model weights and works mainly through chat, GitHub, and declarative files?

## Scope

**In scope:**
- Improvement loops for instructions, system and default prompts, declarative skills, harness and agent memory, user-profile defaults, and other procedural controls.
- Addressable-content rules, including source filters, quality thresholds, and author or site exclusions.
- Measured improvement over time versus noise accumulation, including held-out evaluation and evidence from recent self-improving harness work.
- Human-operable workflows using chat interfaces, GitHub issues and pull requests, and declarative files; declarative agent files are a secondary option.

**Out of scope:**
- Model-weight recursive self-improvement, training, and fine-tuning.
- Primary emphasis on authoring or maintaining custom agent codebases.
- Techniques requiring privileged runtime access, custom sandboxes, or continuous local execution.
- Isolated prompt-engineering tricks without a continuous improvement loop.

**Constraints:** The approach must be usable from mobile or web interfaces and GitHub, without a local development machine or full custom agent runtime. Prefer inspectable, versionable, reversible mechanisms and evidence from 2025–2026 literature and working systems. Do not assume that a particular service, credential, or runtime capability is available.

## Context

The owner needs an operating approach for deciding what to place in, evaluate, and evolve across the instruction, skill, memory, profile, and content-quality layers they can control.

## Approach

Review the supplied research and identify relevant 2025–2026 primary studies, working-system documentation, and independent evaluations. Distinguish direct measurements from claims, demonstrations, and untested proposals.

1. What feedback, update, and verification loop is proposed for each of instructions and prompts, skills, harness memory, agent memory, and profile defaults?
2. What improvement loops apply to addressable-content rules, including source filters, quality thresholds, and author or site exclusions?
3. Which techniques have measured improvements on held-out tasks, and what baselines, metrics, and evaluation limitations support those results?
4. Which observed failure modes include prompt bloat, forgetting, conflicting rules, and unvalidated updates, and what evidence supports each mitigation?
5. How do review gates, versioning, rollback, pruning, and memory consolidation affect improvement and accumulation of noise?
6. Which patterns can a human operate through chat and GitHub on mobile or web, and what access, effort, and trade-offs does each require?
7. What practical operating cadence and decision criteria follow from the evidence, and where is evidence insufficient for a recommendation?

Investigate the issue's additional leads: AlphaSignal's "10 Layers of Self-Improving Harness Stack", LangChain and Deep Agents harness engineering write-ups, the leezythu Awesome-Harness-Self-Improvement list, and progressive-disclosure skills and external-state patterns. Locate and verify their specific URLs and claims during research.

Readiness: **READY** — the question is specific, answerable in principle, scoped, motivated, and decomposed.

## Related

- [Closed-loop performance techniques for mediated execution harnesses](../completed/2026-08-20-execution-harness-closed-loop-performance.md)
- [Higher-order operational patterns in production agentic Artificial Intelligence](../completed/2026-09-14-higher-order-agentic-ai-platform-patterns.md)
- [Privacy-preserving long-term memory for Artificial Intelligence agents](../completed/2026-07-20-privacy-preserving-agent-long-term-memory.md)
- [Episodic-to-semantic memory consolidation in Artificial Intelligence agents](../completed/2026-07-20-episodic-semantic-consolidation-agents.md)
- [Optionality and control across Artificial Intelligence model consumption stages](../completed/2026-10-17-optionality-control-model-stages.md)
- [Runtime placement criteria for software-engineering agents in regulated organisations](../completed/2026-10-17-agent-runtime-placement-criteria.md)

## Sources

- [ ] [Issue #700: research request](https://github.com/davidamitchell/Research/issues/700) — original scope and starting points.
- [ ] [Self-Harness: Harnesses That Improve Themselves](https://arxiv.org/abs/2606.09498) — issue-supplied starting point; verify its contents and any follow-ons.
- [ ] [Harnesses That Improve Themselves: A Unifying Framework for Self-Improving Agent Harnesses](https://arxiv.org/abs/2611.22299) — issue-supplied starting point; verify its contents.
- [ ] [Closed-loop performance techniques for mediated execution harnesses](https://github.com/davidamitchell/Research/blob/main/Research/completed/2026-08-20-execution-harness-closed-loop-performance.md)
- [ ] [Higher-order operational patterns in production agentic Artificial Intelligence](https://github.com/davidamitchell/Research/blob/main/Research/completed/2026-09-14-higher-order-agentic-ai-platform-patterns.md)
- [ ] [Privacy-preserving long-term memory for Artificial Intelligence agents](https://github.com/davidamitchell/Research/blob/main/Research/completed/2026-07-20-privacy-preserving-agent-long-term-memory.md)
- [ ] [Episodic-to-semantic memory consolidation in Artificial Intelligence agents](https://github.com/davidamitchell/Research/blob/main/Research/completed/2026-07-20-episodic-semantic-consolidation-agents.md)
- [ ] [Optionality and control across Artificial Intelligence model consumption stages](https://github.com/davidamitchell/Research/blob/main/Research/completed/2026-10-17-optionality-control-model-stages.md)
- [ ] [Runtime placement criteria for software-engineering agents in regulated organisations](https://github.com/davidamitchell/Research/blob/main/Research/completed/2026-10-17-agent-runtime-placement-criteria.md)

---

## Research Skill Output

*(Full output from running the research skill — retained verbatim in the completed item. §§0–5 are the investigation; §6 seeds the Findings section below.)*

### §0 Initialise

Restate the research question. Confirm scope, constraints, and output format.

-

### §1 Question Decomposition

Approach sub-questions broken into atomic questions — each answerable with a single evidence-based claim.

-

### §2 Investigation

Evidence gathered per atomic question. Label each claim: **[fact]**, **[inference]**, or **[assumption]** with source.

-

### §3 Reasoning

Facts, inferences, and assumptions explicitly separated. No unsupported generalisations or narrative leaps.

-

### §4 Consistency Check

Internal contradictions identified and resolved (or explicitly flagged where unresolvable).

-

### §5 Depth and Breadth Expansion

Findings re-examined through relevant lenses (technical, regulatory, economic, historical, behavioural).

-

### §6 Synthesis

*(This section seeds the Findings below.)*

**Executive summary:**

**Key findings:**

**Evidence map:**

**Assumptions:**

**Analysis:**

**Risks, gaps, uncertainties:**

**Open questions:**

### §7 Recursive Review

Final pass: every section justified, all threads synthesised, every claim sourced or labelled, all uncertainties explicit.

-

---

## Findings

*(Populated from §6 Synthesis above.)*

### Executive Summary

3–5 sentences. What is the answer to the research question? State the key conclusion directly. Write plain prose — no prefix labels. Bind sources as trailing inline citations: `Claim text. [inference; source: https://url]`

### Key Findings

Ordered list. Each finding is a specific, evidence-backed claim with confidence and source as a trailing parenthetical. Use **suffix style** — source at the end of the claim, not at the beginning.

1. **Claim text as a complete sentence.** (high confidence; source: https://url)
2. **Claim text as a complete sentence.** (medium confidence; source: https://url1; https://url2)

Source URLs must exactly match URLs in the `## Sources` section so the generated site can render `Author (Year)` citation links. List the primary source URL(s) from `## Sources` here.

### Evidence Map

| Claim | Source | Confidence | Notes |
|---|---|---|---|
| | | high / medium / low | |

### Assumptions

Explicit assumptions made during the investigation and the justification for each.

- **Assumption:** ... **Justification:** ...

### Analysis

How the evidence was weighed, what trade-offs were identified, and how competing interpretations were resolved.

### Risks, Gaps, and Uncertainties

What is still unknown? Where does the evidence fall short? What could change the conclusion?

-

### Open Questions

Questions that surfaced during research but are out of scope for this item. Each may become a new backlog item.

-

---

## Output

*(Fill in when completing — what was produced as a result of this research?)*

- Type: # skill | tool | agent | knowledge | backlog-item
- Description:
- Links:
