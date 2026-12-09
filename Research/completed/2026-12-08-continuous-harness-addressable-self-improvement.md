---
review_count: 2
title: "Continuous self-improvement of agent harnesses and addressable content"
added: 2026-12-08T19:02:29+00:00
status: completed
priority: medium
blocks: []
themes: [agentic-ai, memory-context, benchmarks-eval, tools-infrastructure, knowledge-management]
started: 2026-12-09T07:06:59+00:00
completed: 2026-12-09T07:10:56+00:00
output: []
cites:
  - 2026-08-20-execution-harness-closed-loop-performance
  - 2026-07-20-privacy-preserving-agent-long-term-memory
  - 2026-07-20-episodic-semantic-consolidation-agents
related:
  - 2026-09-14-higher-order-agentic-ai-platform-patterns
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

Readiness: **READY**: the question is specific, answerable in principle, scoped, motivated, and decomposed.

## Related

- [Closed-loop performance techniques for mediated execution harnesses](../completed/2026-08-20-execution-harness-closed-loop-performance.md)
- [Higher-order operational patterns in production agentic Artificial Intelligence](../completed/2026-09-14-higher-order-agentic-ai-platform-patterns.md)
- [Privacy-preserving long-term memory for Artificial Intelligence agents](../completed/2026-07-20-privacy-preserving-agent-long-term-memory.md)
- [Episodic-to-semantic memory consolidation in Artificial Intelligence agents](../completed/2026-07-20-episodic-semantic-consolidation-agents.md)
- [Optionality and control across Artificial Intelligence model consumption stages](../completed/2026-10-17-optionality-control-model-stages.md)
- [Runtime placement criteria for software-engineering agents in regulated organisations](../completed/2026-10-17-agent-runtime-placement-criteria.md)

## Sources

