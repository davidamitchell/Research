---
title: "Scrobbling YouTube Music from its listening history to Last.fm: accuracy and existing tools"
added: 2026-12-29T08:17:19+00:00
status: backlog  # backlog | in-progress | reviewing | completed
priority: medium  # low | medium | high
blocks: []  # slugs (filename without .md) of backlog items that cannot start until this one is complete
depends_on: []  # slugs of items that must be in Research/completed/ before this one can be picked
themes: [tools-infrastructure, software-engineering]
tags: [youtube-music, last-fm, scrobbling, self-hosting]
started: ~
completed: ~
output: []  # skill | tool | agent | knowledge | backlog-item
cites: []          # slugs of items this item directly depends on or quotes
related: []        # slugs of thematically connected items
superseded_by: ~   # slug of a later item that overrides this one (null if not superseded)
supersedes: ~      # slug of an older item this one replaces (null if not applicable)
item_type: primary # primary | synthesis
confidence: medium # high | medium | low
gaps: []           # open questions this item could not answer (1–5 short strings, set at §6 Synthesis)
versions: []       # entries: {version: "1.0", sha: "<commit-hash>", changed: YYYY-MM-DD, progress: "<path>", summary: "<one-line>"}
---

# Scrobbling YouTube Music from its listening history to Last.fm: accuracy and existing tools

## Research Question

How accurately can new plays be worked out from repeated readings of a YouTube Music account's listening history, which gives no play times, so that they can be sent to Last.fm by self-hosted software without a third party holding the Google session? And does an existing tool already do it well enough that nothing new needs building?

An answer names what the history does and does not reveal about repeats, skips, order and delay, and gives a verdict on each existing tool against those facts.

## Scope

**In scope:**
- What the history records for new plays, repeats, skips and plays from different kinds of device
- Whether "the smallest set of plays at the top that explains the change" finds the right plays
- Existing self-hosted tools, judged from their source code
- Scrobbling on each device instead of from the history

**Out of scope:**
- Writing any scrobbling software
- Hosted services that hold the user's Google session
- Importing past listening

**Constraints:** YouTube Music publishes no history interface, so its behaviour is known only from observation. Sources are tool source code, maintainers' reports and a device test by the account owner.

## Context

Last.fm has no built-in link to YouTube Music. The answer decides whether to run an existing tool or design a new one.

## Approach

1. What does the history record?
   1a. Does a repeat add an entry, or move the existing one to the top?
   1b. Does a skipped track get an entry?
   1c. How soon, and in what order, do plays from a phone, a television and a computer appear? (needs the device test)
2. Does the smallest-set rule give the right plays under each behaviour in 1?
3. What does each existing tool do in the same cases?
4. Which jobs would still need new software? (depends on 1 to 3)

## Sources

- [x] [payaniga skribidi-scrobbler source](https://github.com/payaniga/skribidi-scrobbler/blob/main/scrobble.py) — read in full at commit 56e4eac
- [x] [FoxxMD multi-scrobbler YouTube Music source](https://github.com/FoxxMD/multi-scrobbler/blob/master/src/backend/sources/YTMusicSource.ts) — read at commit 15d22bc and compared with release 0.21.7
- [x] [FoxxMD multi-scrobbler YouTube Music documentation](https://multi-scrobbler.netlify.app/configuration/sources/youtube-music) — authentication and inferred progress
- [x] [FoxxMD multi-scrobbler issue 156](https://github.com/FoxxMD/multi-scrobbler/issues/156) — maintainer's and users' observations of the history (read as a machine summary, not verbatim)
- [x] [o1xhack Scrobble Bridge](https://github.com/o1xhack/Scrobble-Bridge) — README, deployment notes and comparison code at commit 76220ed
- [x] [adaliea ytmusic-scrobller](https://github.com/adaliea/ytmusic-scrobller) — README and most of the service code at commit 1650e74
- [x] [luisignaciocc ytmusic-scrobbler-web](https://github.com/luisignaciocc/ytmusic-scrobbler-web) — history comparison code and tests at commit fbee5bf
- [x] [sigma67 ytmusicapi](https://github.com/sigma67/ytmusicapi) — history call at commit 7ae8f3f
- [x] [Last.fm Scrobbling 2.0 Documentation](https://www.last.fm/api/scrobbling) — when a play counts
- [x] [Pano Scrobbler](https://kawaiidango.github.io/pano-scrobbler/) — supported platforms

---

## Research Skill Output

<!-- Full output from running the research skill — retained verbatim in the completed item. §§0–5 are the investigation; §6 seeds the Findings section below. -->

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
