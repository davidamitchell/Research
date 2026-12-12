# ADR-0019: `depends_on` excludes items from the research picker

Date: 2026-12-12
Status: accepted

## Context

`research pick` orders backlog items by priority, then by a non-empty `blocks`
list, then by filename. `blocks` says "I block these items", but nothing stops a
blocked item from being picked first: it is only deprioritised relative to its
blocker, and a high-priority item can still run before the medium-priority item
it needs. The research loop then works an item whose prerequisite findings do not
exist yet (BACKLOG W-0054).

## Decision

Add a `depends_on: []` frontmatter field listing slugs of items that must be in
`Research/completed/` before this item can be picked. `cmd_pick` filters out any
backlog item with a `depends_on` slug that is not a completed file, then applies
the existing ordering to the rest. `blocks` keeps its current meaning and
priority effect. In-progress items are resumed as before, without a dependency
check, because they have already started.

## Consequences

- The picker can now exclude items, not only reorder them. An item whose
  dependency is never completed, or whose slug is misspelled, is never picked;
  the picker logs the skipped item and its missing slugs at info level.
- If every backlog item is excluded, `research pick` prints `{}` and the loop
  stops as it does for an empty backlog.
- Only `Research/completed/` is checked. A slug naming a `Knowledge/` synthesis
  item, or written with a typo, never satisfies the filter. A bare string is read
  as one slug and a trailing `.md` is dropped; any other non-list value makes
  the item unparseable, and the picker skips it with a warning.
- `research start <filename>` run by hand is not checked.
- Existing items have no `depends_on` field and stay eligible; no migration.
- `blocks` and `depends_on` can describe the same edge from both ends. They are
  not cross-checked; `depends_on` is the one that is enforced.

## Alternatives considered

- **Enforce `blocks` instead** (exclude any item named in another backlog item's
  `blocks`): needs no new field, but it puts the constraint on the blocker's
  file, so the dependent item cannot state its own prerequisite, and an edit to
  an unrelated item silently changes what is pickable.
- **Keep ordering only**: leaves the defect in place.
