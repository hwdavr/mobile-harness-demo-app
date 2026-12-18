# Folders Tab — delta

## ADDED Requirements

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
