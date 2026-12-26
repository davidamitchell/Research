# 2026-12-23 -- Post-mortem: item titles missing from All Items and Browse

Rewritten 2026-12-26 (W-0091) after an independent review found errors in the first version. Every statement below was checked against the git history, the code or a browser, except where it says otherwise.

## What failed

On `all-items.html` and `browse.html`, item titles, which are the links to the research items, sat at the bottom of the page, below every tag and summary. On a phone-sized screen the first title on All Items was about 120 screens down.

## Why

**Root cause: the site builder never checked that the HTML it produced was valid.** It joined strings together and wrote them straight to the published folder. Two changes then combined:

1. **2026-05-23, PR #592 (`14a485ae`).** The theme badges on each card became links. The whole card was already a link, and HTML forbids a link inside a link. Browsers respond by splitting the card into three pieces: title and date, badges, and summary. On a wide screen the pieces fell into separate grid cells. On a phone they stacked in order, so the page looked close to right there. Every page with cards looked like this from 2026-05-23.
2. **2026-12-12, PR #704 (`88efc024`).** The search script began re-adding every card to the page in score order. It also runs when the page opens, with no search typed. It moved the title pieces to the end of the page and left the badges and summaries behind.

Both were needed. In a browser, the page built just before PR #704 shows its titles in place, and so does the later page with the re-adding line removed. A valid card is one piece, so the script would have moved it whole.

## Which pages

| Pages | Cards split (from 2026-05-23) | Titles moved to the bottom (from 2026-12-12) |
|---|---|---|
| All Items, Browse | Yes | Yes |
| Synthesis index, theme pages, tag pages | Yes | No: they do not load that script |
| Landing, search, item pages | No | No |

Thread pages use the same cards, but they are not published: `docs/threads/` is in `.gitignore`.

Filtering on Browse also left the badges and summaries of non-matching items on the page.

The first split pages were built on 2026-05-23, and the first pages with moved titles on 2026-12-12 at 09:17 UTC. The owner reported it on 2026-12-22, ten days later. The live site stays broken until PR #711 merges. How many readers were affected is not known.

## Why nothing caught it

- **The builder** checked only the fields of its graph data.
- **The unit tests** looked for text in the HTML source, where every title was still present.
- **The browser tests** ran by hand for PR #704 and passed, 3 of 3 by its description. The new one checked the first card's hidden data, not its title. No GitHub workflow runs them.
- **Reviews.** PR #704's description says each item had an independent review. Neither pull request has a review on GitHub.
- **A lesson noted and not enforced.** The log for PR #592 recorded "tests check presence but not structure" about a different bug, and suggested a guideline. Nothing turned it into a check.

## What is fixed in PR #711

| Change | Item |
|---|---|
| Badges on cards are plain labels again, so each card is one piece. They no longer link to theme pages; W-0079 asked for linked badges on item pages, which keep them. | (first commit) |
| The builder checks every page, script and JSON file with a strict validator, and publishes nothing if any is invalid. Putting the original fault back makes the build stop with `docs/` unchanged. | W-0088, ADR-0020 |
| Links made from web addresses are valid. The validator found invalid ones on 45 of 606 pages, unrelated to the cards. | W-0087 |
| A test fails if any card does not hold its own title. | W-0089 |
| GitHub's checks build and validate the whole site on every push and pull request. | W-0090 |

## What is not fixed yet

A validator cannot see what a script does after a page loads. These are on the backlog and not started:

- W-0092: run browser tests in GitHub's checks, including one for visible titles.
- W-0093: do not move cards when there is no search.
- W-0094: block merging while checks fail.
- W-0095: apply the same rule to everything else in this repo that writes files.

## What the first version got wrong

- It said every page with cards lost its titles. Only All Items and Browse did.
- It did not say that the script runs on page load, which is why everyone saw the fault without searching.
- It listed as unknown whether PR #704 had been reviewed or browser tested. That PR's description answers both.
- It named the missing check as one contributing cause among several, not as the root cause, and left its own actions off the backlog.

## Mini-Retro

1. **Did the process work?** Not at first. The first fix and post-mortem treated the badge links as the fault to repair, and left the builder able to publish the next invalid page.
2. **What slowed down or went wrong?** Claims were written as facts before anyone had opened the before and after pages in a browser.
3. **What single change would prevent this next time?** The builder's own check (W-0088).
4. **Is this a pattern?** Yes: tests that check that text is present, not that the output is valid. Added to the Known Recurring Failure Patterns table.
5. **Does any documentation need updating?** Done: ADR-0020 and the changelog.
6. **Do the default instructions need updating?** Done: the patterns table and the repository layout. The Output Rule arrived in the `swe` and `tdd` skills with W-0086.
