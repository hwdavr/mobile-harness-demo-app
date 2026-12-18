# Folders Tab — delta

## ADDED Requirements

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
- **THEN** the sheet closes, the tree and the Collections counts reload, and the target folder is expanded so the new item is visible.

#### Scenario: AC-029 Create failure
- **WHEN** the item cannot be created and the session is still valid
- **THEN** the sheet stays open with the entered name and an error with Retry, and nothing is added to the tree.

#### Scenario: AC-030 Session ends while creating
- **WHEN** the session ends or changes during the request
- **THEN** the sheet closes and the previous session's tree is discarded.

### Requirement: FR-010 Open item actions sheets
The Android and iOS apps SHALL open an actions sheet from the more button of a folder or note row in the tree, with the item's actions inactive until their behavior is delivered.

#### Scenario: AC-031 Folder actions sheet
- **WHEN** the user selects the more button of a folder row
- **THEN** a bottom sheet opens with the folder name and Add to favorites, Move to, Description, Rename and Archive, all disabled.

#### Scenario: AC-032 Note actions sheet
- **WHEN** the user selects the more button of a note row
- **THEN** a bottom sheet opens with the note title and Add to favorites, Move to, Rename and Archive, all disabled.

#### Scenario: AC-033 Dismiss an actions sheet
- **WHEN** the user dismisses either sheet
- **THEN** the Folders tab is shown unchanged.

## MODIFIED Requirements

### Requirement: FR-001 Show collections and folder tree
The app SHALL display All Notes, Favorites and Archive collections with counts, followed by the notes tree.

#### Scenario: AC-001 Open a collection
- **WHEN** the user selects a collection
- **THEN** the corresponding collection opens.

#### Scenario: AC-002 Open a folder or note
- **WHEN** the user selects a folder in the tree
- **THEN** the folder expands or collapses as described in FR-008, and selecting a note does nothing until the note editor is delivered.

#### Scenario: AC-003 Show shared notes
- **WHEN** shared notes exist and no search is active
- **THEN** they appear in a Shared section.

### Requirement: FR-004 Manage tree items
The app SHALL offer the applicable actions for folders and notes.

#### Scenario: AC-009 Folder actions
- **WHEN** the user opens a folder's actions
- **THEN** the available actions include favorite, move, description, rename and archive, shown disabled until each behavior is delivered (FR-010).

#### Scenario: AC-010 Archive an item
- **WHEN** the user chooses Archive for a folder or note
- **THEN** the item is archived as described for notes in [Home Tab note archive](home-tab.md); until that is delivered for the Folders tab the option is shown disabled (FR-010).

#### Scenario: AC-011 Read-only shared note
- **WHEN** the user opens actions for a read-only shared note
- **THEN** mutation actions are omitted as described in [Note Sharing FR-005](note-sharing.md).
