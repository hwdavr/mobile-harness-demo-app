# Folders Tab — delta

## MODIFIED Requirements

### Requirement: FR-001 Show collections and folder tree
The app SHALL display All Notes, Favorites and Archive collections with counts, followed by the notes tree.

#### Scenario: AC-001 Open a collection
- **WHEN** the user selects a collection
- **THEN** the corresponding collection opens.

#### Scenario: AC-002 Open a folder or note
- **WHEN** the user selects a folder in the tree
- **THEN** the folder expands or collapses as described in FR-008, and selecting a note opens it in the editor.

#### Scenario: AC-003 Show shared notes
- **WHEN** shared notes exist and no search is active
- **THEN** they appear in a Shared section.

### Requirement: FR-007 Open a collection list
The Android and iOS apps SHALL open a list of a collection's items when the user selects its tile.

#### Scenario: AC-018 List contents
- **WHEN** the user selects All Notes, Favorites or Archive
- **THEN** a screen titled with the collection lists the same items its tile counts, most recently updated first.
- **AND** a note shows its title and the first part of its body as readable text, up to two lines; a note with no body text shows its title only.
- **AND** a folder shows its name only.
- **AND** notes and folders are visually distinct: a note is a bordered card with a note icon, a folder is a filled, shorter row with a folder icon.
- **AND** an item without a name shows an untitled label.

#### Scenario: AC-019 Empty collection
- **WHEN** the opened collection has no items
- **THEN** the screen shows an empty message.

#### Scenario: AC-020 Return to Folders
- **WHEN** the user selects back or uses the system back action
- **THEN** the Folders tab is shown with its tiles.

#### Scenario: AC-021 Open a collection note
- **WHEN** the user selects a note in All Notes or Favorites
- **THEN** the note opens in the editor; selecting a folder or an Archive item does not open or change it.

### Requirement: FR-009 Add a folder or note from a sheet
The Android and iOS apps SHALL let the user create a folder or an empty note from an Add sheet opened by an add button.

#### Scenario: AC-026 Open and dismiss the Add sheet
- **WHEN** the user selects the add button of a folder row or of the My Notes heading
- **THEN** a bottom sheet opens with New folder and New note, naming the target folder or My Notes.
- **AND** the user can dismiss it without changes.

#### Scenario: AC-027 Name and create
- **WHEN** the user chooses New folder or New note
- **THEN** the sheet shows a name field with Cancel and Create.
- **AND** Create is disabled while the name is blank.
- **AND** choosing Create with a nonblank name creates a folder, or a note with empty content, at the end of the target folder's children (top level for My Notes).

#### Scenario: AC-028 Created item appears
- **WHEN** the item is created
- **THEN** the sheet closes, the tree and the Collections counts reload, and the target folder is expanded so the new item is visible on return.
- **AND** a newly created note opens in the editor; a newly created folder stays in the tree.

#### Scenario: AC-029 Create failure
- **WHEN** the item cannot be created and the session is still valid
- **THEN** the sheet stays open with the entered name and an error with Retry, and nothing is added to the tree.

#### Scenario: AC-030 Session ends while creating
- **WHEN** the session ends or changes during the request
- **THEN** the sheet closes and the previous session's tree is discarded.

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
- **AND** selecting a folder row expands or collapses its matching contents, and selecting a note opens it in the editor (AC-002).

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
