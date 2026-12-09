# Folders Tab

**Capability ID**: `folders-tab`
**Updated**: 2026-12-09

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
- **WHEN** the user selects a folder or note in the tree
- **THEN** the app opens that folder's collection or the note editor respectively.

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
- **THEN** the available actions include favorite, move, description, rename and delete.

#### Scenario: AC-010 Confirm deletion
- **WHEN** the user chooses Delete for a folder or note
- **THEN** the app asks for confirmation before deleting it.
- **AND** folder deletion follows [Folders and Collections FR-005](folders-and-collections.md).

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
The Android and iOS apps SHALL open a read-only list of a collection's items when the user selects its tile.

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

#### Scenario: AC-021 Rows are read-only
- **WHEN** the user selects a row in a collection list
- **THEN** nothing opens or changes.
