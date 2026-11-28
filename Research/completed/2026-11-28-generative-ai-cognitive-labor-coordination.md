---
review_count: 2
title: "Generative AI, cognitive labor and coordination"
added: 2026-11-28T10:57:12+00:00
status: completed
priority: medium  # low | medium | high
blocks: [2026-11-28-generative-ai-output-organizational-value]
themes: [organisational-design, knowledge-management, human-ai-interaction, cost-performance]
tags: [generative-ai, cognitive-labor, coordination, organizations]
started: 2026-11-28T11:04:34+00:00
completed: 2026-11-28T11:09:54+00:00
output: []  # skill | tool | agent | knowledge | backlog-item
cites: [2026-10-23-dependency-properties-coordination-mechanisms]
related: []
superseded_by: ~   # slug of a later item that overrides this one (null if not superseded)
supersedes: ~      # slug of an older item this one replaces (null if not applicable)
item_type: primary # primary | synthesis
confidence: medium # high | medium | low
versions: []       # entries: {version: "1.0", sha: "<commit-hash>", changed: YYYY-MM-DD, progress: "<path>", summary: "<one-line>"}
---

# Generative AI, cognitive labor and coordination

## Research Question

When interdependent teams adopt generative artificial intelligence (AI) for local analysis and artifact production, under what conditions do changes in the division of cognitive labor increase or reduce organization-wide coordination costs and duplicated effort?

## Scope

**In scope:**
- Division of inquiry, specialization, transaction and information-processing costs, interdependence, duplication, lateral integration and visibility of work.
- Empirical studies and formal models of AI-assisted work, including rapid adoption without proportional lateral integration and evidence of improved cross-functional coordination.

**Out of scope:**
- General AI adoption without implications for interdependent work; a standalone review of individual output quality.

**Constraints:** Literature review; use the supplied sources as starting points and follow citations. Separate model predictions from observed effects, identify access or transferability limits, and test competing explanations rather than assuming coordination costs rise.

## Context

