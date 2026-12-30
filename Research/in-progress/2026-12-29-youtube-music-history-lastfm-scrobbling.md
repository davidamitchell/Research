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

**Constraints:** YouTube Music publishes no history interface, so its behaviour is known only from observation. Sources are tool source code, maintainers' reports and a device test on one account.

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
5. What must a simple scrobbler of our own do, stated so that each behaviour can be checked? (added 2026-12-29. A simple one is specified instead of trialling multi-scrobbler, because the job is small, and multi-scrobbler needs a pre-release build to leave out skips and misses plays made while it is off. The device test in 1c settles the open points)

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

---

## Specification (draft)

Status on 2026-12-29: draft. Nothing is to be built from it until the device test results are in and its open points are settled.

### Purpose

Each track played on a YouTube Music account, on any device, appears once on the matching Last.fm profile. The Google session stays on the machine that runs the program.

### Words used

- **Reading**: one fetch of the account's listening history, newest first. It lists tracks with a day label and no play times.
- **Entry**: one line of a reading. **Track**: what an entry points to, known by its YouTube video id.
- **Saved list**: the entries the program knows about, newest first, built from the readings it has accepted.
- **First seen**: the time of the reading in which an entry was found.
- **Play**: an entry judged to have been listened to. Last.fm's own rule is used: the track is longer than 30 seconds, and was played for half its length or 4 minutes, whichever comes first. That point is the track's **play mark**.
- **Gap**: any stretch in which at least one reading was missed, because the program was off, the reading failed or it was held.

### Open points the device test decides

Everything marked *open* below depends on these. They are not to be filled in by guessing.

| Open point | If the test shows | Then |
|---|---|---|
| A. How soon plays appear | Quickly, and with delays that differ by less than one reading interval | Skips can be judged by time (section 3) |
| | Late, or with uneven delays | Skips cannot be judged. Remove section 3 and send every new entry |
| | Never, for one device | This design cannot cover that device. It needs a scrobbler on the device itself |
| B. Where new plays appear | Always at the top, in the order played | Section 2 stands |
| | Anywhere else | Section 2 would miss those plays. Redesign it before building |
| C. A repeat after other music | The old entry moves to the top | Section 2 stands, with the "moves" form of 2.3 |
| | A second entry is added at the top | Section 2 stands, with the "adds" form of 2.3 |
| | Nothing changes | These repeats cannot be counted. Record it as a limit |
| D. The same track twice in a row | A second entry is added | It is counted |
| | Nothing changes | It cannot be counted. Record it as a limit |
| E. A track skipped after 5 seconds | It is in the history | Section 3 is needed |
| | It is not in the history | Section 3 stays. Longer skips may still be recorded, so test one of about a minute before removing anything |

One test shows what happened once. If A or C differs between devices or tries, treat it as the worse result.

### Behaviour

**1. Reading the history**

1.1 Read the history every 30 seconds. *Open: A.* The basis is Last.fm's 30-second minimum: a longer interval can hide a whole track that is long enough to count. If skips cannot be judged, every 5 minutes is enough.
   - Check: over ten minutes, about 20 readings are logged and no two overlap.

1.2 When a reading fails, keep the saved list and try again. If the server states a waiting time, wait at least that long. Otherwise double the wait after each failure, up to 5 minutes.
   - Check: with the history made to fail, the saved list is unchanged and the waits grow to 5 minutes and stay there.

1.3 An empty reading, or one that cannot be understood, is a failed reading.
   - Check: an empty reading after a full one sends nothing and leaves the saved list unchanged.

**2. Finding new entries**

2.1 On the first run, save the reading and send nothing.
   - Check: a first run against a history of 200 entries sends nothing.

2.2 After that, new entries are the fewest at the top of the reading that explain the change. An entry is *known* if its track is in the saved list. Taking the new entries off the top must leave a list that starts with a known entry, and whose known entries are in the same order as in the saved list. Saved entries may be missing from it.
   - Check: one new track, one older track repeated, and both together give exactly those tracks, oldest first.
   - Check: an unchanged reading gives nothing.

