# Folders Tab

**Capability ID**: `folders-tab`
**Updated**: 2026-12-19

> Reconstructed from the current Android implementation. Runtime verification has not been rerun for this specification.

## User goal

Browse and organize notes and folders from one tab.

## Requirements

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

### Requirement: FR-002 Search folders and notes
The app SHALL search folder names and owned and shared note titles and content without regard to case.

#### Scenario: AC-004 Display search results
- **WHEN** the user enters a matching query
- **THEN** matching folders and notes appear in the results and shared matches are included once.

#### Scenario: AC-005 No matches
- **WHEN** a search returns no folders or notes
- **THEN** the tab displays its search empty state.

#### Scenario: AC-006 Clear search
- **WHEN** the user clears the search
- **THEN** the folder tree and any Shared section are shown again.

### Requirement: FR-003 Create folders and notes
The app SHALL provide actions to create a top-level folder and add a subfolder or note within a folder.

#### Scenario: AC-007 Create folder
- **WHEN** the user enters a nonblank folder name and confirms
- **THEN** the app creates the folder in the selected location.

#### Scenario: AC-008 Blank folder name
- **WHEN** the user confirms with a blank folder name
- **THEN** the folder is not created.

### Requirement: FR-004 Manage tree items
The app SHALL offer the applicable actions for folders and notes.

#### Scenario: AC-009 Folder actions
- **WHEN** the user opens a folder's actions
- **THEN** the available actions include favorite, move, description, rename and archive (FR-010 to FR-015).

#### Scenario: AC-010 Archive an item
- **WHEN** the user chooses Archive for a folder or note
- **THEN** the item is archived as described for notes in [Home Tab note archive](home-tab.md) and in FR-015.

#### Scenario: AC-011 Read-only shared note
- **WHEN** the user opens actions for a read-only shared note
- **THEN** mutation actions are omitted as described in [Note Sharing FR-005](note-sharing.md).

### Requirement: FR-005 Refresh folders
The app SHALL allow the user to refresh the Folders tab.

#### Scenario: AC-012 Pull to refresh
- **WHEN** the user pulls to refresh
- **THEN** the tab shows refresh progress while folder synchronization and count refresh are requested.

### Requirement: FR-006 Show real collection counts
The Android and iOS apps SHALL show on the All Notes, Favorites and Archive tiles the current account's counts, including items shared with the account.

#### Scenario: AC-013 Count each collection
- **WHEN** the account's items load on the Folders tab
- **THEN** All Notes shows the number of active notes as "N notes".
- **AND** Favorites shows the number of active favorite notes and folders as "N items", and Archive the number of archived notes and folders as "N items", with singular forms for one.

#### Scenario: AC-014 Loading counts
- **WHEN** the items are loading
- **THEN** the tiles show no count, show progress, and cannot be opened.

#### Scenario: AC-015 Load failure and retry
- **WHEN** the items cannot be loaded and the session is still valid
- **THEN** the tab shows an error with Retry, the tiles show no count and cannot be opened, and Retry loads again.

#### Scenario: AC-016 Current counts on return
- **WHEN** the user opens the Folders tab again
- **THEN** the counts are loaded again.

#### Scenario: AC-017 Session ends
- **WHEN** the session ends or changes
- **THEN** counts and lists of the previous session are discarded.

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

### Requirement: FR-008 Show the account's notes tree
The Android and iOS apps SHALL show the signed-in account's own active folders and notes as a tree in the My Notes section, in place of sample content.

#### Scenario: AC-022 Tree contents
- **WHEN** the account's items load on the Folders tab
- **THEN** My Notes lists the root folders and root notes, each folder's children indented one level per depth when the folder is expanded, and no archived or shared item.
- **AND** siblings are ordered by their stored sort order, folders and notes together, and an item without a name shows an untitled label.
- **AND** every folder row shows a chevron, a folder icon, its name, the more button and the add button; every note row shows a note icon, its title and the more button.

#### Scenario: AC-023 Expand and collapse
- **WHEN** the user selects a folder row
- **THEN** its children are shown, or hidden if they were shown.
- **AND** folders start collapsed each time the Folders tab opens.

#### Scenario: AC-024 Empty tree
- **WHEN** the account has no active folders or notes
- **THEN** My Notes shows an empty message and its add button stays available.

#### Scenario: AC-025 Tree while loading or failed
- **WHEN** the items are loading or could not be loaded
- **THEN** My Notes shows no rows, and its add buttons cannot be used.
- **AND** a failed load shows the same error with Retry as the Collections tiles.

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

### Requirement: FR-010 Open item actions sheets
The Android and iOS apps SHALL open an actions sheet from the more button of a folder or note row in the tree, with every listed action enabled.

