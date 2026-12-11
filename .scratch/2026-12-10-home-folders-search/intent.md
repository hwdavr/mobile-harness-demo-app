# home-folders-search — Search bar on the Home and Folders tabs

**Mode**: rigorous
**Mode override**: rigorous — requested by user (harness-planning), 2026-12-10
**Author**: requesting user
**Status**: Approved — user, 2026-12-10
**Input**: "Use harness-planning to implement the search bar features on both home tab and folder tab"
**UI scope**: Yes — Home tab search field and its result states; Folders tab search field, result list and its states

## Problem

Both tabs show a search field with sample text, but typing in it does nothing. The approved specifications already
describe searching (home-tab FR-003, folders-tab FR-002), so the delivered apps do not match what was approved.

## Proposed Outcome

- **Home**: the search field narrows the notes of the selected Home filter (All Notes or a folder)
  to those whose title or full body matches the query, as the user types. Clearing it restores the full list.
- **Folders**: the search field filters the notes tree to the matching folders and notes with
  their parent folders, including items inside collapsed folders; shared notes appear under Shared. Clearing it restores the tree.

**Matching rules** (both tabs)

- The query is split into words. An item matches when every word appears in its searchable text, in any order.
  Searchable text is title and body for a note, and name for a folder. A word may match part of a longer word.
- Letter case and accents are ignored.
- Results are not ranked: Home keeps its list order and Folders follows the tree order.

**Success criteria**

- **SC-001**: On both platforms, a Home search shows only the notes of the selected filter whose title or body matches,
  ignoring case, and the full list returns when the query is cleared.
- **SC-002**: On both platforms, a Folders search lists each matching folder and note of the account exactly once, its tree
  actions work from the results, and clearing the query restores the tree.

## Affected Users and Systems

- **Users**: Signed-in Android and iOS users who search on Home or Folders.
- **Systems**: Home tab, Folders tab, and the account's notes and folders those tabs already load.

| Capability | Delta file | Change |
|---|---|---|
| `home-tab` | `specs/home-tab.md` | MODIFIED FR-003; ADDED FR-015 |
| `folders-tab` | `specs/folders-tab.md` | ADDED FR-016 |

## User Scenarios

### US-1 — Search notes on Home (Priority: P1)

A signed-in user types in the Home search field. The list of the selected filter narrows to the matching notes as the user
types. Clearing the field restores the full list. A query with no match shows the search empty state.

**Why this priority**: Home is the first screen users see; finding a note there is the quickest route to opening one.
**Independent Test**: With notes whose titles or bodies contain a term, the search shows only matching notes of the selected
filter, including a match that lies beyond the card's preview, and shows the full list again when cleared.
**Requirements**: home-tab.md#FR-003, home-tab.md#FR-015

### US-2 — Search folders and notes on Folders (Priority: P1)

A signed-in user types in the Folders search field. The notes tree shows only the matching folders and notes under their
parent folders, including items inside collapsed folders. Result rows keep the tree's add and more actions. Clearing the query restores the tree.

**Why this priority**: The Folders tab is the only place that lists the whole account tree, so search is its fastest way to
find an item.
**Independent Test**: A term that matches a folder name, a note title, and a note body inside a collapsed folder each appears
once; the add and more actions work on a result; clearing the query restores the tree.
**Requirements**: folders-tab.md#FR-016

## Key Entities *(include when data is involved)*

- **Note**: title, body, favorite and archived state, and whether it is owned or shared with the account. Search reads the title and the body.
- **Folder**: name, position in the tree, and its child folders and notes. Search reads the name only.

## Constraints

- Android and iOS behave the same way.
- Search covers only what the signed-in account can see. Results from a prior session never appear after the session ends or changes.
- Use the existing shared search field and design-system tokens (`docs/product/design_system.md`).

**Out of scope**

- Opening a note from a search result (the note editor is not yet delivered for Folders).
- Highlighting of matched text, result sorting, and recent searches.
- Making the Folders Shared section real; it stays as delivered until its own change.
- Searching folder descriptions.

**Assumptions**

| # | Assumption | Risk if wrong |
|---|---|---|
| A1 | Archived folders and notes are not in search results; search covers active items as the tree does. | Users who search for an archived item will not find it. |
| A2 | The query stays in the Home field when the user changes filter; a query of only spaces counts as no search. | Users may expect the field to reset on a filter change. |
| A3 | Shared notes in Folders search come from the account's shared items that the tab already loads; the Shared section keeps its current content. | Search may find shared notes that the Shared section does not show yet. |
| A4 | On Folders, the three collection tiles stay above the search results; the Shared section and the notes tree show only matches. | The layout may differ from what the user expects; confirmed in the UI contract. |
| A5 | The body is searched as readable text, as previews show it, so formatting markup never matches. | A user searching for literal markup characters finds nothing. |

## Product Decisions

| Decision | Chosen | Alternatives considered | Reason |
|---|---|---|---|
| Home search depth | Title and full note body | Title and card preview only (the earlier FR-003 text) | User chose full body so Home and Folders find the same notes. |
| Folders result layout | Tree with parent folders | Flat list | User chose to always show results as a tree. |
| Actions on Folders results | Same add and more actions as the tree | Read-only rows | User changed the earlier read-only choice; opening a note comes later. |
| Multi-word matching | All words, any order, partial words allowed | Exact phrase; fuzzy matching | User chose. |
| Accents | Ignored | Must match exactly | User chose. |
| Result order | Existing list or tree order | Name matches first; most recent first | User chose; no ranking. |

## Open Questions

None.

## Clarifications

### Session 2026-12-10

- Q: Should Home search match the title and the card preview only (existing FR-003), or the full note body like Folders? → A: Full note body (`home-tab.md#FR-003` MODIFIED).
- Q: What happens when a Folders search result is tapped? → A: Read-only rows; nothing opens or changes (`folders-tab.md#FR-016`, AC-049). Later changed: results keep the add and more actions (AC-049).
- Q: How does a query with several words match? → A: All words, any order (`home-tab.md` AC-041, `folders-tab.md` AC-056).
- Q: Are accents ignored? → A: Yes (`home-tab.md` AC-042, `folders-tab.md` AC-057).
- Q: In what order are results shown? → A: The existing order (`home-tab.md` AC-043, `folders-tab.md` AC-058).
- Q: How are Folders results laid out? → A: Always as a tree (`folders-tab.md` AC-048, AC-050; replaces the earlier flat list).

## Review Checklist

- [x] No open questions remain here or in `specs/`.
- [x] The capability table matches the files in `specs/`.
- [x] Every story lists its requirements, and every ADDED/MODIFIED requirement belongs to a story.
- [x] `**UI scope**` says Yes: both search fields change their states.
- [x] Success criteria are measurable and technology-agnostic.
- [x] Scope and assumptions are explicit; no implementation details.
