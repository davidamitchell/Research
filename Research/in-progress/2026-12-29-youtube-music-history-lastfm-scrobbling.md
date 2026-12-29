---
title: "Scrobbling YouTube Music from its listening history to Last.fm: accuracy and existing tools"
added: 2026-12-29T08:17:19+00:00
status: in-progress
priority: medium  # low | medium | high
blocks: []  # slugs (filename without .md) of backlog items that cannot start until this one is complete
depends_on: []  # slugs of items that must be in Research/completed/ before this one can be picked
themes: [tools-infrastructure, software-engineering]
tags: [youtube-music, last-fm, scrobbling, self-hosting]
started: 2026-12-29T08:23:52+00:00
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
- A specification for a simple scrobbler of our own (added 2026-12-29)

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
5. What must a simple scrobbler of our own do, stated so that each behaviour can be checked? (added 2026-12-29, when the owner chose to specify one rather than trial multi-scrobbler; the device test in 1c settles its open points)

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

### §0 Initialise

- Question, scope and constraints as above. Output: knowledge.
- Status on 2026-12-29: sub-questions 1a, 1b, 2 and 3 have evidence from source code and maintainers. 1c is open until the device test is run, so 4 is provisional. Sections 6 and 7 and the Findings are not written yet.

### §1 Question Decomposition

- As numbered in Approach.

### §2 Investigation

**1a and 1b. What the history records**

- [fact] The history gives a label such as "Today" or "Yesterday" for each entry and no play time. Source: https://github.com/sigma67/ytmusicapi
- [fact] multi-scrobbler's FAQ says that when a track is played twice with other music between, YouTube Music will "sometimes" remove the earlier entry and add it again at the top. Source: https://github.com/FoxxMD/multi-scrobbler
- [fact] A user reported that playing one song several times in a row left one entry. Source: https://github.com/FoxxMD/multi-scrobbler/issues/156
- [fact] multi-scrobbler's documentation says a track is added "as soon as it starts, however briefly it plays". Source: https://multi-scrobbler.netlify.app/configuration/sources/youtube-music
- [fact] ytmusic-scrobbler-web records that in December 2026 some responses left out a block of up to about 10 songs, which came back later. Source: https://github.com/luisignaciocc/ytmusic-scrobbler-web
- [fact] Last.fm counts a play when the track is longer than 30 seconds and was played for half its length or 4 minutes. Source: https://www.last.fm/api/scrobbling

**1c. Devices, delay and order**

- No documented figure was found for how long a play takes to appear, for any device. Open.

**2. The smallest-set rule**

Checked with a throwaway simulation of the rule, on made-up histories in which a repeat moves the entry to the top.

| Change between two readings | Rule's answer |
|---|---|
| One new track, one older track repeated, or both | Correct |
| The track already at the top is repeated | Nothing found; the list does not change |
| The second track, then the first again | Nothing found; the list returns to its old order |
| A block left out of the response | No match, so the reading is held |
| The newest five missing, that list saved, then the five return | Five false plays |

- [fact] In 1,500 simulated readings for each of nine mixes, it never counted too many. It found about 99.6% of plays when 1 in 20 was a repeat and about 96% when half were.
- [inference] The rule is sound for repeats with other music between. No rule can recover an immediate repeat, because the history does not change.
- [inference] A held reading must not replace the saved order, or the tracks that return are counted again.
- [inference] The rule finds entries, not listens. A reading every five minutes cannot tell a skipped track from a played one.
- [assumption] Repeats move the entry to the top. The device test checks this.

**3. Existing tools**

- skribidi-scrobbler: [fact] it looks for the last saved top three tracks as an unbroken run. If the run is not found it sends all 50. [inference] Repeating any one of those three breaks the run when the repeat moves the entry.
- multi-scrobbler: [fact] run against made-up histories, its comparison code found a new track and a repeated older track. It missed an immediate repeat. It found only the new track when a repeat and a new track arrived together, and dropped both plays when two repeats arrived together. It compares the top 20 only, and reads every 10 to 30 seconds by default, which makes those joint cases rare. [fact] On starting, it uses the current list as its reference, so plays made while it was off are not sent. [fact] It queues failed scrobbles, notifies on polling errors and authorises Last.fm with a session key. [fact] The option that leaves out skipped tracks (`inferProgress`) was added on 2026-12-16, after release 0.21.7 of 2026-12-10. That release drops skipped tracks only when several appear in one reading, and always sends the newest.
- Scrobble Bridge: [fact] it has a silent first run, ordered comparison, a hold on weak matches, an SQLite queue, browser authorisation for Last.fm and a warning when the YouTube sign-in expires. Its container version is marked experimental and not runtime-tested. It reads every 10 minutes by default and 5 at the fastest. No check for skipped tracks was found in the code searched.
- ytmusic-scrobller (adaliea): [fact] a container with SQLite, a five-minute reading, a silent first run, a retry queue and a Last.fm session key. It keeps 50 tracks. If its saved position is not found it sends nothing and saves the new position. A failed history read is only logged. No licence file.
- Pano Scrobbler: [fact] scrobbles on the device, for Android, Android TV, Windows and Linux, so no Google session is needed. iPhone and Apple TV are not listed.

### §3 Reasoning

- [inference] Most of a new design would repeat what these tools already do. The parts no tool can supply (immediate repeats, exact times) are missing from the history itself.
- [inference] Skips are the largest accuracy question left, and only frequent reading helps with them.

### §4 Consistency Check

- Tools disagree on repeats: one says the entry "sometimes" moves, while others are built to allow the same track twice in the list. The device test settles it for one account.

### §5 Depth and Breadth Expansion

- Not started.

### §6 Synthesis

- Not started; waits for the device test.

### §7 Recursive Review

- Not started.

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
