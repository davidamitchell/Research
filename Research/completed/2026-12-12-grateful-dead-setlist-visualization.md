---
review_count: 2
title: "Grateful Dead Setlist Visualization Design"
added: 2026-12-12T05:01:59+00:00
status: completed
priority: medium  # low | medium | high
blocks: []  # slugs (filename without .md) of backlog items that cannot start until this one is complete
themes: [human-ai-interaction, knowledge-management, benchmarks-eval]
theme_gaps: [data-visualization]
gaps:
  - "Do any published Grateful Dead visualization projects document legend-induced split attention or over-annotation as measured failures, rather than as design-guideline risks?"
  - "Which published rule, if any, defines how a sandwich song (a song split by another song) should be counted when ranking setlist statistics across sources?"
  - "How large is the measured effect of direct labels versus legends on comprehension accuracy in controlled experiments with peer-reviewed protocols?"
started: 2026-12-12T09:17:17+00:00
completed: 2026-12-12T09:28:43+00:00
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

- [Berry Darkstar Project (grateful-data.com repository README)](https://github.com/MichaelAdamBerry/darkstar-project)
- [grateful-data.com](https://grateful-data.com/)
- [Cleveland and McGill (1984) Graphical Perception](https://faculty.washington.edu/aragon/classes/hcde511/s12/readings/cleveland84.pdf)
- [Useful Data Tips Visual Encoding Hierarchy](https://usefuldatatips.com/tips/visualization/visual-encoding-hierarchy)
- [Useful Data Tips Lie Factor](https://usefuldatatips.com/tips/visualization/lie-factor)
- [Design Atlas Data-Ink Ratio](https://www.designatlas.org/en/disciplines/information-design/data-ink-ratio/)
- [Tufte The Visual Display of Quantitative Information](https://www.edwardtufte.com/book/the-visual-display-of-quantitative-information/)
- [Javed, McDonnel and Elmqvist (2010) Graphical Perception of Multiple Time Series](https://pubmed.ncbi.nlm.nih.gov/20975129/)
- [Franconeri et al. (2021) The Science of Visual Data Communication](https://europepmc.org/article/MED/34907835)
- [Plotset Legends and Direct Labels](https://plotset.com/blog/legends-direct-labels-beat-keys)
- [Wilkinson Grammar of Graphics handbook chapter](https://link.springer.com/content/pdf/10.1007/978-3-642-21551-3_13)
- [Wilkinson The Grammar of Graphics](https://link.springer.com/book/10.1007/0-387-28695-0)
- [Amar, Eagan and Stasko (2005) Low-Level Components of Analytic Activity](https://faculty.cc.gatech.edu/~stasko/papers/infovis05.pdf)
- [Segel and Heer (2010) Narrative Visualization](https://vis.stanford.edu/files/2010-Narrative-InfoVis.pdf)
- [Shao et al. (2024) Narrative Player and Data Stories](https://arxiv.org/abs/2402.12634)
- [Hoffswell et al. (2020) Techniques for Flexible Responsive Visualization](https://idl.cs.washington.edu/files/2020-ResponsiveVis-CHI.pdf)
- [Kim et al. (2021) Design Patterns and Trade-Offs in Responsive Visualization](https://arxiv.org/abs/2104.07724)
- [Blascheck et al. Glanceable Visualization](https://hal.science/hal-03524091)
- [Horak et al. (2018) David and Goliath](https://www.cs.au.dk/~elm/pdf/david-goliath.pdf)
- [Google Accessibility Help Touch Target Size](https://support.google.com/accessibility/android/answer/7101858?hl=en)
- [NZ Government Touch and Pointer Target Sizing](https://govtnz.github.io/web-a11y-guidance/ka/accessible-ux-best-practices/mobile-apps/mobile-app-a11y-by-feature-type/touch-and-pointer-target-sizing.html)
- [Internet Archive Grateful Dead 1977-05-08 soundboard](https://archive.org/details/gd1977-05-08.sbd.cantor.sacks.266.shnf)
- [Internet Archive Grateful Dead 1977-05-08 matrix](https://archive.org/details/gd1977-05-08.137571.mtx-2aud.dusborne.flac24)
- [Grateful Sets Uncle John's Reprise](https://www.gratefulsets.net/song/UJBReprise/)
- [dead.show Dark Star](https://dead.show/songs/dark-star/)
- [setlist.fm Grateful Dead Dark Star](https://www.setlist.fm/song/grateful-dead/dark-star-33d7e4b5.html)
- [Fellegi and Sunter (1969) A Theory for Record Linkage](https://thodrek.github.io/CS839_spring18/papers/Fellegi69.pdf)
- [Gorstein Truckin' Through Time](https://www.noahgorstein.com/blog/truckin-through-time)
- [Grateful Dead-iverse](https://grateful.deadiverse.com/)
- [Grateful Dead-iverse Contributing Guide](https://github.com/circlecube/grateful-dead-iverse/blob/main/CONTRIBUTING.md)
- [Conair94 Grateful Dead Setlist Dynamics](https://github.com/Conair94/Grateful-Dead-Setlist-Dynamics)
- [Conair94 Implementation Status](https://github.com/Conair94/Grateful-Dead-Setlist-Dynamics/blob/main/research/IMPLEMENTATION_STATUS.md)
- [docxology Grateful Data Compendium](https://github.com/docxology/grateful_data)
- [Deadlists](https://deadlists.com/)

## Related

- [Research workflow](../README.md)
- [Research item template](../_template.md)
- [Visualization-related research example](../completed/2026-03-05-swarm-pca-genetic-reinforcement-learning.md)

---

## Research Skill Output

*(Full output from running the research skill, retained verbatim in the completed item. §§0-5 are the investigation; §6 seeds the Findings section below.)*

### §0 Initialise

```text
question: Which evidence-supported visualization encodings, narrative techniques and mobile adaptations best support accurate, low-cognitive-load exploration of Grateful Dead setlist data, and what data preconditions and documented project failures belong in a design checklist?
scope: perceptual ranking, graphical integrity, labeling, Grammar of Graphics, analytic tasks, narrative structure, mobile adaptation, instance-versus-appearance counting, entity resolution, three named project post-mortems
constraints: primary empirical sources first; verified failures separated from unconfirmed reports; output is a checklist and decision partition, not code
output_format: knowledge
```

Working hypothesis: the named project post-mortems are thin, so the checklist rests mostly on general visualization literature rather than on Grateful Dead specific failure evidence. [assumption; source: https://github.com/MichaelAdamBerry/darkstar-project] The justification is that the one named project with a public README documents challenges in a few lines.

Working hypothesis: a performance instance of a song and a show appearance of a song need separate counters, because a sandwich lists the same title twice within one show. [assumption; source: https://archive.org/details/gd1977-05-08.sbd.cantor.sacks.266.shnf] The justification is that the Internet Archive track listing for the 1977-05-08 show names the same song at two positions.

### §1 Question Decomposition

```text
A. Encoding accuracy (Q1, Q2, Q3, Q4)
   A1. What ordering of elementary perceptual tasks did Cleveland and McGill report?
   A2. How are the data-ink ratio and the lie factor defined?
   A3. What measured evidence supports small multiples, and what supports direct labels?
   A4. Which components does the Grammar of Graphics specify?
B. Tasks and partition (Q5, Q6)
   B1. Which ten tasks do Amar, Eagan and Stasko list?
   B2. Which encoding fits each of five data-question types?
C. Narrative (Q7, Q8)
   C1. How do the three Segel and Heer structures differ?
   C2. What did Shao et al. measure about storytelling elements?
D. Mobile (Q9)
   D1. What do responsive-design corpora, glanceability work and touch-target guidance say?
E. Data (Q10, Q11)
   E1. How should instances and appearances be counted?
   E2. How do deterministic and fuzzy matching reconcile source variants?
F. Projects and checklist (Q12, Q13)
   F1. Which failures are documented for the three named projects?
   F2. What checklist follows, and what is unsupported?
```

### §2 Investigation

**A1. Perceptual ranking (Q1)**

```text
prediction: position on a common scale ranks most accurate; area and colour saturation rank least accurate
refuter: Cleveland and McGill's own experiments show angle or length matching position
held: yes
```

Cleveland and McGill (1984) report two experiments in which subjects judged what percentage one value was of a larger value on bar charts and pie charts, and position judgments were more accurate than length and angle judgments. [fact; source: https://faculty.washington.edu/aragon/classes/hcde511/s12/readings/cleveland84.pdf]

Their paper reports that judgment error grew as the distance between compared elements along the axis perpendicular to the common scale increased, so position on a common scale degrades when compared items sit far apart. [fact; source: https://faculty.washington.edu/aragon/classes/hcde511/s12/readings/cleveland84.pdf]

The full ordering (position on a common scale, position on non-aligned scales, length with direction and angle, area, volume with curvature, shading with colour saturation) is described by a secondary summary as their 1984 ranking. [inference; source: https://usefuldatatips.com/tips/visualization/visual-encoding-hierarchy] The two experiments tested only position, length and angle, so the lower ranks (area, volume, curvature, shading) rest on the authors' theory and conjecture rather than on those experiments. [inference; source: https://faculty.washington.edu/aragon/classes/hcde511/s12/readings/cleveland84.pdf]

Access note: scanned primary Portable Document Format (PDF) file yielded little extractable text; full ranking list confirmed only through the secondary summary.

**A2. Graphical integrity (Q2)**

```text
prediction: the lie factor is a ratio of effect sizes; the data-ink ratio is data ink over total ink
refuter: Tufte defines either measure differently
held: yes
```

The lie factor is the size of the effect shown in the graphic divided by the size of the effect in the data, with values near 1 meaning proportional marks. [inference; source: https://usefuldatatips.com/tips/visualization/lie-factor]

The data-ink ratio is the ink that shows data divided by all the ink used, and Tufte called decoration that does not inform chartjunk. [inference; source: https://www.designatlas.org/en/disciplines/information-design/data-ink-ratio/]

Access note: Tufte's book (https://www.edwardtufte.com/book/the-visual-display-of-quantitative-information/) not read directly; both definitions therefore labeled inference from secondary summaries.

A truncated bar baseline produces a lie factor far above 1 in a worked example (a 10 percent data change drawn as a 200 percent bar change), which implies that setlist bar charts of song counts should start at zero. [inference; source: https://usefuldatatips.com/tips/visualization/lie-factor]

**A3. Small multiples and direct labels (Q3)**

```text
prediction: small multiples help when series overlap heavily; direct-label evidence is mostly practitioner advice
refuter: a controlled study shows direct labels reduce errors or time
held: yes for small multiples; the direct-label controlled study was not found
```

Small multiples (a row or grid of same-scale panels, one per series) were generally more efficient than shared-space line charts for comparisons across time series with a large visual span, while standard line graphs were typically more efficient over smaller visual spans where overlap and clutter are reduced. [fact; source: https://pubmed.ncbi.nlm.nih.gov/20975129/]

A research review of visual data communication states that effective graphics avoid taxing working memory, guide attention, and respect familiar conventions. [fact; source: https://europepmc.org/article/MED/34907835]

Direct labeling means writing a category name next to its mark instead of in a separate legend, and practitioner guidance recommends it for few series. [inference; source: https://plotset.com/blog/legends-direct-labels-beat-keys]

Failed search: the query "direct labeling versus legend split attention visualization experiment legend lookup time comprehension" returned practitioner blogs and no controlled experiment, so the direct-label benefit is unverified at primary-source level. [assumption; source: https://plotset.com/blog/legends-direct-labels-beat-keys] The justification is that the guidance is consistent with the working-memory principle above, which gives only general support. [assumption; source: https://europepmc.org/article/MED/34907835]

**A4. Grammar of Graphics (Q4)**

```text
prediction: a layered specification from data to display
refuter: the book describes a non-layered scheme
held: yes
```

Wilkinson's Grammar of Graphics, as summarised in a Springer handbook chapter, has seven orthogonal components: variables, algebra, scales, statistics, geometry, coordinates and aesthetics. [fact; source: https://link.springer.com/content/pdf/10.1007/978-3-642-21551-3_13]

In that account the first component maps data to a set of variables, the next three transform it, geometry maps it to a graph, coordinates embed the graph in a space, and aesthetics map it to a visible display. [fact; source: https://link.springer.com/content/pdf/10.1007/978-3-642-21551-3_13] The book is catalogued at https://link.springer.com/book/10.1007/0-387-28695-0 and was not read directly.

**B1. Ten analytic tasks (Q5)**

```text
prediction: ten tasks including retrieve value, filter, sort, find extremum
refuter: the paper lists a different count
held: yes
```

Amar, Eagan and Stasko (2005) list ten low-level tasks: Retrieve Value, Filter, Compute Derived Value, Find Extremum, Sort, Determine Range, Characterize Distribution, Find Anomalies, Cluster and Correlate. [fact; source: https://faculty.cc.gatech.edu/~stasko/papers/infovis05.pdf]

Their corpus implied meta-tasks such as discovering the breadth of coverage of a data set by combining Find Extremum with Compute Derived Value counts and Determine Range. [fact; source: https://faculty.cc.gatech.edu/~stasko/papers/infovis05.pdf]

Mapping to setlists is an inference: "how often was this song played" is Compute Derived Value, "most played song" is Find Extremum, "songs played in 1977" is Filter, "gap between performances" is Determine Range, and "which songs travel together" is Correlate. [inference; source: https://faculty.cc.gatech.edu/~stasko/papers/infovis05.pdf]

**B2. Decision partition (Q6)**

```text
prediction: bars or dots for magnitude, lines for trends, bars for part-to-whole with caution, strip or histogram for distributions, matrix or small multiples for coverage
refuter: sources rank a different encoding first for a category
held: partly: no source maps these five categories to encodings directly, so the partition is derived
```

The partition in §6 Synthesis is derived from the Cleveland and McGill ordering, the Javed et al. result and the Amar et al. tasks, and no cited source states it directly. [inference; source: https://faculty.washington.edu/aragon/classes/hcde511/s12/readings/cleveland84.pdf; https://pubmed.ncbi.nlm.nih.gov/20975129/; https://faculty.cc.gatech.edu/~stasko/papers/infovis05.pdf]

**C1. Narrative structures (Q7)**

```text
prediction: Martini Glass is author-first then reader-driven; Interactive Slideshow interleaves; Drill-Down is theme then choice
refuter: Segel and Heer define them otherwise
held: yes
```

Martini Glass begins with an author-driven path and then opens to reader-driven exploration once the intended narrative is complete. [fact; source: https://vis.stanford.edu/files/2010-Narrative-InfoVis.pdf]

Interactive Slideshow follows a slideshow format but allows interaction inside each slide before the reader moves on. [fact; source: https://vis.stanford.edu/files/2010-Narrative-InfoVis.pdf]

Drill-Down Story presents a general theme and lets the reader choose particular instances to reveal details, which puts more emphasis on reader-driven exploration. [fact; source: https://vis.stanford.edu/files/2010-Narrative-InfoVis.pdf]

The same paper names seven genres: magazine style, annotated chart, partitioned poster, flow chart, comic strip, slide show and video. [fact; source: https://vis.stanford.edu/files/2010-Narrative-InfoVis.pdf]

**C2. Titles, highlighting, annotation (Q8)**

```text
prediction: bundled storytelling elements raise accuracy, not necessarily speed, with some viewers finding them distracting
refuter: the study isolates single elements or finds no accuracy gain
held: yes
```

Shao et al. (2024) ran a within-subjects study with 103 participants comparing conventional visualisations with data stories that added coloured emphasis, textual annotations, annotated data points and an explanatory title. [fact; source: https://arxiv.org/abs/2402.12634]

Data stories improved the correct-response rate for comprehension questions with strong evidence, and improved accuracy across question types, including retrieval. [fact; source: https://arxiv.org/abs/2402.12634]

The study found no evidence of a speed gain across all question types combined, and the speed gain appeared only for single-insight comprehension questions. [fact; source: https://arxiv.org/abs/2402.12634]

In participant feedback, 26 participants found elements such as coloured emphasis helpful for pinpointing details and 16 found annotations distracting or unhelpful. [fact; source: https://arxiv.org/abs/2402.12634]

The elements were tested as a bundle with six visualisation pairs on climate data, so the study does not isolate the effect of a title, highlight or annotation alone and does not measure a clutter penalty directly. [inference; source: https://arxiv.org/abs/2402.12634] A clutter threshold for setlist charts is therefore unsupported by this source. [inference; source: https://arxiv.org/abs/2402.12634]

**D1. Mobile adaptation (Q9)**

```text
prediction: responsive practice mostly removes or simplifies elements, at a cost to the message
refuter: corpora show mostly additive adaptation
held: yes
```

Hoffswell et al. (2020), at the Conference on Human Factors in Computing Systems (CHI), analysed 231 responsive news visualizations and found removing elements from the portrait view (87, or 37.7 percent) much more common than adding elements (26, or 11.3 percent). [fact; source: https://idl.cs.washington.edu/files/2020-ResponsiveVis-CHI.pdf]

Kim et al. (2021) compared 378 pairs of large-screen and small-screen visualizations, identified 76 strategies and described a density-message trade-off where strategies that address graphical density often cause message loss, including loss of graphical perception. [fact; source: https://arxiv.org/abs/2104.07724]

Blascheck, Bentley, Choe, Horak and Isenberg define glanceability as how quickly and easily a visualization conveys information after one pays attention, and associate it with simplicity and understandability. [fact; source: https://hal.science/hal-03524091]

Android accessibility guidance recommends touch targets of at least 48 by 48 density-independent pixels (dp), about 9 millimetres, with 8 dp or more of separation. [fact; source: https://support.google.com/accessibility/android/answer/7101858?hl=en]

Horak et al.'s smartwatch and large-display framework addresses multi-device exploration rather than responsive single-device design, so it is background only for this item. [inference; source: https://www.cs.au.dk/~elm/pdf/david-goliath.pdf]

Failed search: the phrase "semantic generalization" attributed to Hoffswell and Horak did not appear in any retrieved snippet of the cited works, so the term is used here only as a plain description of replacing detailed marks with a simpler representation that keeps the message. [assumption; source: https://arxiv.org/abs/2104.07724]

Preserving the Q5 tasks on a phone therefore means keeping at least Retrieve Value, Filter and Find Extremum reachable through tap targets of 48 dp, and moving Characterize Distribution and Correlate to simplified or stacked views. [inference; source: https://faculty.cc.gatech.edu/~stasko/papers/infovis05.pdf; https://arxiv.org/abs/2104.07724; https://support.google.com/accessibility/android/answer/7101858?hl=en]

**E1. Performance instances versus show appearances (Q10)**

```text
prediction: a sandwich lists one song at two positions in one show, so instance counts exceed appearance counts
refuter: sources collapse sandwiches into one entry
held: yes for source listings; no published counting rule was found
```

A sandwich is a song split by another song, and the Internet Archive listing for the 1977-05-08 show names Saint Stephen, Not Fade Away, Saint Stephen in sequence. [fact; source: https://archive.org/details/gd1977-05-08.sbd.cantor.sacks.266.shnf]

A song-statistics site lists "Uncle John's reprise" as its own song with 11 plays, and one setlist there shows Uncle John's Band, Morning Dew, Uncle John's reprise and Playing reprise in one set, so a reprise is catalogued as a separate title. [fact; source: https://www.gratefulsets.net/song/UJBReprise/]

A per-song page on dead.show counts 276 known performances of Dark Star and tallies segues into and out of it separately, which implies that segues are counted per performance rather than per show. [inference; source: https://dead.show/songs/dark-star/]

The setlist.fm Dark Star page reports 2569 total plays by 210 artists. [fact; source: https://www.setlist.fm/song/grateful-dead/dark-star-33d7e4b5.html] A song page on that service therefore mixes Grateful Dead performances with tribute-band performances. [inference; source: https://www.setlist.fm/song/grateful-dead/dark-star-33d7e4b5.html]

Failed search: the query "Grateful Dead sandwich song split by another song counted twice setlist statistics" found no published rule for counting sandwiches, so the two-counter rule is a design inference. [inference; source: https://archive.org/details/gd1977-05-08.sbd.cantor.sacks.266.shnf]

**E2. Entity resolution (Q11)**

```text
prediction: deterministic normalisation resolves most variants and fuzzy matching with a review band handles the rest
refuter: documented projects resolve variants only by manual editing
held: partly: projects document variants and manual merge workflows, not tested fuzzy pipelines
```

Fellegi and Sunter (1969) frame record linkage as a decision between link, possible link and non-link, which supports a review band for uncertain matches. [fact; source: https://thodrek.github.io/CS839_spring18/papers/Fellegi69.pdf]

The CMU setlist pages used abbreviations and incomplete venue names, for example "HJK (11/6/87)", short for the Henry J. Kaiser Convention Center and "Long Beach (11/14/87)" for Long Beach Arena. [fact; source: https://www.noahgorstein.com/blog/truckin-through-time]

A local Large Language Model (LLM) parse of those pages stored HJK as two different venue rows and stored "Corinna" and "Corina" as separate songs, which shows that unaided LLM parsing does not guarantee canonical identities. [fact; source: https://www.noahgorstein.com/blog/truckin-through-time]

The Grateful Dead-iverse corpus ships duplicate-candidate reports for shows that share a date, often with different venue names, and merge keys that retire a duplicate in favour of a keeper. [fact; source: https://github.com/circlecube/grateful-dead-iverse/blob/main/CONTRIBUTING.md]

The Internet Archive holds more than one recording identifier for the same 1977-05-08 show, with the venue written as "Barton Hall - Cornell University" in one record and "Barton Hall" in another. [fact; source: https://archive.org/details/gd1977-05-08.sbd.cantor.sacks.266.shnf; https://archive.org/details/gd1977-05-08.137571.mtx-2aud.dusborne.flac24]

A setlist-dynamics project audit records a conflicting song position that remains unresolved, same-day shows that need stable identifiers, and 332 of 2,300 shows with no setlist rows. [fact; source: https://github.com/Conair94/Grateful-Dead-Setlist-Dynamics/blob/main/research/IMPLEMENTATION_STATUS.md]

Show counts differ across projects: Truckin' Through Time lists 484 concerts, Grateful Dead-iverse lists 2,529 shows, the setlist-dynamics project holds 2,300, and a compendium reports 3,341 ingested shows against a community estimate of about 2,318 canonical concerts. [fact; source: https://www.noahgorstein.com/blog/truckin-through-time; https://grateful.deadiverse.com/; https://github.com/Conair94/Grateful-Dead-Setlist-Dynamics; https://github.com/docxology/grateful_data]

A design that matches on normalised date and a venue alias table deterministically, and routes remaining pairs to a scored review band, applies the Fellegi-Sunter three-way decision to this domain. [inference; source: https://thodrek.github.io/CS839_spring18/papers/Fellegi69.pdf]

Uncertainty remains for Deadlists, which lists setlists by year and date with a key to symbols, because its schema was not parsed here. [assumption; source: https://deadlists.com/] The justification is that only its home page was retrieved. [assumption; source: https://deadlists.com/]

**F1. Named project post-mortems (Q12)**

```text
prediction: only the Darkstar README documents design failures; legend and annotation failures are undocumented
refuter: any of the three projects documents legend-induced split attention or over-annotation
held: yes
```

The Darkstar Project README lists, as things it would do differently, layering one SVG over another so that scaling to screen sizes wasted time, and a mobile design that changed significantly after collaborator feedback, leaving Cascading Style Sheets (CSS) ordered for an older model. [fact; source: https://github.com/MichaelAdamBerry/darkstar-project]

The same README reports that a design contact suggested the radial bar chart is considered by many to represent data inaccurately, and that adding per-show interactivity could cause performance problems because the data would grow. [fact; source: https://github.com/MichaelAdamBerry/darkstar-project]

The Darkstar README says its data came from the setlist.fm Application Programming Interface (API). [fact; source: https://github.com/MichaelAdamBerry/darkstar-project]

Truckin' Through Time documents venue and title inconsistency failures (above) and concludes that automated tools need manual verification for critical data. [fact; source: https://www.noahgorstein.com/blog/truckin-through-time]

Grateful Dead-iverse documents duplicate shows and songs (for example good-lovin versus good-lovin-2) through reports and merge keys. [fact; source: https://github.com/circlecube/grateful-dead-iverse/blob/main/CONTRIBUTING.md]

No retrieved page for any of the three projects documents legend-induced split attention or over-annotation, and none documents sandwich-counting errors, so those three failure modes are unconfirmed reports from the issue rather than verified project failures. [inference; source: https://github.com/MichaelAdamBerry/darkstar-project; https://www.noahgorstein.com/blog/truckin-through-time; https://github.com/circlecube/grateful-dead-iverse/blob/main/CONTRIBUTING.md]

Access note: https://grateful-data.com/ failed Domain Name System (DNS) lookup from this runtime; README used as the evidence.

**F2. Checklist (Q13)**

The checklist appears in §6 Synthesis and Findings, with each row marked as source-supported or as design inference.

### §3 Reasoning

1. Cleveland and McGill's experiments favour position over length and angle. [fact; source: https://faculty.washington.edu/aragon/classes/hcde511/s12/readings/cleveland84.pdf]
2. The full six-tier ordering, including area and colour saturation, is reported only through a secondary summary. [inference; source: https://usefuldatatips.com/tips/visualization/visual-encoding-hierarchy]
3. Small multiples help with wide visual spans and shared-space lines help with narrow spans, so the choice depends on how many setlist series overlap. [fact; source: https://pubmed.ncbi.nlm.nih.gov/20975129/]
4. The five-way decision partition is derived from three sources, and no source states it. [inference; source: https://faculty.cc.gatech.edu/~stasko/papers/infovis05.pdf]
5. Storytelling elements raised accuracy in one bundled study, and a minority found annotation distracting. [fact; source: https://arxiv.org/abs/2402.12634]
6. Mobile practice removes elements more often than it adds them (37.7 versus 11.3 percent in news visualizations), and the stated cost is message loss. [fact; source: https://idl.cs.washington.edu/files/2020-ResponsiveVis-CHI.pdf; https://arxiv.org/abs/2104.07724]
7. Counting a song once per show and once per performance gives different totals whenever a sandwich occurs. [inference; source: https://archive.org/details/gd1977-05-08.sbd.cantor.sacks.266.shnf]
8. Source disagreement on show counts, venue strings and titles is documented, so the entity-resolution layer is a precondition rather than an optional step. [inference; source: https://www.noahgorstein.com/blog/truckin-through-time; https://github.com/circlecube/grateful-dead-iverse/blob/main/CONTRIBUTING.md]

### §4 Consistency Check

```text
contradiction_scan: resolved
note_1: Shao et al. found no overall speed gain while the narrative literature expects faster comprehension; kept as stated by the study
note_2: partition is derived, so confidence capped at medium
note_3: legend, over-annotation and sandwich failures unconfirmed; not promoted to verified failures
scope_guardrail: maintained
```

### §5 Depth and Breadth Expansion

Technical lens: because setlist.fm pages mix tribute acts with the band, a chart built from per-song play totals on that service would inflate counts unless filtered by artist. [inference; source: https://www.setlist.fm/song/grateful-dead/dark-star-33d7e4b5.html]

Historical lens: the Cleveland and McGill conclusions come from 1984 bar and pie experiments, so their transfer to touch screens is an extrapolation. [inference; source: https://faculty.washington.edu/aragon/classes/hcde511/s12/readings/cleveland84.pdf]

Behavioural lens: because 16 Shao et al. participants found annotations distracting, annotation density is better treated as a user-adjustable layer than as a fixed default. [inference; source: https://arxiv.org/abs/2402.12634]

Economic lens: hand-curated merge workflows such as the Grateful Dead-iverse merge keys cost maintainer time, which favours a deterministic alias table that is reviewed once. [inference; source: https://github.com/circlecube/grateful-dead-iverse/blob/main/CONTRIBUTING.md]

Accessibility lens: a government summary reports Apple guidance of 44 by 44 points and a Web Content Accessibility Guidelines (WCAG) minimum of 24 by 24 CSS pixels, which sit below the 48 dp Android recommendation. [inference; source: https://govtnz.github.io/web-a11y-guidance/ka/accessible-ux-best-practices/mobile-apps/mobile-app-a11y-by-feature-type/touch-and-pointer-target-sizing.html]

### §6 Synthesis

*(This section seeds the Findings below.)*

**Executive summary:**

The evidence supports, as a derived design default, position-based encodings from a zero baseline, small multiples where series span a wide visual range, an author-chosen opening followed by free exploration, and a mobile view that keeps only a few core tasks. [inference; source: https://faculty.washington.edu/aragon/classes/hcde511/s12/readings/cleveland84.pdf; https://pubmed.ncbi.nlm.nih.gov/20975129/; https://arxiv.org/abs/2104.07724; https://vis.stanford.edu/files/2010-Narrative-InfoVis.pdf]
The checklist derived from this evidence is a design inference, because no cited source maps encodings to setlist questions directly. [inference; source: https://faculty.cc.gatech.edu/~stasko/papers/infovis05.pdf]
Data preconditions matter as much as encoding: venue, date and title variants and sandwiched songs need an explicit resolution and counting layer. [inference; source: https://www.noahgorstein.com/blog/truckin-through-time; https://github.com/circlecube/grateful-dead-iverse/blob/main/CONTRIBUTING.md]
The legend, over-annotation and sandwich failures named in the question are unconfirmed in the three named projects. [inference; source: https://github.com/MichaelAdamBerry/darkstar-project]

**Key findings:** see the numbered list in Findings below (Key Findings 1 to 9 are mirrored unchanged).

1. Position on a common scale was judged more accurately than length or angle in Cleveland and McGill's two experiments. ([fact]; medium confidence; source: https://faculty.washington.edu/aragon/classes/hcde511/s12/readings/cleveland84.pdf) Counts and rankings of songs should therefore use aligned dots or bars as a design default. ([inference]; medium confidence; source: https://faculty.washington.edu/aragon/classes/hcde511/s12/readings/cleveland84.pdf)
2. Separate small-multiple panels were more efficient than shared-space line charts for series with a large visual span, while shared lines remained better for small spans, so the panel choice depends on series overlap. ([fact]; medium confidence; source: https://pubmed.ncbi.nlm.nih.gov/20975129/)
3. The mapping from five question types to encodings (magnitude, trend, part-to-whole, distribution, coverage) is derived from three sources and no source states it, so it is a reasoned design default. ([inference]; medium confidence; source: https://faculty.cc.gatech.edu/~stasko/papers/infovis05.pdf; https://pubmed.ncbi.nlm.nih.gov/20975129/)
4. Bundled storytelling elements raised accuracy across question types in a 103-participant study without an overall speed gain, and 26 participants found emphasis elements helpful while 16 found them distracting. ([fact]; medium confidence; source: https://arxiv.org/abs/2402.12634) Because the split is uneven but not one-sided, a headline annotation with optional extra annotation is a reasonable design default. ([inference]; medium confidence; source: https://arxiv.org/abs/2402.12634)
5. In 231 responsive news visualizations, portrait views removed elements more often (87, or 37.7 percent) than they added them (26, or 11.3 percent), and large-to-small adaptation trades density against message loss. ([fact]; medium confidence; source: https://idl.cs.washington.edu/files/2020-ResponsiveVis-CHI.pdf; https://arxiv.org/abs/2104.07724) A phone view should therefore keep few tasks and drop the rest deliberately. ([inference]; medium confidence; source: https://arxiv.org/abs/2104.07724)
6. A sandwich lists one song twice in one show, and no published counting rule was found, so reporting both instances and show appearances is a design inference. ([inference]; medium confidence; source: https://archive.org/details/gd1977-05-08.sbd.cantor.sacks.266.shnf)
7. Documented projects show venue, title and duplicate-show variants and rely on manual verification or merge workflows. ([fact]; medium confidence; source: https://www.noahgorstein.com/blog/truckin-through-time; https://github.com/circlecube/grateful-dead-iverse/blob/main/CONTRIBUTING.md) An alias and review layer is therefore a data precondition for any visualization built on them. ([inference]; medium confidence; source: https://www.noahgorstein.com/blog/truckin-through-time)
8. The Darkstar Project README records scaling problems with layered Scalable Vector Graphics (SVG), a late mobile redesign and doubts about its radial bar chart. ([fact]; medium confidence; source: https://github.com/MichaelAdamBerry/darkstar-project) Avoiding fixed-coordinate SVG and radial bars follows as a design default. ([inference]; medium confidence; source: https://github.com/MichaelAdamBerry/darkstar-project)
9. Segel and Heer describe Martini Glass, Interactive Slideshow and Drill-Down structures that differ in how much the author or the reader steers, and a setlist explorer that opens on one author-chosen show before free exploration is a design inference from the Martini Glass structure. ([inference]; medium confidence; source: https://vis.stanford.edu/files/2010-Narrative-InfoVis.pdf)

**Evidence map:** see the table in Findings below.

**Assumptions:**

Direct labels beat legends for few series in setlist charts. [assumption; source: https://plotset.com/blog/legends-direct-labels-beat-keys]
The justification is that only practitioner guidance was found and it is consistent with the working-memory principle in a research review. [assumption; source: https://europepmc.org/article/MED/34907835]
Findings from climate and news charts transfer to setlist charts. [assumption; source: https://arxiv.org/abs/2402.12634]
The justification is that no study of music-performance data was found, and the transfer rests on the shared task types. [assumption; source: https://faculty.cc.gatech.edu/~stasko/papers/infovis05.pdf]

**Analysis:**

Primary experiments carry the encoding and narrative claims, while the data-quality claims rest on project documentation, so the item weights the former more but treats both as medium confidence. [inference; source: https://faculty.washington.edu/aragon/classes/hcde511/s12/readings/cleveland84.pdf; https://github.com/circlecube/grateful-dead-iverse/blob/main/CONTRIBUTING.md]
A rival remedy for clutter is to drop annotation entirely, and Shao et al. do not test that against selective annotation. [inference; source: https://arxiv.org/abs/2402.12634]
The sceptic objection that 1984 experiments do not transfer to touch screens is recorded as unresolved. [inference; source: https://faculty.washington.edu/aragon/classes/hcde511/s12/readings/cleveland84.pdf]
The sceptic objection that the partition is unsourced is resolved by labelling it a design inference. [inference; source: https://faculty.cc.gatech.edu/~stasko/papers/infovis05.pdf]

**Risks, gaps, uncertainties:**

No controlled direct-label study, no sandwich counting rule and no documented legend or over-annotation failure were found in the named projects. [inference; source: https://plotset.com/blog/legends-direct-labels-beat-keys; https://github.com/MichaelAdamBerry/darkstar-project]
Tufte's and Cleveland's lower-rank claims are known only through secondary summaries. [inference; source: https://usefuldatatips.com/tips/visualization/visual-encoding-hierarchy]
The Deadlists schema was not parsed. [assumption; source: https://deadlists.com/]

**Open questions:** see Findings below.

**Design checklist (source-supported versus design inference):**

- Zero-baseline bars for counts (inference from lie factor). [inference; source: https://usefuldatatips.com/tips/visualization/lie-factor]
- Avoid radial bars (reported doubt in one project). [fact; source: https://github.com/MichaelAdamBerry/darkstar-project]
- Responsive layout instead of fixed-coordinate SVG (project report). [fact; source: https://github.com/MichaelAdamBerry/darkstar-project]
- Two counters, instances and show appearances (design inference). [inference; source: https://archive.org/details/gd1977-05-08.sbd.cantor.sacks.266.shnf]
- Venue, date and title alias tables with a review band (design inference from Fellegi and Sunter). [inference; source: https://thodrek.github.io/CS839_spring18/papers/Fellegi69.pdf]
- Filter out tribute-band plays on shared services. [inference; source: https://www.setlist.fm/song/grateful-dead/dark-star-33d7e4b5.html]
- One headline insight, optional extra annotation (design inference). [inference; source: https://arxiv.org/abs/2402.12634]
- Touch targets of at least 48 dp on phones. [fact; source: https://support.google.com/accessibility/android/answer/7101858?hl=en]
- Phone view keeps Retrieve Value, Filter and Find Extremum. [inference; source: https://faculty.cc.gatech.edu/~stasko/papers/infovis05.pdf]
- Mark shows with no setlist rows (332 of 2,300 in one audit). [fact; source: https://github.com/Conair94/Grateful-Dead-Setlist-Dynamics/blob/main/research/IMPLEMENTATION_STATUS.md]

### §7 Recursive Review

```text
review_result: pass
acronym_audit: passed
parity_check: passed
sceptic_objections: 2 (one resolved, one recorded in Risks)
confidence: medium
```

---

## Findings

*(Populated from §6 Synthesis above.)*

### Executive Summary

The evidence supports, as a derived design default, position-based encodings from a zero baseline, small multiples where series span a wide visual range, an author-chosen opening followed by free exploration, and a mobile view that keeps only a few core tasks. [inference; source: https://faculty.washington.edu/aragon/classes/hcde511/s12/readings/cleveland84.pdf; https://pubmed.ncbi.nlm.nih.gov/20975129/; https://arxiv.org/abs/2104.07724; https://vis.stanford.edu/files/2010-Narrative-InfoVis.pdf]
The checklist derived from this evidence is a design inference, because no cited source maps encodings to setlist questions directly. [inference; source: https://faculty.cc.gatech.edu/~stasko/papers/infovis05.pdf]
Data preconditions matter as much as encoding: venue, date and title variants and sandwiched songs need an explicit resolution and counting layer. [inference; source: https://www.noahgorstein.com/blog/truckin-through-time; https://github.com/circlecube/grateful-dead-iverse/blob/main/CONTRIBUTING.md]
The legend, over-annotation and sandwich failures named in the question are unconfirmed in the three named projects. [inference; source: https://github.com/MichaelAdamBerry/darkstar-project]

### Key Findings

1. Position on a common scale was judged more accurately than length or angle in Cleveland and McGill's two experiments. ([fact]; medium confidence; source: https://faculty.washington.edu/aragon/classes/hcde511/s12/readings/cleveland84.pdf) Counts and rankings of songs should therefore use aligned dots or bars as a design default. ([inference]; medium confidence; source: https://faculty.washington.edu/aragon/classes/hcde511/s12/readings/cleveland84.pdf)
2. Separate small-multiple panels were more efficient than shared-space line charts for series with a large visual span, while shared lines remained better for small spans, so the panel choice depends on series overlap. ([fact]; medium confidence; source: https://pubmed.ncbi.nlm.nih.gov/20975129/)
3. The mapping from five question types to encodings (magnitude, trend, part-to-whole, distribution, coverage) is derived from three sources and no source states it, so it is a reasoned design default. ([inference]; medium confidence; source: https://faculty.cc.gatech.edu/~stasko/papers/infovis05.pdf; https://pubmed.ncbi.nlm.nih.gov/20975129/)
4. Bundled storytelling elements raised accuracy across question types in a 103-participant study without an overall speed gain, and 26 participants found emphasis elements helpful while 16 found them distracting. ([fact]; medium confidence; source: https://arxiv.org/abs/2402.12634) Because the split is uneven but not one-sided, a headline annotation with optional extra annotation is a reasonable design default. ([inference]; medium confidence; source: https://arxiv.org/abs/2402.12634)
5. In 231 responsive news visualizations, portrait views removed elements more often (87, or 37.7 percent) than they added them (26, or 11.3 percent), and large-to-small adaptation trades density against message loss. ([fact]; medium confidence; source: https://idl.cs.washington.edu/files/2020-ResponsiveVis-CHI.pdf; https://arxiv.org/abs/2104.07724) A phone view should therefore keep few tasks and drop the rest deliberately. ([inference]; medium confidence; source: https://arxiv.org/abs/2104.07724)
6. A sandwich lists one song twice in one show, and no published counting rule was found, so reporting both instances and show appearances is a design inference. ([inference]; medium confidence; source: https://archive.org/details/gd1977-05-08.sbd.cantor.sacks.266.shnf)
7. Documented projects show venue, title and duplicate-show variants and rely on manual verification or merge workflows. ([fact]; medium confidence; source: https://www.noahgorstein.com/blog/truckin-through-time; https://github.com/circlecube/grateful-dead-iverse/blob/main/CONTRIBUTING.md) An alias and review layer is therefore a data precondition for any visualization built on them. ([inference]; medium confidence; source: https://www.noahgorstein.com/blog/truckin-through-time)
8. The Darkstar Project README records scaling problems with layered Scalable Vector Graphics (SVG), a late mobile redesign and doubts about its radial bar chart. ([fact]; medium confidence; source: https://github.com/MichaelAdamBerry/darkstar-project) Avoiding fixed-coordinate SVG and radial bars follows as a design default. ([inference]; medium confidence; source: https://github.com/MichaelAdamBerry/darkstar-project)
9. Segel and Heer describe Martini Glass, Interactive Slideshow and Drill-Down structures that differ in how much the author or the reader steers, and a setlist explorer that opens on one author-chosen show before free exploration is a design inference from the Martini Glass structure. ([inference]; medium confidence; source: https://vis.stanford.edu/files/2010-Narrative-InfoVis.pdf)

### Evidence Map

| Claim | Source | Confidence | Notes |
|---|---|---|---|
| [fact] Position beat length and angle | https://faculty.washington.edu/aragon/classes/hcde511/s12/readings/cleveland84.pdf | medium | Lower ranks only via secondary summary |
| [fact] Small multiples suit large visual spans | https://pubmed.ncbi.nlm.nih.gov/20975129/ | medium | Line graphs better for small spans |
| [inference] Five-way encoding partition | https://faculty.cc.gatech.edu/~stasko/papers/infovis05.pdf; https://pubmed.ncbi.nlm.nih.gov/20975129/ | medium | Derived, not stated by any source |
| [fact] Bundled storytelling raised accuracy | https://arxiv.org/abs/2402.12634 | medium | Elements not isolated |
| [fact] Mobile adaptation removes more than it adds | https://idl.cs.washington.edu/files/2020-ResponsiveVis-CHI.pdf; https://arxiv.org/abs/2104.07724 | medium | News visualizations |
| [inference] Two counters for sandwiches | https://archive.org/details/gd1977-05-08.sbd.cantor.sacks.266.shnf | medium | No published rule found |
| [fact] Variants need alias and review layer | https://www.noahgorstein.com/blog/truckin-through-time; https://github.com/circlecube/grateful-dead-iverse/blob/main/CONTRIBUTING.md | medium | Project documentation |
| [inference] Martini Glass style opening for a setlist explorer | https://vis.stanford.edu/files/2010-Narrative-InfoVis.pdf | medium | Narrative structures not tested on setlists |
| [fact] Darkstar scaling and radial chart issues | https://github.com/MichaelAdamBerry/darkstar-project | medium | Single README |

### Assumptions

Direct labels beat legends for few series in setlist charts. [assumption; source: https://plotset.com/blog/legends-direct-labels-beat-keys]
The justification is that only practitioner guidance was found and it is consistent with the working-memory principle in a research review. [assumption; source: https://europepmc.org/article/MED/34907835]
Findings from climate and news charts transfer to setlist charts. [assumption; source: https://arxiv.org/abs/2402.12634]
The justification is that no study of music-performance data was found, and the transfer rests on the shared task types. [assumption; source: https://faculty.cc.gatech.edu/~stasko/papers/infovis05.pdf]

### Analysis

Primary experiments carry the encoding and narrative claims, while the data-quality claims rest on project documentation, so the item weights the former more but treats both as medium confidence. [inference; source: https://faculty.washington.edu/aragon/classes/hcde511/s12/readings/cleveland84.pdf; https://github.com/circlecube/grateful-dead-iverse/blob/main/CONTRIBUTING.md]
A rival remedy for clutter is to drop annotation entirely, and Shao et al. do not test that against selective annotation. [inference; source: https://arxiv.org/abs/2402.12634]
The sceptic objection that 1984 experiments do not transfer to touch screens is recorded as unresolved. [inference; source: https://faculty.washington.edu/aragon/classes/hcde511/s12/readings/cleveland84.pdf]
The sceptic objection that the partition is unsourced is resolved by labelling it a design inference. [inference; source: https://faculty.cc.gatech.edu/~stasko/papers/infovis05.pdf]

### Risks, Gaps, and Uncertainties

No controlled direct-label study, no sandwich counting rule and no documented legend or over-annotation failure were found in the named projects. [inference; source: https://plotset.com/blog/legends-direct-labels-beat-keys; https://github.com/MichaelAdamBerry/darkstar-project]
Tufte's and Cleveland's lower-rank claims are known only through secondary summaries. [inference; source: https://usefuldatatips.com/tips/visualization/visual-encoding-hierarchy]
The Deadlists schema was not parsed. [assumption; source: https://deadlists.com/]

### Open Questions

- Do legend or over-annotation failures appear in Grateful Dead visualization projects?
- Is there a published sandwich-counting rule?
- What is the measured effect size of direct labels versus legends?

Design checklist (source-supported versus design inference):

- Zero-baseline bars for counts (inference from lie factor). [inference; source: https://usefuldatatips.com/tips/visualization/lie-factor]
- Avoid radial bars (reported doubt in one project). [fact; source: https://github.com/MichaelAdamBerry/darkstar-project]
- Responsive layout instead of fixed-coordinate SVG (project report). [fact; source: https://github.com/MichaelAdamBerry/darkstar-project]
- Two counters, instances and show appearances (design inference). [inference; source: https://archive.org/details/gd1977-05-08.sbd.cantor.sacks.266.shnf]
- Venue, date and title alias tables with a review band (design inference from Fellegi and Sunter). [inference; source: https://thodrek.github.io/CS839_spring18/papers/Fellegi69.pdf]
- Filter out tribute-band plays on shared services. [inference; source: https://www.setlist.fm/song/grateful-dead/dark-star-33d7e4b5.html]
- One headline insight, optional extra annotation (design inference). [inference; source: https://arxiv.org/abs/2402.12634]
- Touch targets of at least 48 dp on phones. [fact; source: https://support.google.com/accessibility/android/answer/7101858?hl=en]
- Phone view keeps Retrieve Value, Filter and Find Extremum. [inference; source: https://faculty.cc.gatech.edu/~stasko/papers/infovis05.pdf]
- Mark shows with no setlist rows (332 of 2,300 in one audit). [fact; source: https://github.com/Conair94/Grateful-Dead-Setlist-Dynamics/blob/main/research/IMPLEMENTATION_STATUS.md]

---

## Output

- Type: knowledge
- Description: Evidence-graded decision partition and desktop and mobile design checklist for Grateful Dead setlist visualization. [inference; source: https://faculty.washington.edu/aragon/classes/hcde511/s12/readings/cleveland84.pdf]
- Links: https://faculty.washington.edu/aragon/classes/hcde511/s12/readings/cleveland84.pdf; https://vis.stanford.edu/files/2010-Narrative-InfoVis.pdf; https://github.com/circlecube/grateful-dead-iverse/blob/main/CONTRIBUTING.md