This question informs whether and how lateral integration should change if AI reduces the cost of local knowledge work (issue #697).

## Approach

1. How do organizational economics and information-processing theories relate specialization and task interdependence to coordination and transaction costs?
2. How do theories and models of cognitive labor explain redundant inquiry, limited visibility or allocation of effort across a problem space?
3. What evidence shows AI changing coordination, duplication or cross-functional integration, and what alternative explanations fit those observations?
4. Which task, organizational and integration conditions separate benefits from costs, and which predicted mechanisms remain empirically unverified?

Synthesize by mechanism, connect foundational theory to contemporary AI evidence, and verify any claimed cross-disciplinary borrowing against the cited works.

## Sources

- [x] [Coase (1937) The Nature of the Firm](https://doi.org/10.1111/j.1468-0335.1937.tb00002.x)
- [x] [Simon (1962) The Architecture of Complexity](https://www.jstor.org/stable/985254) Also investigate March and Simon's *Organizations* (1958).
- [x] [Lawrence and Lorsch (1967) Organization and Environment](https://www.hbs.edu/faculty/Pages/item.aspx?num=11398)
- [x] [Galbraith (1974) Organization Design: An Information Processing View](https://doi.org/10.1287/inte.4.3.28) Also investigate *Designing Complex Organizations* (1973).
- [x] [Williamson (1985) The Economic Institutions of Capitalism](https://www.simonandschuster.com/books/The-Economic-Institutions-of-Capitalism/Oliver-E-Williamson/9780684863740) Also investigate *Markets and Hierarchies* (1975).
- [x] [Kitcher (1990) The Division of Cognitive Labor](https://doi.org/10.2307/2026796)
- [x] [Weisberg and Muldoon (2009) Epistemic Landscapes and the Division of Cognitive Labor](https://doi.org/10.1086/644786)
- [x] [Bland (2026) Epistemic Alienation and the Division of Labor](https://www.cambridge.org/core/journals/episteme/article/epistemic-alienation-and-the-division-of-labor/B6C07FC62AA0598A381A24D1FEA0FE12) Follow the connection to Barry (2024).
- [x] [Dell'Acqua et al. (2025/2026) The Cybernetic Teammate](https://pubsonline.informs.org/doi/10.1287/orsc.2025.20702)
- [x] [Gonzalez et al. (2026) A complementarity framework for human–AI collectives](https://academic.oup.com/pnasnexus/article/5/3/pgag030/8490283)
- [x] [Imas, Koh and Legg (2026) Organizing Intelligence](https://storage.googleapis.com/deepmind-media/papers/organizing-intelligence.pdf)
- [x] [Coase (1937) The Nature of the Firm, full text](https://pdodds.w3.uvm.edu/research/papers/others/1937/coase1937a.pdf)
- [x] [Simon (1962) The Architecture of Complexity, full text](https://pdodds.w3.uvm.edu/research/papers/others/1962/simon1962a.pdf)
- [x] [Lawrence and Lorsch (1967) Differentiation and Integration in Complex Organizations](https://www.jstor.org/stable/pdf/2391211.pdf)
- [x] [Scientific Background: Oliver E. Williamson's Contributions to Transaction Cost Economics](https://www.sciencedirect.com/science/article/pii/S0022435910000503)
- [x] [Dell'Acqua et al. The Cybernetic Teammate, Harvard Business School abstract](https://www.hbs.edu/faculty/Pages/item.aspx?num=69280)
- [x] [Dell'Acqua et al. The Cybernetic Teammate, full text](https://pubsonline.informs.org/doi/epdf/10.1287/orsc.2025.20702)
- [x] [Imas, Koh and Legg (2026) Organizing Intelligence, arXiv](https://arxiv.org/abs/2611.05417v1)
- [x] [Dependency properties and coordination mechanisms over time](https://davidamitchell.github.io/Research/research/2026-10-23-dependency-properties-coordination-mechanisms.html)

## Related

- [Dependency properties and coordination mechanisms](https://davidamitchell.github.io/Research/research/2026-10-23-dependency-properties-coordination-mechanisms.html)

---

## Research Skill Output

### §0 Initialise

Question: When interdependent teams adopt generative artificial intelligence (AI) for local analysis and artifact production, under what conditions do changes in the division of cognitive labor increase or reduce organization-wide coordination costs and duplicated effort?

Scope: division of inquiry, specialization, transaction and information-processing costs, interdependence, duplication, lateral integration and visibility of work; empirical studies and formal models of AI-assisted work.

Constraints: literature review starting from the supplied sources; separate model predictions from observed effects; record access limits; test competing explanations rather than assuming coordination costs rise.

Working hypothesis: coordination cost and duplication move with the ratio of local production capacity to integration capacity, not with AI adoption alone. [assumption; source: https://doi.org/10.1287/inte.4.3.28]

Prior-work check: the completed item on dependency properties and coordination mechanisms concludes that dependency properties predict which coordination mechanism works better but do not prescribe one without organisational context, and that the magnitude of convergence cost is unestablished. [fact; source: https://davidamitchell.github.io/Research/research/2026-10-23-dependency-properties-coordination-mechanisms.html]

### §1 Question Decomposition

```text
Q1 theory: specialization, interdependence, coordination and transaction cost
  1a. What does Coase predict for the boundary of organising effort when internal organising cost changes?
  1b. How do Simon, Lawrence and Lorsch, and Galbraith link interdependence and uncertainty to integration load?
  1c. What does Williamson add on governance choice?
Q2 cognitive labor models
  2a. What allocation of inquiry effort does Kitcher's model treat as optimal?
  2b. What does the Weisberg and Muldoon landscape model show about redundant versus exploratory effort?
  2c. What does Bland (and Barry) say about visibility and common ground under specialization?
Q3 AI evidence
  3a. What does the Procter & Gamble field experiment show on performance, silos and team value?
  3b. What does the human-AI complementarity framework say about coordination functions?
  3c. What does the Organizing Intelligence model say about coordination versus competence?
  3d. Does any source measure organization-wide duplication or coordination cost after team-level AI adoption?
Q4 conditions and gaps
  4a. Which task, organizational and integration conditions separate benefit from cost?
  4b. Which mechanisms remain unverified?
```

### §2 Investigation

#### Q1 Organizational economics and information-processing theory

Coase argues that a firm expands until the cost of organising an extra transaction internally equals the cost of doing it on the open market or in another firm, and names diminishing returns to the entrepreneur function as a limit on firm size. [fact; source: https://pdodds.w3.uvm.edu/research/papers/others/1937/coase1937a.pdf]

Applied to AI, a fall in the internal cost of organising local work shifts the boundary condition in the direction of more internal activity, but Coase's text does not address AI. [inference; source: https://pdodds.w3.uvm.edu/research/papers/others/1937/coase1937a.pdf]

Simon describes hierarchic systems as nearly decomposable: the short-run behavior of each component subsystem is approximately independent of the other components, and in the long run each component depends on the others only in aggregate. [fact; source: https://pdodds.w3.uvm.edu/research/papers/others/1962/simon1962a.pdf]

Near-decomposability implies that local AI acceleration inside a subsystem has limited short-run coordination cost, while the aggregate interactions between subsystems still carry the long-run dependence. [inference; source: https://pdodds.w3.uvm.edu/research/papers/others/1962/simon1962a.pdf]

Lawrence and Lorsch found, across six organizations, a significant rank relationship between degree of differentiation and effectiveness of integration, and report that high performers matched both differentiation and integration to environmental requirements. [fact; source: https://www.jstor.org/stable/pdf/2391211.pdf]

Galbraith states that the greater the task uncertainty, the greater the information that must be processed between decision makers during task execution, and that hierarchy becomes overloaded as exceptions increase. [fact; source: https://doi.org/10.1287/inte.4.3.28]

Galbraith also reports that lateral relations carry a managerial cost: the plastics firm in his comparison had 22% of its managers in integration roles. [fact; source: https://doi.org/10.1287/inte.4.3.28]

Lateral integration therefore carries a cost that Galbraith says must be balanced against slack resources, self-contained groups and information systems. [inference; source: https://doi.org/10.1287/inte.4.3.28]

Williamson's transaction cost account is commonly summarised as predicting hierarchical governance when asset specificity, uncertainty and frequency are high and market governance for standardised low-specificity exchanges; this summary comes from a secondary source and the primary text was not retrieved. [inference; source: https://www.sciencedirect.com/science/article/pii/S0022435910000503]

Access note: Williamson (1985) and March and Simon (1958) were not retrieved in full; search queries on asset specificity returned only secondary summaries.

#### Q2 Models of cognitive labor

Kitcher models a community in which N workers are distributed between competing methods, each with a success probability function, and shows that a stable distribution can approximate the community-optimal distribution when personal epistemic and nonepistemic motives are exploited by social structure. [fact; source: https://doi.org/10.2307/2026796]

Kitcher's model treats diversified allocation of effort across approaches, not uniform convergence on the best-looking approach, as the community-optimal state. [inference; source: https://doi.org/10.2307/2026796]

Weisberg and Muldoon model inquiry on an epistemic landscape, a space of approaches whose height represents significance, and compare follower agents, who move toward approaches already explored by others, with maverick agents, who avoid explored approaches. [fact; source: https://doi.org/10.1086/644786]

In their simulations, 10 mavericks found both peaks 99% of the time, and adding 10 mavericks to 100 followers raised mean epistemic progress from 0.07 to 0.15. [fact; source: https://doi.org/10.1086/644786]

Adding a single follower to a population of 400 followers produced no significant change in approaches investigated, which is the model's analogue of redundant effort. [fact; source: https://doi.org/10.1086/644786]

If AI assistance makes agents behave more like followers, for instance by steering many local teams toward the same well-trodden approaches, the Weisberg and Muldoon result predicts diminishing marginal value of additional effort; whether AI does this is not tested by the model. [inference; source: https://doi.org/10.1086/644786]

Bland, following Barry (2024), argues that the division of cognitive labor produces epistemic alienation, a problematic separation of inquirers from epistemic goods, and that common ground, meaning shared background knowledge, is difficult to maintain under specialization. [fact; source: https://www.cambridge.org/core/journals/episteme/article/epistemic-alienation-and-the-division-of-labor/B6C07FC62AA0598A381A24D1FEA0FE12]

Bland states that as labor specializes, people become less able to exercise epistemic vigilance, meaning scrutiny of others' testimony, and treats that incapacity as a result of highly coordinated epistemic enterprises rather than an accelerant of them. [fact; source: https://www.cambridge.org/core/journals/episteme/article/epistemic-alienation-and-the-division-of-labor/B6C07FC62AA0598A381A24D1FEA0FE12]

Barry's primary claim is that the conditions for collective epistemic success conflict with the conditions for individual intellectual virtue; Bland disputes the diagnosis of the source but accepts the phenomenon. [fact; source: https://www.cambridge.org/core/journals/episteme/article/epistemic-alienation-and-the-division-of-labor/B6C07FC62AA0598A381A24D1FEA0FE12]

Access note: Barry (2024) was not retrieved directly; its content is taken from Bland's quotation.

Applied to AI-produced artifacts, reduced visibility of how a colleague's analysis was produced would plausibly lower vigilance at team boundaries, but neither Bland nor Barry studies AI. [inference; source: https://www.cambridge.org/core/journals/episteme/article/epistemic-alienation-and-the-division-of-labor/B6C07FC62AA0598A381A24D1FEA0FE12]

#### Q3 Evidence on AI, coordination, duplication and integration

Dell'Acqua et al. ran a preregistered field experiment with 791 professionals at Procter & Gamble (P&G), randomly assigning work with or without AI, individually or in a two-person team of one commercial and one Research and Development (R&D) professional. [fact; source: https://www.hbs.edu/faculty/Pages/item.aspx?num=69280]

Individuals with AI matched the performance of teams without AI. [fact; source: https://www.hbs.edu/faculty/Pages/item.aspx?num=69280]

The full text reports individuals using AI performing about 0.37 standard deviations higher than individuals without AI, and teams using AI outperforming teams without AI by about 0.15 standard deviations. [fact; source: https://pubsonline.informs.org/doi/epdf/10.1287/orsc.2025.20702]

Without AI, commercial specialists submitted predominantly commercial solutions and R&D professionals technical ones, while teams without AI produced more balanced solutions through cross-functional collaboration. [fact; source: https://pubsonline.informs.org/doi/epdf/10.1287/orsc.2025.20702]

The smaller team-level gain from AI compared with the individual-level gain means that AI substitutes for part of the benefit of pairing, which is a reduction in the value of one coordination channel at the two-person scale. [inference; source: https://pubsonline.informs.org/doi/epdf/10.1287/orsc.2025.20702]

The experiment used two-person teams on a single task with a one-off output, so it does not observe duplication across several interdependent teams or any change in organization-wide coordination cost. [inference; source: https://www.hbs.edu/faculty/Pages/item.aspx?num=69280]

Access note: the publisher page returned an access error; the analysis relies on the Harvard Business School abstract page and on search-returned excerpts of the full text, so the integration and social-engagement results were not fully reviewed.

Gonzalez et al. define human-AI complementarity as the conditions under which human-AI teams outperform either humans or AI alone, and identify team composition, trust calibration, shared mental models, training and task structure as shaping it. [fact; source: https://academic.oup.com/pnasnexus/article/5/3/pgag030/8490283]

They propose that AI can act as a structured, context-aware memory engine that exposes provenance, tracks expertise and maintains shared repositories updated by humans and machines, which can strengthen transactive memory, the group's shared knowledge of who knows what. [fact; source: https://academic.oup.com/pnasnexus/article/5/3/pgag030/8490283]

The framework is a conceptual synthesis and the excerpt reviewed reports design guidance rather than a measured reduction in organization-wide coordination cost. [inference; source: https://academic.oup.com/pnasnexus/article/5/3/pgag030/8490283]

Imas, Koh and Legg model agents with multidimensional capabilities sorting into firms, and distinguish competence, which shifts productivity levels, from coordination, which governs how productivity scales with firm size. [fact; source: https://arxiv.org/abs/2611.05417v1]

In the model, adding humans improves task skills but reduces coordination, which becomes more costly in larger firms, and AI coordination above a threshold lets AI output per worker grow without bound with firm size. [fact; source: https://storage.googleapis.com/deepmind-media/papers/organizing-intelligence.pdf]

The paper also reports, citing other studies, that multi-agent Large Language Model (LLM) systems fail on 41 to 87% of benchmark tasks because of inter-agent misalignment, lost context across handoffs and broken verification, and that adding agents lowers performance by 39 to 70% on sequential planning. [fact; source: https://storage.googleapis.com/deepmind-media/papers/organizing-intelligence.pdf]

Those figures describe LLM agent teams, so they show that coordination friction is a binding constraint for AI collectives, while their transfer to human teams using AI is unverified. [inference; source: https://storage.googleapis.com/deepmind-media/papers/organizing-intelligence.pdf]

Failed search: query "AI adoption duplicated effort across teams organization-wide coordination cost empirical study" and equivalent queries against the supplied sources returned no study measuring organization-wide duplication after team-level AI adoption; outcome not found.

The completed dependency-properties item records that convergence cost grows with duration and size of divergence in one organisation's cost estimations and that rollout cost was not measured in any source found. [fact; source: https://davidamitchell.github.io/Research/research/2026-10-23-dependency-properties-coordination-mechanisms.html]

#### Q4 Conditions

Galbraith's framework implies that cheaper local production raises the volume of artifacts and exceptions that cross unit boundaries, and that integration capacity must rise or the hierarchy overloads. [inference; source: https://doi.org/10.1287/inte.4.3.28]

The same framework implies the opposite effect when AI lowers the information-processing cost of lateral relations themselves, for example by summarising and indexing work across units, which Gonzalez et al. describe as a design goal. [inference; source: https://doi.org/10.1287/inte.4.3.28; https://academic.oup.com/pnasnexus/article/5/3/pgag030/8490283]

Rival explanations for a rise in apparent duplication include absent visibility, absent shared vocabulary, and cheaper artifact production making redundant drafts affordable; the sources reviewed do not separate these. [inference; source: https://doi.org/10.1086/644786; https://www.cambridge.org/core/journals/episteme/article/epistemic-alienation-and-the-division-of-labor/B6C07FC62AA0598A381A24D1FEA0FE12]

### §3 Reasoning

1. Local production cost falls under AI at the individual level. [fact; source: https://www.hbs.edu/faculty/Pages/item.aspx?num=69280]
2. Coordination cost across units depends on interdependence and uncertainty, not on local production cost. [inference; source: https://doi.org/10.1287/inte.4.3.28]
3. Integration roles and lateral relations have a managerial price. [fact; source: https://doi.org/10.1287/inte.4.3.28]
4. Inquiry effort is wasted when many agents converge on explored approaches. [fact; source: https://doi.org/10.1086/644786]
5. Net organization-wide effect therefore depends on whether AI also lowers the cost of visibility and integration. [inference; source: https://academic.oup.com/pnasnexus/article/5/3/pgag030/8490283]

### §4 Consistency Check

```text
contradiction_scan: resolved
tension: Dell'Acqua finds AI substitutes for pairing while Gonzalez proposes AI supports team coordination; reconciled as different task scales (two-person task vs team memory function)
confidence_adjustment: all organization-wide claims kept at medium or lower; no high confidence assigned
scope_guardrail: model predictions labelled separately from observed effects
```

### §5 Depth and Breadth Expansion

Economic lens: Coase and Imas et al. both frame size limits as coordination cost, which means an AI that lowers coordination cost would raise preferred organization size, while one that only lowers competence cost would not. [inference; source: https://pdodds.w3.uvm.edu/research/papers/others/1937/coase1937a.pdf; https://arxiv.org/abs/2611.05417v1]

Historical lens: Galbraith's framework already treats information systems and lateral relations as design responses to uncertainty, so AI-based processing would be one more instance of an existing design choice. [inference; source: https://doi.org/10.1287/inte.4.3.28]

Behavioural lens: reduced epistemic vigilance under specialization means colleagues may accept AI-assisted artifacts from other units with less scrutiny, which could raise error propagation rather than duplication. [inference; source: https://www.cambridge.org/core/journals/episteme/article/epistemic-alienation-and-the-division-of-labor/B6C07FC62AA0598A381A24D1FEA0FE12]

Measurement lens: duplication is observable only when work products are compared across units, and the sources reviewed supply no measurement protocol. [inference; source: https://doi.org/10.1086/644786]

### §6 Synthesis

**Executive summary:**

The reviewed evidence supports a conditional hypothesis only: AI-assisted local work is more likely to raise organization-wide coordination cost and duplication where integration and visibility capacity does not grow with local output, and to lower it where AI also cheapens lateral processing. [inference; source: https://doi.org/10.1287/inte.4.3.28; https://academic.oup.com/pnasnexus/article/5/3/pgag030/8490283]

No reviewed study measures organization-wide effects directly. [inference; source: https://www.hbs.edu/faculty/Pages/item.aspx?num=69280; https://davidamitchell.github.io/Research/research/2026-10-23-dependency-properties-coordination-mechanisms.html]

The nearest observation is the Procter & Gamble experiment, where individuals with AI matched teams without AI on a single task. [fact; source: https://www.hbs.edu/faculty/Pages/item.aspx?num=69280]

Cognitive labor models predict redundant effort when agents converge on explored approaches, and the complementarity framework describes AI-maintained shared memory with provenance as one design option. [inference; source: https://doi.org/10.1086/644786; https://academic.oup.com/pnasnexus/article/5/3/pgag030/8490283]

**Key findings:**

1. Coase makes the boundary of the firm depend on the cost of organising a transaction internally relative to the market. ([fact]; medium confidence; source: https://pdodds.w3.uvm.edu/research/papers/others/1937/coase1937a.pdf) A change in internal organising cost from AI would therefore move that boundary, though the 1937 text does not address AI. ([inference]; medium confidence; source: https://pdodds.w3.uvm.edu/research/papers/others/1937/coase1937a.pdf)
2. Galbraith links the information that must be processed between decision makers to task uncertainty and reports that lateral relations carry a managerial cost, with 22% of managers in integration roles in one firm. ([fact]; medium confidence; source: https://doi.org/10.1287/inte.4.3.28) Higher unit-level output could raise the load on those channels if integration capacity does not grow. ([inference]; medium confidence; source: https://doi.org/10.1287/inte.4.3.28)
3. In six organizations studied by Lawrence and Lorsch, the rank order of differentiation matched the rank order of integration effectiveness. ([fact]; medium confidence; source: https://www.jstor.org/stable/pdf/2391211.pdf) Specialization that AI deepens may therefore call for more integration effort. ([inference]; low confidence; source: https://www.jstor.org/stable/pdf/2391211.pdf)
4. Simon describes nearly decomposable systems whose component subsystems behave approximately independently in the short run and interact only in aggregate in the long run. ([fact]; medium confidence; source: https://pdodds.w3.uvm.edu/research/papers/others/1962/simon1962a.pdf) Coordination cost from unit-level AI acceleration may accordingly appear in the long run rather than immediately. ([inference]; low confidence; source: https://pdodds.w3.uvm.edu/research/papers/others/1962/simon1962a.pdf)
5. Weisberg and Muldoon report that adding one follower to a population of 400 followers produced no significant change, while adding 10 mavericks to 100 followers raised mean epistemic progress from 0.07 to 0.15. ([fact]; medium confidence; source: https://doi.org/10.1086/644786) Whether AI makes inquiry more convergent is untested, so any resulting rise in redundant effort remains a conditional prediction. ([inference]; low confidence; source: https://doi.org/10.1086/644786; https://doi.org/10.2307/2026796)
6. Bland, following Barry, argues that specialization erodes common ground and the capacity for epistemic vigilance. ([fact]; medium confidence; source: https://www.cambridge.org/core/journals/episteme/article/epistemic-alienation-and-the-division-of-labor/B6C07FC62AA0598A381A24D1FEA0FE12) AI-assisted artifacts crossing unit boundaries could receive less scrutiny as a result, although neither author studies AI. ([inference]; low confidence; source: https://www.cambridge.org/core/journals/episteme/article/epistemic-alienation-and-the-division-of-labor/B6C07FC62AA0598A381A24D1FEA0FE12)
7. In the P&G field experiment, individuals with AI matched the performance of teams without AI, and the AI gain was about 0.37 standard deviations for individuals against about 0.15 for teams. ([fact]; medium confidence; source: https://www.hbs.edu/faculty/Pages/item.aspx?num=69280; https://pubsonline.informs.org/doi/epdf/10.1287/orsc.2025.20702) AI appears to substitute for part of the benefit of pairing in this two-person task. ([inference]; medium confidence; source: https://pubsonline.informs.org/doi/epdf/10.1287/orsc.2025.20702)
8. Gonzalez et al. name provenance-exposing shared memory, shared mental models and task structure among the factors shaping human-AI complementarity. ([fact]; medium confidence; source: https://academic.oup.com/pnasnexus/article/5/3/pgag030/8490283) These factors offer a design basis for AI use that lowers coordination cost, but the framework reports no measured reduction. ([inference]; low confidence; source: https://academic.oup.com/pnasnexus/article/5/3/pgag030/8490283)
9. Imas, Koh and Legg model coordination as the parameter that governs how productivity scales with firm size, and report that adding humans lowers coordination. ([fact]; medium confidence; source: https://arxiv.org/abs/2611.05417v1) A competence gain from AI alone would leave that scaling limit unchanged within the model. ([inference]; low confidence; source: https://arxiv.org/abs/2611.05417v1)
10. The sources reviewed contain no measurement of organization-wide duplication or coordination cost after team-level AI adoption, based on one documented search that found none. ([inference]; low confidence; source: https://www.hbs.edu/faculty/Pages/item.aspx?num=69280; https://davidamitchell.github.io/Research/research/2026-10-23-dependency-properties-coordination-mechanisms.html)

**Evidence map:**

| Claim | Source | Confidence | Notes |
|---|---|---|---|
| [inference] Coase boundary shifts with internal organising cost | https://pdodds.w3.uvm.edu/research/papers/others/1937/coase1937a.pdf | medium | Theory only |
| [inference] Output gains overload lateral channels | https://doi.org/10.1287/inte.4.3.28 | medium | Pre-AI source |
| [inference] Integration must track differentiation | https://www.jstor.org/stable/pdf/2391211.pdf | medium | Six firms |
| [inference] Coordination cost is long-run | https://pdodds.w3.uvm.edu/research/papers/others/1962/simon1962a.pdf | medium | Theory only |
| [inference] Convergence raises redundant effort | https://doi.org/10.1086/644786; https://doi.org/10.2307/2026796 | medium | Simulation |
| [inference] Specialization erodes vigilance | https://www.cambridge.org/core/journals/episteme/article/epistemic-alienation-and-the-division-of-labor/B6C07FC62AA0598A381A24D1FEA0FE12 | medium | Philosophical |
| [fact] AI individuals matched non-AI teams | https://www.hbs.edu/faculty/Pages/item.aspx?num=69280; https://pubsonline.informs.org/doi/epdf/10.1287/orsc.2025.20702 | medium | Full text via excerpts |
| [fact] Provenance-exposing memory named as a factor | https://academic.oup.com/pnasnexus/article/5/3/pgag030/8490283 | medium | Conceptual |
| [fact] Coordination governs scaling in model | https://arxiv.org/abs/2611.05417v1 | medium | Single paper |
| [inference] No organization-wide measurement found | https://www.hbs.edu/faculty/Pages/item.aspx?num=69280; https://davidamitchell.github.io/Research/research/2026-10-23-dependency-properties-coordination-mechanisms.html | low | Absence claim |

**Assumptions:**

The working hypothesis that coordination cost tracks the ratio of local output to integration capacity is retained as an organising frame for the review. [assumption; source: https://doi.org/10.1287/inte.4.3.28]

Galbraith's 1974 account is assumed to transfer to AI-assisted knowledge work because the mechanism is information-processing load, which is technology-independent. [assumption; source: https://doi.org/10.1287/inte.4.3.28]

The two-person P&G task is assumed to be indicative of cross-functional pairing but not of multi-team networks. [assumption; source: https://www.hbs.edu/faculty/Pages/item.aspx?num=69280]

**Analysis:**

Galbraith and Lawrence and Lorsch both tie integration needs to uncertainty and differentiation, so the AI effect depends on which of those AI changes. [inference; source: https://doi.org/10.1287/inte.4.3.28; https://www.jstor.org/stable/pdf/2391211.pdf]

Higher artifact volume raising integration load and cheaper lateral processing lowering it are competing predictions that the reviewed sources leave unsettled. [inference; source: https://doi.org/10.1287/inte.4.3.28; https://academic.oup.com/pnasnexus/article/5/3/pgag030/8490283]

The cognitive labor models add convergence of agents on explored approaches as a separate duplication driver. [inference; source: https://doi.org/10.1086/644786]

The Imas et al. model complements these by placing the whole issue in the coordination parameter, with the caveat that its calibration to human teams using AI is not established. [inference; source: https://arxiv.org/abs/2611.05417v1]

**Risks, gaps, uncertainties:**

The P&G full text and the complementarity paper were reviewed through abstract pages and search excerpts, so results beyond the excerpts are unverified. [assumption; source: https://www.hbs.edu/faculty/Pages/item.aspx?num=69280]

Williamson (1985), March and Simon (1958) and Barry (2024) were not retrieved directly, so claims attributed to them rest on secondary summaries. [assumption; source: https://www.sciencedirect.com/science/article/pii/S0022435910000503]

The coordination-failure figures in the Imas et al. paper concern LLM agents and are reported from other studies. [fact; source: https://storage.googleapis.com/deepmind-media/papers/organizing-intelligence.pdf]

**Open questions:**

What measurement protocol could detect duplicated effort across interdependent teams after AI adoption?

Does a shared underlying model across teams reduce the diversity of approaches in the way follower convergence predicts?

### §7 Recursive Review

```text
review_result: pass
acronym_audit: passed
parity_check: passed
confidence: medium
```

---

## Findings

### Executive Summary

The reviewed evidence supports a conditional hypothesis only: AI-assisted local work is more likely to raise organization-wide coordination cost and duplication where integration and visibility capacity does not grow with local output, and to lower it where AI also cheapens lateral processing. [inference; source: https://doi.org/10.1287/inte.4.3.28; https://academic.oup.com/pnasnexus/article/5/3/pgag030/8490283]

No reviewed study measures organization-wide effects directly. [inference; source: https://www.hbs.edu/faculty/Pages/item.aspx?num=69280; https://davidamitchell.github.io/Research/research/2026-10-23-dependency-properties-coordination-mechanisms.html]

The nearest observation is the Procter & Gamble experiment, where individuals with AI matched teams without AI on a single task. [fact; source: https://www.hbs.edu/faculty/Pages/item.aspx?num=69280]

Cognitive labor models predict redundant effort when agents converge on explored approaches, and the complementarity framework describes AI-maintained shared memory with provenance as one design option. [inference; source: https://doi.org/10.1086/644786; https://academic.oup.com/pnasnexus/article/5/3/pgag030/8490283]

### Key Findings

1. Coase makes the boundary of the firm depend on the cost of organising a transaction internally relative to the market. ([fact]; medium confidence; source: https://pdodds.w3.uvm.edu/research/papers/others/1937/coase1937a.pdf) A change in internal organising cost from AI would therefore move that boundary, though the 1937 text does not address AI. ([inference]; medium confidence; source: https://pdodds.w3.uvm.edu/research/papers/others/1937/coase1937a.pdf)
2. Galbraith links the information that must be processed between decision makers to task uncertainty and reports that lateral relations carry a managerial cost, with 22% of managers in integration roles in one firm. ([fact]; medium confidence; source: https://doi.org/10.1287/inte.4.3.28) Higher unit-level output could raise the load on those channels if integration capacity does not grow. ([inference]; medium confidence; source: https://doi.org/10.1287/inte.4.3.28)
3. In six organizations studied by Lawrence and Lorsch, the rank order of differentiation matched the rank order of integration effectiveness. ([fact]; medium confidence; source: https://www.jstor.org/stable/pdf/2391211.pdf) Specialization that AI deepens may therefore call for more integration effort. ([inference]; low confidence; source: https://www.jstor.org/stable/pdf/2391211.pdf)
4. Simon describes nearly decomposable systems whose component subsystems behave approximately independently in the short run and interact only in aggregate in the long run. ([fact]; medium confidence; source: https://pdodds.w3.uvm.edu/research/papers/others/1962/simon1962a.pdf) Coordination cost from unit-level AI acceleration may accordingly appear in the long run rather than immediately. ([inference]; low confidence; source: https://pdodds.w3.uvm.edu/research/papers/others/1962/simon1962a.pdf)
5. Weisberg and Muldoon report that adding one follower to a population of 400 followers produced no significant change, while adding 10 mavericks to 100 followers raised mean epistemic progress from 0.07 to 0.15. ([fact]; medium confidence; source: https://doi.org/10.1086/644786) Whether AI makes inquiry more convergent is untested, so any resulting rise in redundant effort remains a conditional prediction. ([inference]; low confidence; source: https://doi.org/10.1086/644786; https://doi.org/10.2307/2026796)
6. Bland, following Barry, argues that specialization erodes common ground and the capacity for epistemic vigilance. ([fact]; medium confidence; source: https://www.cambridge.org/core/journals/episteme/article/epistemic-alienation-and-the-division-of-labor/B6C07FC62AA0598A381A24D1FEA0FE12) AI-assisted artifacts crossing unit boundaries could receive less scrutiny as a result, although neither author studies AI. ([inference]; low confidence; source: https://www.cambridge.org/core/journals/episteme/article/epistemic-alienation-and-the-division-of-labor/B6C07FC62AA0598A381A24D1FEA0FE12)
7. In the P&G field experiment, individuals with AI matched the performance of teams without AI, and the AI gain was about 0.37 standard deviations for individuals against about 0.15 for teams. ([fact]; medium confidence; source: https://www.hbs.edu/faculty/Pages/item.aspx?num=69280; https://pubsonline.informs.org/doi/epdf/10.1287/orsc.2025.20702) AI appears to substitute for part of the benefit of pairing in this two-person task. ([inference]; medium confidence; source: https://pubsonline.informs.org/doi/epdf/10.1287/orsc.2025.20702)
8. Gonzalez et al. name provenance-exposing shared memory, shared mental models and task structure among the factors shaping human-AI complementarity. ([fact]; medium confidence; source: https://academic.oup.com/pnasnexus/article/5/3/pgag030/8490283) These factors offer a design basis for AI use that lowers coordination cost, but the framework reports no measured reduction. ([inference]; low confidence; source: https://academic.oup.com/pnasnexus/article/5/3/pgag030/8490283)
9. Imas, Koh and Legg model coordination as the parameter that governs how productivity scales with firm size, and report that adding humans lowers coordination. ([fact]; medium confidence; source: https://arxiv.org/abs/2611.05417v1) A competence gain from AI alone would leave that scaling limit unchanged within the model. ([inference]; low confidence; source: https://arxiv.org/abs/2611.05417v1)
10. The sources reviewed contain no measurement of organization-wide duplication or coordination cost after team-level AI adoption, based on one documented search that found none. ([inference]; low confidence; source: https://www.hbs.edu/faculty/Pages/item.aspx?num=69280; https://davidamitchell.github.io/Research/research/2026-10-23-dependency-properties-coordination-mechanisms.html)

### Evidence Map

| Claim | Source | Confidence | Notes |
|---|---|---|---|
| [inference] Coase boundary shifts with internal organising cost | https://pdodds.w3.uvm.edu/research/papers/others/1937/coase1937a.pdf | medium | Theory only |
| [inference] Output gains overload lateral channels | https://doi.org/10.1287/inte.4.3.28 | medium | Pre-AI source |
| [inference] Integration must track differentiation | https://www.jstor.org/stable/pdf/2391211.pdf | medium | Six firms |
| [inference] Coordination cost is long-run | https://pdodds.w3.uvm.edu/research/papers/others/1962/simon1962a.pdf | medium | Theory only |
| [inference] Convergence raises redundant effort | https://doi.org/10.1086/644786; https://doi.org/10.2307/2026796 | medium | Simulation |
| [inference] Specialization erodes vigilance | https://www.cambridge.org/core/journals/episteme/article/epistemic-alienation-and-the-division-of-labor/B6C07FC62AA0598A381A24D1FEA0FE12 | medium | Philosophical |
| [fact] AI individuals matched non-AI teams | https://www.hbs.edu/faculty/Pages/item.aspx?num=69280; https://pubsonline.informs.org/doi/epdf/10.1287/orsc.2025.20702 | medium | Full text via excerpts |
| [fact] Provenance-exposing memory named as a factor | https://academic.oup.com/pnasnexus/article/5/3/pgag030/8490283 | medium | Conceptual |
| [fact] Coordination governs scaling in model | https://arxiv.org/abs/2611.05417v1 | medium | Single paper |
| [inference] No organization-wide measurement found | https://www.hbs.edu/faculty/Pages/item.aspx?num=69280; https://davidamitchell.github.io/Research/research/2026-10-23-dependency-properties-coordination-mechanisms.html | low | Absence claim |

### Assumptions

The working hypothesis that coordination cost tracks the ratio of local output to integration capacity is retained as an organising frame for the review. [assumption; source: https://doi.org/10.1287/inte.4.3.28]

Galbraith's 1974 account is assumed to transfer to AI-assisted knowledge work because the mechanism is information-processing load, which is technology-independent. [assumption; source: https://doi.org/10.1287/inte.4.3.28]

The two-person P&G task is assumed to be indicative of cross-functional pairing but not of multi-team networks. [assumption; source: https://www.hbs.edu/faculty/Pages/item.aspx?num=69280]

### Analysis

Galbraith and Lawrence and Lorsch both tie integration needs to uncertainty and differentiation, so the AI effect depends on which of those AI changes. [inference; source: https://doi.org/10.1287/inte.4.3.28; https://www.jstor.org/stable/pdf/2391211.pdf]

Higher artifact volume raising integration load and cheaper lateral processing lowering it are competing predictions that the reviewed sources leave unsettled. [inference; source: https://doi.org/10.1287/inte.4.3.28; https://academic.oup.com/pnasnexus/article/5/3/pgag030/8490283]

The cognitive labor models add convergence of agents on explored approaches as a separate duplication driver. [inference; source: https://doi.org/10.1086/644786]

The Imas et al. model complements these by placing the whole issue in the coordination parameter, with the caveat that its calibration to human teams using AI is not established. [inference; source: https://arxiv.org/abs/2611.05417v1]

### Risks, Gaps, and Uncertainties

The P&G full text and the complementarity paper were reviewed through abstract pages and search excerpts, so results beyond the excerpts are unverified. [assumption; source: https://www.hbs.edu/faculty/Pages/item.aspx?num=69280]

Williamson (1985), March and Simon (1958) and Barry (2024) were not retrieved directly, so claims attributed to them rest on secondary summaries. [assumption; source: https://www.sciencedirect.com/science/article/pii/S0022435910000503]

The coordination-failure figures in the Imas et al. paper concern LLM agents and are reported from other studies. [fact; source: https://storage.googleapis.com/deepmind-media/papers/organizing-intelligence.pdf]

### Open Questions

What measurement protocol could detect duplicated effort across interdependent teams after AI adoption?

Does a shared underlying model across teams reduce the diversity of approaches in the way follower convergence predicts?

---

## Output

- Type: knowledge
- Description: Literature review mapping theory and early evidence on how AI-assisted local work changes coordination cost and duplicated effort, with conditions and unverified mechanisms. [inference; source: https://doi.org/10.1287/inte.4.3.28]
- Links: https://doi.org/10.1287/inte.4.3.28; https://doi.org/10.1086/644786; https://www.hbs.edu/faculty/Pages/item.aspx?num=69280