2.3 Then update the saved list:
   - Put the new entries at the top.
   - Keep saved entries that are missing from the reading, because YouTube Music sometimes leaves a block out and returns it later.
   - Add unknown entries found lower down where the reading shows them, and do not send them. They are older entries that came into view.
   - *Open: C.* If a repeat moves its entry, remove the old one. If a repeat adds an entry, keep both.
   - The list need be no longer than the longest reading so far.
   - Check: a reading with a block of ten missing gives nothing, and nothing when the block returns, even if it was missing on the first run. A new track played in between is found once.
   - Check: after the user deletes one history entry, the next new track is found as usual.
   - Check: a repeat is found once, and the same reading a second time gives nothing.

2.4 Compare every entry the reading returns, with no fixed limit.
   - Check: repeating the oldest track in a reading finds one new entry.

2.5 Hold the reading when no known entry is left below the new ones, or when more known entries would be new than are left. To hold means to send nothing and keep the saved list.
   - Check: a reading that shares nothing with the saved list is held. When the usual list returns with one new track, only that track is found.

2.6 Save the list, the new entries and the times they were first seen in one step, so that a crash loses none of them.
   - Check: stop the program just before and just after that step, then start it. Each entry is found exactly once.

**3. Telling plays from skips** *(open: A and E)*

3.1 The newest entry waits until its play mark has passed since it was first seen.
   - Check: a 4-minute track first seen at 12:00:00 is not queued before 12:02:00.

3.2 A waiting entry was skipped if a newer entry was first seen more than one reading interval before its play mark. It is not sent. Closer than that, readings are too coarse to tell, so it counts as a play.
   - Check: a 4-minute track followed 30 seconds later by another is not sent. One followed 1 minute 50 seconds later is.

3.3 If a reading at or after the play mark shows nothing newer, it is a play and is queued.
   - Check: the last track of the day is queued without another track following it.

3.4 A track of 30 seconds or less is never sent. A track with no stated length has its play mark at 4 minutes.
   - Check: a 25-second track is never sent. A track with no length is queued after 4 minutes.

3.5 When several entries are found in one reading and there was no gap, the older ones are judged by 3.2, as if the next had followed at once. *Depends on whether tracks are played offline, below.*
   - Check: three 4-minute tracks found together send at most the newest.

3.6 A gap hides when things happened. Queue every entry the gap makes impossible to judge: one that was waiting when the gap began and has something newer above it, and all but the newest of those found after it. The newest waits as in 3.1.
   - Check: after two hours switched off, five new tracks are found. Four are queued at once and the fifth after its play mark.

**4. Play times**

4.1 A play's time is when its entry was first seen.
   - Check: an entry first seen at 12:00:00 is sent with that time.

4.2 When several entries are found together, the newest keeps the time of the reading. Each earlier one is placed before the next by its own length, or by 4 minutes when no length is given. These are only the times sent to Last.fm. Section 3 always uses the time first seen.
   - Check: three 4-minute tracks found at 12:00 get 11:52, 11:56 and 12:00.

**5. Sending to Last.fm**

5.1 It is set up once, with the user's own Last.fm API key and secret, by approving the program on Last.fm's own page. The program keeps the session key Last.fm returns and never asks for the password.
   - Check: no password is asked for or stored anywhere.

5.2 Queue every play on disk before sending it. Remove it only when Last.fm says it was accepted.
   - Check: with Last.fm unreachable for a day, every play from that day arrives once it is back, with its original time.

5.3 Send the title, the first listed artist and the album if there is one. Send only songs and music videos. An entry with no title, artist or video id is logged and not sent.
   - Check: a podcast episode is not sent. A track with two artists is sent under the first.

5.4 When Last.fm is offline, busy, over its daily limit, or gives no answer, try again later with the same time. When it refuses a play for any other reason, record the play and the reason, and carry on with the next.
   - Check: one refused play does not stop the plays behind it.

5.5 When Last.fm says the session key is no longer valid, stop sending, keep the queue and send an alert.
   - Check: after approving again, the queued plays are sent.

**6. Alerts when it stops working**

