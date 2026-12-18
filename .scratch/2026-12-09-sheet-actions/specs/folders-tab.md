# Folders Tab — delta

## ADDED Requirements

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

## MODIFIED Requirements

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
