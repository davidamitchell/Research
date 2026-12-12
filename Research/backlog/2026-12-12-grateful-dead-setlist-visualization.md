---
title: "Grateful Dead Setlist Visualization Design"
added: 2026-12-12T05:01:59+00:00
status: backlog  # backlog | in-progress | reviewing | completed
priority: medium  # low | medium | high
blocks: []  # slugs (filename without .md) of backlog items that cannot start until this one is complete
themes: [consciousness-cognition, benchmarks-eval]
started: ~
completed: ~
output: []  # skill | tool | agent | knowledge | backlog-item
cites: []          # slugs of items this item directly depends on or quotes
related: []        # slugs of thematically connected items
superseded_by: ~   # slug of a later item that overrides this one (null if not superseded)
supersedes: ~      # slug of an older item this one replaces (null if not applicable)
item_type: primary # primary | synthesis
confidence: medium # high | medium | low
versions: []       # entries: {version: "1.0", sha: "<commit-hash>", changed: YYYY-MM-DD, progress: "<path>", summary: "<one-line>"}
---

# Grateful Dead Setlist Visualization Design

## Research Question

Which evidence-supported visualization encodings, narrative techniques, and mobile adaptations best support accurate, low-cognitive-load exploration of Grateful Dead setlist and performance data, and what data preconditions and documented project failures should a design checklist address?

## Scope

**In scope:**
- Cleveland and McGill's perceptual hierarchy; Tufte's data-ink ratio, lie factor, direct labeling, and small multiples; Segel and Heer's narrative genres and Martini Glass, Interactive Slideshow, and Drill-Down structures; Wilkinson's Grammar of Graphics; and Amar, Eagan, and Stasko's ten primitive analytic tasks.
- A decision partition mapping magnitude comparison, temporal trends, part-to-whole, distributions, and multi-dimensional coverage and flow to recommended encodings and their rationale.
- Narrative titles, highlighting, selective annotation, comprehension, and clutter; mobile semantic generalization, glanceability, and touch targets.
- The distinction between performance instances and show appearances, including sandwich counting, and deterministic and fuzzy entity resolution for venue, date, and title variants across Carnegie Mellon University (CMU), Deadlists, etree, and streaming logs.
- Published Grateful Dead visualization project post-mortems and reported failure modes, including fixed-coordinate non-responsive Scalable Vector Graphics (SVG), legend-induced split attention, and over-annotation.

**Out of scope:**
- Implementation code and visualization library choices.
- Non-setlist data domains and purely aesthetic or branding decisions.

**Constraints:** Prioritize primary empirical sources and published project post-mortems; distinguish verified project failures from unconfirmed reports and identify evidence gaps. Produce an actionable checklist and decision partitioner rather than implementation code. No time horizon or access constraints were specified.

## Context

The answer will guide the design and review of desktop and mobile Grateful Dead setlist explorers, including how to avoid counting, readability, and responsiveness errors.

## Approach

Use a literature review and published project post-mortems to answer:

1. What perceptual accuracy rankings did Cleveland and McGill find for visual encodings?
2. What guidance do Tufte's data-ink ratio and lie factor offer for removing non-data ink and avoiding visual distortion?
3. What evidence supports direct labels and small multiples in reducing split attention or improving comparison?
4. How does Wilkinson's Grammar of Graphics describe the layers needed to specify a visualization?
5. What are Amar, Eagan, and Stasko's ten primitive analytic tasks, and how do they relate to setlist exploration?
6. For each of magnitude comparison, temporal trends, part-to-whole, distributions, and multi-dimensional coverage and flow, which encodings best support the relevant analytic tasks, and why? Derive this partition from questions 1–5.
7. How do Segel and Heer's narrative genres and Martini Glass, Interactive Slideshow, and Drill-Down structures differ?
8. What measured effects do titles, highlighting, and selective annotation have on comprehension, and when does clutter impose a penalty? Examine Shao et al. (2024).
9. Which mobile semantic-generalization, glanceability, and touch-target strategies preserve the tasks identified in question 5? Examine Hoffswell, Horak, Bentley et al., and Material Design guidance.
10. How should performance instances and show appearances be distinguished when counting sandwich sequences?
11. How can deterministic and fuzzy entity resolution reconcile venue, date, and title variants across the named setlist sources and streaming logs, and what uncertainty remains?
12. What failures and remedies are documented for the Darkstar Project / grateful-data.com, Truckin' Through Time, and Grateful Dead-iverse, including schema, sandwich, responsive SVG, legend, and annotation issues?
13. How can the evidence from questions 1–12 be translated into a desktop and mobile design checklist, with unsupported recommendations and limits clearly marked?

## Sources

- [ ] [grateful-data.com](https://grateful-data.com/) — project named in the issue; check for documentation and post-mortems.

The other authors, projects, and guidance named in Scope and Approach are search leads from the issue; locate and verify their original URLs during research.

## Related

- [Research workflow](../README.md)
- [Research item template](../_template.md)
- [Visualization-related research example](../completed/2026-03-05-swarm-pca-genetic-reinforcement-learning.md)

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

Evidence gathered per atomic question. Start each question with a fenced `prediction:` / `refuter:` / `held:` block (see research-prompt.md Step 2). Label each claim: **[fact]**, **[inference]**, or **[assumption]** with source.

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