6.1 Send one alert when no reading has been accepted for an hour, whatever the cause: an expired Google sign-in, a held reading or a change at Google. Include the error, or say that the reading was held. Send one more when it works again.
   - Check: an expired sign-in gives one alert, not one for each reading.

6.2 Send one alert when plays have waited in the queue for a day.
   - Check: a day without Last.fm gives one alert.

6.3 Provide one command, "start from now". It accepts the current list without sending anything, for when a held reading never clears. Replacing an expired Google sign-in must not need it.
   - Check: after the command, the next new track is found as usual.

**7. Secrets**

7.1 The Google session and the Last.fm secret and keys stay in the program's own data folder. They are sent only to Google and to Last.fm, and never appear in a log, an alert or the source code.
   - Check: a search of the logs, the alerts and the source code after a full test run finds neither.

### What it will not do

- Recover plays the history does not show.
- Give exact play times. A time is right to within one reading interval, plus however long the entry took to appear.
- Notice a pause. A track paused before its play mark, with nothing played after it, is sent as a play.
- Judge skips made while it was not reading. Those tracks are sent.
- Notice skips in tracks of a minute or less. Their play mark comes within one reading interval, so they are sent.
- Count the top track again when it is repeated straight after a new one and both arrive in one reading.
- Judge two devices playing at once. A track counts as skipped when another device starts one before its play mark.
- Notice an album repeated in full while it was off, if that leaves the list as it was.
- Recover from a gap so long that one reading shows nothing it knows. The reading is held and the user is alerted.
- Check whether another scrobbler already sent the same play. The user should turn off any other YouTube Music scrobbler.
- Import older listening, correct track names, sync liked songs or show a web page.

### Reading the history: which library

Recommended: [ytmusicapi](https://github.com/sigma67/ytmusicapi), used only to read the history.

- [fact] It is MIT-licensed, needs Python 3.10 or later, and depends on one other package. Its latest changes were on 2026-12-25.
- [fact] One call returns the history newest first, with the video id, title, artists, album, length and day label.
- [fact] It needs request headers copied once from a signed-in browser.
- [fact] The alternative, [YouTube.js](https://github.com/LuanRT/YouTube.js), is what multi-scrobbler uses. multi-scrobbler has its own code to recover missing artists and to read the day labels.
- [fact] It drops the server's stated waiting time from its errors. Rule 1.2 needs a request session of our own passed to it, which it allows.
- [inference] ytmusicapi leaves less code to maintain. When Google changes the history page, the fix is usually a library update.

**A risk the device test does not cover.** Sources disagree on how long the copied sign-in lasts. ytmusicapi says about two years. The authors of ytmusic-scrobbler-web say copies die within hours when the same browser session stays in use. multi-scrobbler advises copying from a private window. Try this first when building: copy a sign-in from a private window, close the window and read the history for a week. If it does not last, the design needs a way to renew it.

### Checks made on this draft

- Two rounds of independent review on 2026-12-29. The first version of section 2 could never hold a reading, and one deleted history entry would have stopped it for good. The second version found the same repeat over and over if a repeat adds an entry. Section 2 above is the third version.
- The third version was run in a throwaway simulation of 1,500 readings, one in ten with a block missing, once for each form of 2.3. It found 1,491 of 1,492 plays when repeats move the entry, and all 1,492 when they add one. It found nothing that had not been played.
- The simulation covers section 2 only, on made-up histories. The other sections have been reviewed but not run.

### To check when building

- Whether Last.fm stores one play or two when the same play is sent twice with the same time. This matters when an answer is lost (5.3).
- How many entries one reading returns. It sets how long the program can be off without losing plays.
- Whether podcast episodes in the history can be told from songs (5.3).
- How old a play Last.fm still accepts (5.4).

### Choices still open

1. **Offline listening.** Tracks played offline may arrive all at once later, which looks the same as skipping quickly through them. If offline listening matters, tracks that arrive together should all be sent, and quick skips will be sent too. If not, 3.5 stands.
2. **Where it lives.** Recommended: a repository of its own, private to begin with. It changes for different reasons than the Research repository does.
3. **How alerts arrive** (section 6). Not needed until it is built.