- [x] [Issue #700: research request](https://github.com/davidamitchell/Research/issues/700): original scope and starting points.
- [x] [Zhang et al. (2026) Self-Harness: Harnesses That Improve Themselves](https://arxiv.org/abs/2606.09498): issue-supplied starting point; abstract verified.
- [x] [Shah and Kathrotia (2026) Harnesses That Improve Themselves: A Unifying Framework for Self-Improving Agent Harnesses](https://arxiv.org/abs/2611.22299): issue-supplied starting point; abstract verified.
- [x] [Trivedy (2026) Improving Deep Agents with harness engineering, LangChain](https://blog.langchain.com/improving-deep-agents-with-harness-engineering/): vendor engineering write-up.
- [x] [AlphaSignal (2026) 10 Layers of Self-Improving Harness Stack](https://www.linkedin.com/pulse/10-layers-self-improving-harness-stack-alphasignal-nvzme): newsletter summary of other papers; secondary.
- [x] [leezythu Awesome-Harness-Self-Improvement](https://github.com/leezythu/Awesome-Harness-Self-Improvement): curated reading list; tertiary.
- [x] [Anthropic (2025) Equipping agents for the real world with Agent Skills](https://www.anthropic.com/research/equipping-agents-for-the-real-world-with-agent-skills): progressive disclosure design.
- [x] [Evaluating AGENTS.md: Are Repository-Level Context Files Helpful for Coding Agents? (2026)](https://arxiv.org/abs/2602.11988): independent measurement of context files.
- [x] [LLMs Blog (2026) How Agent Skills Work](https://www.llms.blog/posts/how-agent-skills-work): secondary survey of skill studies.
- [x] [Closed-loop performance techniques for mediated execution harnesses](https://github.com/davidamitchell/Research/blob/main/Research/completed/2026-08-20-execution-harness-closed-loop-performance.md)
- [x] [Higher-order operational patterns in production agentic Artificial Intelligence](https://github.com/davidamitchell/Research/blob/main/Research/completed/2026-09-14-higher-order-agentic-ai-platform-patterns.md)
- [x] [Privacy-preserving long-term memory for Artificial Intelligence agents](https://github.com/davidamitchell/Research/blob/main/Research/completed/2026-07-20-privacy-preserving-agent-long-term-memory.md)
- [x] [Episodic-to-semantic memory consolidation in Artificial Intelligence agents](https://github.com/davidamitchell/Research/blob/main/Research/completed/2026-07-20-episodic-semantic-consolidation-agents.md)
- [x] [Optionality and control across Artificial Intelligence model consumption stages](https://github.com/davidamitchell/Research/blob/main/Research/completed/2026-10-17-optionality-control-model-stages.md)
- [x] [Runtime placement criteria for software-engineering agents in regulated organisations](https://github.com/davidamitchell/Research/blob/main/Research/completed/2026-10-17-agent-runtime-placement-criteria.md)

---

## Research Skill Output

### §0 Initialise

Question: which continuous improvement techniques for agent harnesses and addressable content most effectively and practically improve interaction quality and reliability for a practitioner who cannot change model weights and works through chat, GitHub, and declarative files.

Scope: instructions, prompts, skills, memory, profile defaults, and content-quality rules; excludes weight training and custom runtimes.

Constraints: mobile or web operable; inspectable, versionable, reversible; 2025 to 2026 evidence.

In this item, a harness is the software and instruction layer around a Large Language Model (LLM) that manages prompts, tools, memory, and verification [fact; source: https://arxiv.org/abs/2611.22299]. Addressable content means material an agent can be pointed at or told to avoid, such as sources, authors, and sites; it has no standard definition in the sources reviewed, so this item treats it as a coined label [assumption; source: https://github.com/davidamitchell/Research/issues/700].

Prior work check: completed repository items on harness feedback loops, memory consolidation, privacy-scoped memory, and agent platform patterns inform §2 and §5. [assumption; source: https://github.com/davidamitchell/Research/blob/main/Research/completed/2026-08-20-execution-harness-closed-loop-performance.md]

### §1 Question Decomposition

```text
Q1 loops per layer (instructions, skills, harness memory, agent memory, profile)
  Q1a what loop do self-improving harness papers use?
  Q1b what do practitioner write-ups use?
Q2 loops for addressable-content rules
Q3 measured held-out gains and their limits
Q4 failure modes and mitigations
Q5 gates, versioning, rollback, pruning, consolidation
Q6 what is operable through chat and GitHub
Q7 cadence and decision criteria; evidence gaps
```

### §2 Investigation

#### Q1 and Q3: loops and measured results

- Self-Harness runs a three-stage loop of weakness mining from execution traces, minimal harness proposals, and proposal validation by regression testing before any edit is accepted [fact; source: https://arxiv.org/abs/2606.09498].
- Its authors report that across nine model and benchmark combinations every final harness improved both held-in and held-out pass rates, with relative gains of up to 132 percent [fact; source: https://arxiv.org/abs/2606.09498].
- The reported held-out split is hidden from the proposer and used only by the automatic promotion gate, which is the main design feature that separates it from tuning on the test set [fact; source: https://ar5iv.labs.arxiv.org/html/2606.09498].
- The study uses open-weight models and benchmark sandboxes (Terminal-Bench 2.0, Software Engineering Benchmark (SWE-bench) Verified, AppWorld), so the numbers are not a direct measurement of chat-only or file-only workflows [inference; source: https://arxiv.org/abs/2606.09498].
- Shah and Kathrotia propose a four-stage loop of diagnose, patch, validate, and deploy over four editable components: context and state, agent control, action interfaces, and verification and recovery [fact; source: https://arxiv.org/abs/2611.22299].
- They report on SWE-bench Lite that gated modular evolution outperformed prompt reflection and full-harness rewrites at a fraction of the token cost, and that full rewrites overfit or break across modules [fact; source: https://arxiv.org/abs/2611.22299].
- LangChain reports that changing only the harness of its coding agent raised Terminal Bench 2.0 from 52.8 to 66.5 with the model fixed [fact; source: https://blog.langchain.com/improving-deep-agents-with-harness-engineering/].
- That result comes from the vendor's own agent and traces, so it is a single-organisation demonstration and not an independent replication [inference; source: https://blog.langchain.com/improving-deep-agents-with-harness-engineering/].
- LangChain packaged its trace analysis as a repeatable Agent Skill and states that overfitting changes to a task cause regressions elsewhere, with a human optionally reviewing proposed changes [fact; source: https://blog.langchain.com/improving-deep-agents-with-harness-engineering/].
- The AlphaSignal summary reports that the +14.5 percent average gain of one evolved-harness method that edits harness primitives through typed processors was measured on the same task set used for evolution, which the summary itself flags as a caveat [fact; source: https://www.linkedin.com/pulse/10-layers-self-improving-harness-stack-alphasignal-nvzme].
- The newsletter is a secondary summary of other papers, so its figures are leads that need checking against each paper before use [inference; source: https://www.linkedin.com/pulse/10-layers-self-improving-harness-stack-alphasignal-nvzme].
- The Awesome-Harness-Self-Improvement list separates self-improvement from hand-built harness design and cites a July 2026 blog post by Lilian Weng as its inspiration [fact; source: https://github.com/leezythu/Awesome-Harness-Self-Improvement].

#### Q1 and Q4: instructions, skills, and failure modes

- An independent evaluation found that repository context files such as AGENTS.md do not generally improve task success and raise inference cost by over 20 percent on average [fact; source: https://arxiv.org/abs/2602.11988].
- The same study found that agents follow the instructions in context files well, that repository overviews are not helpful, and that context files are useful for specifying non-standard practices [fact; source: https://arxiv.org/abs/2602.11988].
- This supports the reading that adding instructions is a change that needs evaluation, since added text has a measured cost and no guaranteed benefit [inference; source: https://arxiv.org/abs/2602.11988].
- Anthropic describes Agent Skills as folders of instructions, scripts, and resources loaded in levels (progressive disclosure: name and description first, full instructions only when relevant) and advises starting from evaluation of observed gaps [fact; source: https://www.anthropic.com/research/equipping-agents-for-the-real-world-with-agent-skills].
- A survey summary reports that retrieval precision of skills actually used falls from 29.6 percent to 3.3 percent as the skill pool grows from 5 to 100, and that 26.1 percent of 31,132 analysed marketplace skills contained a vulnerability [fact; source: https://www.llms.blog/posts/how-agent-skills-work].
- Because these figures are relayed by a secondary blog, they support a cautious inference that skill libraries need pruning and review, not a precise rate [inference; source: https://www.llms.blog/posts/how-agent-skills-work].
- The unifying framework names prompt bloat, benchmark gaming, and evaluator tampering as recurring failure modes of self-modification and proposes validation gates as the defence [fact; source: https://arxiv.org/abs/2611.22299].

#### Q5: memory, pruning, and consolidation

- The repository's completed study of execution harnesses found that masking stale context was at least as effective as summarising it and that effective context capacity is smaller than nominal window size [inference; source: https://github.com/davidamitchell/Research/blob/main/Research/completed/2026-08-20-execution-harness-closed-loop-performance.md].
- The repository's consolidation study found that agent memory systems promote episodes to semantic rules mostly through heuristic triggers with weak validation, which means unvalidated memory promotion is an open risk [inference; source: https://github.com/davidamitchell/Research/blob/main/Research/completed/2026-07-20-episodic-semantic-consolidation-agents.md].
- The repository's privacy study found that GitHub Copilot Memory documents a per-repository scope and citation-based validation, which makes it the most inspectable reviewed memory for a GitHub-centred practitioner [inference; source: https://github.com/davidamitchell/Research/blob/main/Research/completed/2026-07-20-privacy-preserving-agent-long-term-memory.md].

#### Q2: addressable-content rules

- Access note: [assumption] no measured loop for source filters or exclusions was found among the sources reviewed; the search covered harness, skill, and memory papers only [source: https://github.com/davidamitchell/Research/issues/700].
- The nearest evidenced pattern is the gated loop applied to any declarative rule file, so an exclusion list can be treated as an editable component with a regression set [inference; source: https://arxiv.org/abs/2611.22299].

#### Q6 and Q7: operability and cadence

- The papers above automate trace analysis and regression runs in sandboxes that a chat-and-GitHub practitioner lacks, so the loop must be run by hand through issues, pull requests (PRs), and a saved set of reference tasks [assumption; source: https://github.com/davidamitchell/Research/issues/700].
- The repository's runtime placement study concludes that placement of agent execution depends on control requirements, which is consistent with keeping changes in versioned files reviewed before merge [inference; source: https://github.com/davidamitchell/Research/blob/main/Research/completed/2026-10-17-agent-runtime-placement-criteria.md].
- The optionality study reports that tuning begins on managed platforms and that stages stack, so weight-level options exist but are outside this item's constraint [inference; source: https://github.com/davidamitchell/Research/blob/main/Research/completed/2026-10-17-optionality-control-model-stages.md].
- The repository's platform-patterns study documents production agentic patterns that rely on observability and feedback, supporting a trace-first approach [inference; source: https://github.com/davidamitchell/Research/blob/main/Research/completed/2026-09-14-higher-order-agentic-ai-platform-patterns.md].

### §3 Reasoning

1. Automated loops that accept an edit only after a regression gate show held-out gains in the reviewed papers [fact; source: https://arxiv.org/abs/2606.09498].
2. Ungated or full-rewrite changes overfit or break other modules in the same framework paper [fact; source: https://arxiv.org/abs/2611.22299].
3. Added instruction text can add cost without benefit when not measured [fact; source: https://arxiv.org/abs/2602.11988].
4. Therefore the transferable core is the gate (small edit, fixed reference set, accept or revert), not the automation [inference; source: https://arxiv.org/abs/2606.09498; https://arxiv.org/abs/2602.11988].
5. A human can supply the gate by reviewing a pull request against a saved reference set, which is an untested adaptation [assumption; source: https://blog.langchain.com/improving-deep-agents-with-harness-engineering/].

### §4 Consistency Check

```text
contradiction_scan: resolved
note: LangChain advocates adding prompt guidance; AGENTS.md study finds context files often unhelpful; reconciled as "targeted, measured additions" vs "general overviews"
confidence_adjustment: vendor and secondary-source claims kept at medium or lower
scope_guardrail: maintained (no weight training, no custom runtime)
```

### §5 Depth and Breadth Expansion

- Technical lens: gains were measured on coding and tool-use benchmarks, so transfer to chat-based writing or research tasks is unmeasured [inference; source: https://arxiv.org/abs/2606.09498].
- Economic lens: each added instruction costs tokens on every run, and the AGENTS.md study measured a cost rise above 20 percent [fact; source: https://arxiv.org/abs/2602.11988].
- Security lens: skill and script additions carry supply-chain risk, with one survey reporting that skills bundling scripts were 2.12 times more likely to have a vulnerability [fact; source: https://www.llms.blog/posts/how-agent-skills-work].
- Governance lens: memory that is repository-scoped and citation-validated is easier to audit and reverse than unscoped memory [inference; source: https://github.com/davidamitchell/Research/blob/main/Research/completed/2026-07-20-privacy-preserving-agent-long-term-memory.md].
- Behavioural lens: LangChain observed that agents tend to re-read their own code and stop without testing, so a verification instruction targets a recorded failure and is not generic advice [fact; source: https://blog.langchain.com/improving-deep-agents-with-harness-engineering/].

### §6 Synthesis

**Executive summary:**

The best-supported technique is a gated edit loop: log failures, propose one small change to a versioned declarative file, test it on a fixed reference set that includes held-out cases, and keep or revert it. [inference; source: https://arxiv.org/abs/2606.09498; https://arxiv.org/abs/2611.22299] Published automated versions of this loop report held-out gains on coding benchmarks, but none was tested in a chat-and-GitHub-only setting. [inference; source: https://arxiv.org/abs/2606.09498] Adding instructions without measurement can raise cost with no benefit. [fact; source: https://arxiv.org/abs/2602.11988] Evidence for improving content-quality rules such as source filters is absent from the sources reviewed. [inference; source: https://github.com/davidamitchell/Research/issues/700]

**Key findings:**

1. Gated self-improvement loops that accept a harness edit only after regression testing reported held-out pass-rate gains in all nine tested model and benchmark combinations, with relative gains of up to 132 percent. ([fact]; medium confidence; source: https://arxiv.org/abs/2606.09498)
2. Modular, validated harness updates outperformed prompt reflection and full-harness rewrites on SWE-bench Lite at lower token cost, which supports small reversible edits over wholesale rewrites. ([fact]; medium confidence; source: https://arxiv.org/abs/2611.22299)
3. LangChain raised its coding agent from 52.8 to 66.5 on Terminal Bench 2.0 by changing only the system prompt, tools, and middleware using trace analysis, but this is a single vendor demonstration. ([fact]; medium confidence; source: https://blog.langchain.com/improving-deep-agents-with-harness-engineering/)
4. Repository context files did not generally improve task success and raised inference cost by over 20 percent on average in an independent evaluation, so instruction additions should be treated as changes that need measurement. ([fact]; medium confidence; source: https://arxiv.org/abs/2602.11988)
5. Progressive disclosure keeps skill metadata small and loads full instructions on demand, and Anthropic advises building skills only after evaluation reveals specific capability gaps. ([fact]; medium confidence; source: https://www.anthropic.com/research/equipping-agents-for-the-real-world-with-agent-skills)
6. Skill libraries degrade as they grow, with reported retrieval precision falling from 29.6 to 3.3 percent between 5 and 100 skills, so pruning is a necessary part of the loop. ([inference]; low confidence; source: https://www.llms.blog/posts/how-agent-skills-work)
7. Prompt bloat, benchmark gaming, and evaluator tampering are named recurring failure modes of self-modifying harnesses, and the proposed defence is validation gates with a held-out split the proposer cannot see. ([fact]; medium confidence; source: https://arxiv.org/abs/2611.22299; https://ar5iv.labs.arxiv.org/html/2606.09498)
8. A manual version of the loop using issues, pull requests, and a saved reference task set is a plausible adaptation for chat-and-GitHub practitioners, but no reviewed source measures it. ([inference]; low confidence; source: https://blog.langchain.com/improving-deep-agents-with-harness-engineering/; https://arxiv.org/abs/2606.09498)
9. No reviewed source measures an improvement loop for source filters, quality thresholds, or author and site exclusions, so recommendations for that layer rest on analogy to the declarative-file loop. ([inference]; low confidence; source: https://arxiv.org/abs/2611.22299)
10. Agent memory promotion is mostly heuristic and weakly validated, and repository-scoped, citation-validated memory is the most auditable reviewed option for GitHub users. ([inference]; medium confidence; source: https://github.com/davidamitchell/Research/blob/main/Research/completed/2026-07-20-episodic-semantic-consolidation-agents.md; https://github.com/davidamitchell/Research/blob/main/Research/completed/2026-07-20-privacy-preserving-agent-long-term-memory.md)

**Evidence map:** see Findings.

**Assumptions:**

The practitioner can maintain a small saved reference task set and re-run it by hand after each change. [assumption; source: https://github.com/davidamitchell/Research/issues/700] This is reasonable because the cited gated loops need only a fixed split and an accept-or-revert decision, not automation. [assumption; source: https://arxiv.org/abs/2606.09498]

Benchmark gains on coding agents give directional guidance for chat and declarative-file workflows. [assumption; source: https://arxiv.org/abs/2611.22299] The justification is that the framework treats prompts, memory, and verification as editable components alike. [assumption; source: https://arxiv.org/abs/2611.22299]

**Analysis:**

The strongest and most transferable evidence concerns the gate, not the automation. [inference; source: https://arxiv.org/abs/2606.09498; https://arxiv.org/abs/2611.22299] The AGENTS.md study is a counterweight to the optimistic harness papers, since it shows that instruction additions can cost more than they return. [inference; source: https://arxiv.org/abs/2602.11988] A rival remedy is to keep adding rules and rely on stronger models; the cost evidence argues against that default, though it was measured on coding tasks only. [inference; source: https://arxiv.org/abs/2602.11988]

**Risks, gaps, uncertainties:**

Most gains come from benchmark settings with sandboxes and open-weight models. [inference; source: https://arxiv.org/abs/2606.09498] The AlphaSignal figures are secondary and some were measured on the evolution set. [fact; source: https://www.linkedin.com/pulse/10-layers-self-improving-harness-stack-alphasignal-nvzme] The Lilian Weng post cited by the Awesome list was not reviewed directly. [assumption; source: https://github.com/leezythu/Awesome-Harness-Self-Improvement]

**Open questions:**

Does a hand-run reference-set gate reproduce automated gains? What reference-set size suffices for a single practitioner? How should content exclusion lists be validated?

### §7 Recursive Review

```text
review_result: pass
acronym_audit: passed
parity_check: passed
```

---

## Findings

### Executive Summary

The best-supported technique is a gated edit loop: log failures, propose one small change to a versioned declarative file, test it on a fixed reference set that includes held-out cases, and keep or revert it. [inference; source: https://arxiv.org/abs/2606.09498; https://arxiv.org/abs/2611.22299] Published automated versions of this loop report held-out gains on coding benchmarks, but none was tested in a chat-and-GitHub-only setting. [inference; source: https://arxiv.org/abs/2606.09498] Adding instructions without measurement can raise cost with no benefit. [fact; source: https://arxiv.org/abs/2602.11988] Evidence for improving content-quality rules such as source filters is absent from the sources reviewed. [inference; source: https://github.com/davidamitchell/Research/issues/700]

### Key Findings

1. Gated self-improvement loops that accept a harness edit only after regression testing reported held-out pass-rate gains in all nine tested model and benchmark combinations, with relative gains of up to 132 percent. ([fact]; medium confidence; source: https://arxiv.org/abs/2606.09498)
2. Modular, validated harness updates outperformed prompt reflection and full-harness rewrites on SWE-bench Lite at lower token cost, which supports small reversible edits over wholesale rewrites. ([fact]; medium confidence; source: https://arxiv.org/abs/2611.22299)
3. LangChain raised its coding agent from 52.8 to 66.5 on Terminal Bench 2.0 by changing only the system prompt, tools, and middleware using trace analysis, but this is a single vendor demonstration. ([fact]; medium confidence; source: https://blog.langchain.com/improving-deep-agents-with-harness-engineering/)
4. Repository context files did not generally improve task success and raised inference cost by over 20 percent on average in an independent evaluation, so instruction additions should be treated as changes that need measurement. ([fact]; medium confidence; source: https://arxiv.org/abs/2602.11988)
5. Progressive disclosure keeps skill metadata small and loads full instructions on demand, and Anthropic advises building skills only after evaluation reveals specific capability gaps. ([fact]; medium confidence; source: https://www.anthropic.com/research/equipping-agents-for-the-real-world-with-agent-skills)
6. Skill libraries degrade as they grow, with reported retrieval precision falling from 29.6 to 3.3 percent between 5 and 100 skills, so pruning is a necessary part of the loop. ([inference]; low confidence; source: https://www.llms.blog/posts/how-agent-skills-work)
7. Prompt bloat, benchmark gaming, and evaluator tampering are named recurring failure modes of self-modifying harnesses, and the proposed defence is validation gates with a held-out split the proposer cannot see. ([fact]; medium confidence; source: https://arxiv.org/abs/2611.22299; https://ar5iv.labs.arxiv.org/html/2606.09498)
8. A manual version of the loop using issues, pull requests, and a saved reference task set is a plausible adaptation for chat-and-GitHub practitioners, but no reviewed source measures it. ([inference]; low confidence; source: https://blog.langchain.com/improving-deep-agents-with-harness-engineering/; https://arxiv.org/abs/2606.09498)
9. No reviewed source measures an improvement loop for source filters, quality thresholds, or author and site exclusions, so recommendations for that layer rest on analogy to the declarative-file loop. ([inference]; low confidence; source: https://arxiv.org/abs/2611.22299)
10. Agent memory promotion is mostly heuristic and weakly validated, and repository-scoped, citation-validated memory is the most auditable reviewed option for GitHub users. ([inference]; medium confidence; source: https://github.com/davidamitchell/Research/blob/main/Research/completed/2026-07-20-episodic-semantic-consolidation-agents.md; https://github.com/davidamitchell/Research/blob/main/Research/completed/2026-07-20-privacy-preserving-agent-long-term-memory.md)

### Evidence Map

| Claim | Source | Confidence | Notes |
|---|---|---|---|
| [fact] Gated loops gave held-out gains in nine combinations | https://arxiv.org/abs/2606.09498 | medium | single paper |
| [fact] Modular validated updates beat full rewrites | https://arxiv.org/abs/2611.22299 | medium | SWE-bench Lite |
| [fact] LangChain 52.8 to 66.5 | https://blog.langchain.com/improving-deep-agents-with-harness-engineering/ | medium | vendor |
| [fact] Context files do not generally help, cost over 20% more | https://arxiv.org/abs/2602.11988 | medium | coding tasks |
| [fact] Progressive disclosure design | https://www.anthropic.com/research/equipping-agents-for-the-real-world-with-agent-skills | medium | vendor |
| [inference] Skill pools need pruning | https://www.llms.blog/posts/how-agent-skills-work | low | secondary |
| [fact] Named failure modes and validation gates | https://arxiv.org/abs/2611.22299; https://ar5iv.labs.arxiv.org/html/2606.09498 | medium | related authors differ |
| [inference] Manual gate adaptation | https://blog.langchain.com/improving-deep-agents-with-harness-engineering/; https://arxiv.org/abs/2606.09498 | low | untested |
| [inference] No evidence for content-rule loops | https://arxiv.org/abs/2611.22299 | low | absence |
| [inference] Memory promotion weak; scoped memory auditable | https://github.com/davidamitchell/Research/blob/main/Research/completed/2026-07-20-episodic-semantic-consolidation-agents.md; https://github.com/davidamitchell/Research/blob/main/Research/completed/2026-07-20-privacy-preserving-agent-long-term-memory.md | medium | repository items |

### Assumptions

The practitioner can maintain a small saved reference task set and re-run it by hand after each change. [assumption; source: https://github.com/davidamitchell/Research/issues/700] This is reasonable because the cited gated loops need only a fixed split and an accept-or-revert decision, not automation. [assumption; source: https://arxiv.org/abs/2606.09498]

Benchmark gains on coding agents give directional guidance for chat and declarative-file workflows. [assumption; source: https://arxiv.org/abs/2611.22299] The justification is that the framework treats prompts, memory, and verification as editable components alike. [assumption; source: https://arxiv.org/abs/2611.22299]

### Analysis

The strongest and most transferable evidence concerns the gate, not the automation. [inference; source: https://arxiv.org/abs/2606.09498; https://arxiv.org/abs/2611.22299] The AGENTS.md study is a counterweight to the optimistic harness papers, since it shows that instruction additions can cost more than they return. [inference; source: https://arxiv.org/abs/2602.11988] A rival remedy is to keep adding rules and rely on stronger models; the cost evidence argues against that default, though it was measured on coding tasks only. [inference; source: https://arxiv.org/abs/2602.11988]

A practical cadence follows as an inference: review failure logs weekly, make at most one small change per pull request, re-run the saved reference set before merging, and prune rules and skills that no failure cites. [inference; source: https://arxiv.org/abs/2611.22299; https://www.anthropic.com/research/equipping-agents-for-the-real-world-with-agent-skills] Revert via the version history when the reference set regresses. [inference; source: https://arxiv.org/abs/2606.09498]

### Risks, Gaps, and Uncertainties

- Most gains come from benchmark settings with sandboxes and open-weight models. [inference; source: https://arxiv.org/abs/2606.09498]
- The AlphaSignal figures are secondary and some were measured on the evolution set. [fact; source: https://www.linkedin.com/pulse/10-layers-self-improving-harness-stack-alphasignal-nvzme]
- The Lilian Weng post cited by the Awesome list was not reviewed directly. [assumption; source: https://github.com/leezythu/Awesome-Harness-Self-Improvement]
- Evidence on content-quality rule loops is absent from the sources reviewed. [inference; source: https://github.com/davidamitchell/Research/issues/700]

### Open Questions

- Does a hand-run reference-set gate reproduce automated gains?
- What reference-set size suffices for a single practitioner?
- How should content exclusion lists be validated?

---

## Output

- Type: knowledge
- Description: A gated edit loop, adapted for chat and GitHub, is the best-supported improvement technique, with weak evidence for content-rule loops. [inference; source: https://arxiv.org/abs/2606.09498]
- Links: https://arxiv.org/abs/2606.09498; https://arxiv.org/abs/2611.22299; https://arxiv.org/abs/2602.11988