#### Scenario: AC-031 Folder actions sheet
- **WHEN** the user selects the more button of a folder row
- **THEN** a bottom sheet opens with the folder name and enabled Add to favorites (or Remove from favorites), Move to, Description, Rename and Archive.

#### Scenario: AC-032 Note actions sheet
- **WHEN** the user selects the more button of a note row
- **THEN** a bottom sheet opens with the note title and enabled Add to favorites (or Remove from favorites), Move to, Rename and Archive.

#### Scenario: AC-033 Dismiss an actions sheet
- **WHEN** the user dismisses a sheet while no request is in flight
- **THEN** the Folders tab is shown unchanged.
- **AND** a sheet cannot be dismissed while its request is in flight.

### Requirement: FR-011 Favorite a folder or note
The Android and iOS apps SHALL let the user add or remove a folder or note from favorites in its actions sheet.

#### Scenario: AC-034 Toggle favorite
- **WHEN** the user selects Add to favorites, or Remove from favorites for a favorite item, in a folder or note actions sheet
- **THEN** the row shows progress, the sheet stays open, and the app sends one favorite request with the opposite state.
- **AND** when the server merges it, the sheet closes and the Favorites tile count and collection list reload.

#### Scenario: AC-035 Favorite failure
- **WHEN** the favorite request gets an HTTP error, no response, or a conflict
- **THEN** the sheet closes, nothing changes, and an error dialog is shown over the tab.

### Requirement: FR-012 Rename a folder or note
The Android and iOS apps SHALL let the user rename a folder or note from its actions sheet.

#### Scenario: AC-036 Rename sheet
- **WHEN** the user selects Rename
- **THEN** the sheet shows a name field filled with the current name, with Cancel and Save.
- **AND** Save is disabled while the name is blank or equals the current name after trimming.

#### Scenario: AC-037 Rename applied
- **WHEN** the user saves a changed nonblank name and the server merges it
- **THEN** the sheet closes and the tree and collection counts reload showing the new name.

#### Scenario: AC-038 Rename failure
- **WHEN** the rename request fails or conflicts while the session is valid
- **THEN** the sheet stays open with the entered name and an error with Retry, and nothing changes in the tree.

### Requirement: FR-013 Edit a folder description
The Android and iOS apps SHALL let the user view and edit a folder's description from its actions sheet. Notes have no Description action.

#### Scenario: AC-039 Description sheet
- **WHEN** the user selects Description on a folder
- **THEN** the sheet shows a multi-line field filled with the current description, with Cancel and Save; Save is enabled only when the text differs from the current description, and an empty description is allowed.

#### Scenario: AC-040 Description saved or failed
- **WHEN** the user saves and the server merges it
- **THEN** the sheet closes.
- **AND** when the request fails or conflicts, the sheet stays open with the entered text and an error with Retry.

### Requirement: FR-014 Move a folder or note
The Android and iOS apps SHALL let the user move a folder or note to another folder or to the top level of My Notes from a full-screen Move to picker.

#### Scenario: AC-041 Open the picker
- **WHEN** the user selects Move to in an actions sheet
- **THEN** the sheet closes and a Move to screen lists My Notes (top level) and the account's active owned folders as an indented tree, with the item's current location marked and not selectable.
- **AND** the item itself and its descendant folders are not listed, so a folder cannot be moved into itself.
- **AND** Back returns to the tab without changes.

#### Scenario: AC-042 Move applied
- **WHEN** the user selects a destination and confirms
- **THEN** the app sends one move request, and when the server merges it the screen closes and the tree and counts reload with the destination folder expanded.

#### Scenario: AC-043 Move failure
- **WHEN** the move request fails or conflicts while the session is valid
- **THEN** the picker stays open with the selection and an error with Retry, and nothing changes in the tree.

#### Scenario: AC-044 Picker while loading or empty
- **WHEN** the folder list is not loaded or the account has no other folder
- **THEN** the picker shows progress or only My Notes, and confirming is possible only for a selectable destination.

### Requirement: FR-015 Archive a folder or note
The Android and iOS apps SHALL archive a folder or note from its actions sheet through the server's archive operation, as Home does for a note.

#### Scenario: AC-045 Archive applied
- **WHEN** the user selects Archive
- **THEN** the Archive row shows progress and is disabled, the sheet stays open, and the app sends one archive request.
- **AND** when the server merges it, the sheet closes and the tree and the Archive tile count reload without the item (a folder's contents leave with it).
- **AND** while any action request is in flight, the other rows are dimmed and inactive.

#### Scenario: AC-046 Archive failure
- **WHEN** the request fails, gets no response, or conflicts
- **THEN** the sheet closes, the item stays in the tree, and an error dialog is shown over the tab.

#### Scenario: AC-047 Session ends during an action
- **WHEN** the session ends or changes during any request of this change
- **THEN** the sheet or picker closes and the previous session's tree is discarded.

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
