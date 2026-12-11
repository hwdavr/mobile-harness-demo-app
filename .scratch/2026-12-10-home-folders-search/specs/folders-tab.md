# Folders Tab — delta

## ADDED Requirements

### Requirement: FR-016 Show search results on Folders
The app SHALL replace the notes tree and the Shared section with a tree of the matches while the Folders search query is not blank.

#### Scenario: AC-048 Results are shown as a tree
- **GIVEN** the Folders tab shows the notes tree and the Shared section (AC-003)
- **WHEN** the user enters a query that is not blank
- **THEN** the tree shows only the matching folders and notes, each under its parent folders, indented as in the notes tree (AC-022).
- **AND** parent folders on the way to a match are shown expanded even when they do not match, and other items are hidden.
- **AND** shared matches that are not part of the account's own tree appear in the Shared section.

#### Scenario: AC-049 Result rows keep the tree actions
- **WHEN** results are shown
- **THEN** the rows and the My Notes heading offer the same add and more buttons, sheets and actions as in the notes tree (FR-009 to FR-015), with the same read-only limits for shared items (AC-011).
- **AND** the add button of a folder in the Shared section is disabled.
- **AND** selecting a folder row expands or collapses its matching contents, and selecting a note does nothing until the note editor is delivered (AC-002).

#### Scenario: AC-059 Results after an action
- **WHEN** a rename, move, favorite or archive is applied from the results
- **THEN** the query stays and the results update to the current items.

#### Scenario: AC-060 Add during search
- **WHEN** a folder or note is created from the results
- **THEN** the query is cleared and the notes tree shows the new item, as in AC-028.

#### Scenario: AC-050 Result row contents
- **WHEN** results are shown
- **THEN** each row shows the same icon and name or title as a tree row, without a body excerpt.
- **AND** an item without a name shows an untitled label.

#### Scenario: AC-051 Collapsed folders are searched
- **GIVEN** a matching folder or note is inside a folder that is collapsed in the tree
- **WHEN** the user searches
- **THEN** the item appears in the results; the tree's expanded or collapsed state does not limit the search.

#### Scenario: AC-052 Matching rules
- **WHEN** a query matches a folder's name, a note's title, or the body text of a note
- **THEN** each matching folder or note appears once, even when it is both owned and shared.
- **AND** folder descriptions are not searched, and a folder matches on its name only.

#### Scenario: AC-056 Several words
- **WHEN** the query has several words
- **THEN** a note matches only when every word appears in its title or body, and a folder only when every word appears in its name, in any order, including as part of a longer word.

#### Scenario: AC-057 Case and accents
- **WHEN** the query differs from an item's searchable text only in letter case or accents
- **THEN** the item matches.

#### Scenario: AC-058 Result order
- **WHEN** results are shown
- **THEN** siblings keep the order they have in the notes tree and are not ranked.

#### Scenario: AC-053 Archived items are excluded
- **WHEN** a query matches an archived folder or note
- **THEN** that item does not appear in the results.

#### Scenario: AC-054 Results while loading or failed
- **GIVEN** the account's items are loading or could not be loaded
- **WHEN** the user has entered a query
- **THEN** the results area shows progress while loading, and after a failed load it shows the same error with Retry as the tree (AC-025).
- **AND** the results appear once the items load, including after a successful Retry.

#### Scenario: AC-055 Session change clears search
- **WHEN** the active session ends or changes
- **THEN** the query and its results are discarded.
