# Note Management

**Capability ID**: `note-management`
**Updated**: 2026-12-06

> Approved by the user on 2026-11-30. Reconstructed from Android source; consult the product tracker for feature review status and verification limits.

## User goal

Capture and organize individual notes.

## Requirements

### Requirement: FR-001 Create and reopen notes
The app SHALL create and reopen notes as described below.

#### Scenario: AC-001 Create and reopen notes
- **WHEN** an editable note is created and given a title or body
- **THEN** the saved title and body appear when it is reopened.

### Requirement: FR-002 Filter Home notes
The app SHALL filter Home notes as described below.

#### Scenario: AC-002 Filter Home notes
- **WHEN** All Notes, Shared, Favorites or a folder is selected
- **THEN** All Notes includes active and shared notes, Shared includes shared notes, Favorites includes favorited active notes, and a folder shows the active notes assigned to it or to any of its subfolders.

### Requirement: FR-003 Search note titles and bodies
The app SHALL search note titles and bodies as described below.

#### Scenario: AC-003 Search note titles and bodies
- **WHEN** a search term matches either a title or note content
- **THEN** the matching note is included in the results.

### Requirement: FR-004 Rename and favorite a note
The app SHALL rename and favorite a note as described below.

#### Scenario: AC-004 Rename and favorite a note
- **WHEN** the user renames an editable note or toggles its favorite state
- **THEN** the note displays the new title or favorite state.

### Requirement: FR-005 Move a note
The app SHALL move a note as described below.

#### Scenario: AC-005 Move a note
- **WHEN** the user selects a destination folder or the root
- **THEN** the note belongs to the selected destination.

### Requirement: FR-006 Remove notes from active lists
The app SHALL remove notes from active lists as described below.

#### Scenario: AC-006 Remove notes from active lists
- **WHEN** an editable note is deleted while offline
- **THEN** the note is marked deleted locally and its associated voice recordings are cleaned up.

### Requirement: FR-007 Preserve notes after server rejection
The app SHALL preserve notes after server rejection as described below.

#### Scenario: AC-007 Preserve notes after server rejection
- **WHEN** a delete request is rejected by the server
- **THEN** the app retains the local note instead of treating rejection as an offline deletion.

### Requirement: FR-008 Load a read-only list of note titles
The Android and iOS apps SHALL load the signed-in user's available note titles in the Home tab.

#### Scenario: AC-008 Load note titles
- **WHEN** the app opens Home with a new or restored session
- **THEN** the screen shows a loading state pending the result.

#### Scenario: AC-009 Display available note titles
- **WHEN** the Notes service returns available notes for the current session
- **THEN** Home shows their titles as read-only rows without displaying note bodies or illustrative sample notes.
- **AND** notes with a blank title display “Untitled note”.

#### Scenario: AC-010 Display an empty list
- **WHEN** the Notes service successfully returns no available notes for the current session
- **THEN** Home displays “No notes yet”.

#### Scenario: AC-011 Show a recoverable load error
- **WHEN** the Notes load fails and the user remains signed in
- **THEN** Home displays a recoverable error with a Retry action.

#### Scenario: AC-012 Retry loading titles
- **WHEN** the user selects Retry after a recoverable load error
- **THEN** Home starts a new load for the current session and shows its result.

#### Scenario: AC-013 Discard titles on session change
- **WHEN** the user signs out or the signed-in account changes
- **THEN** Home does not display titles from the earlier session or apply its pending load result.

#### Scenario: AC-014 Return to Home within the same session
- **GIVEN** Home has loaded titles for the current session
- **WHEN** the user selects another tab and then returns to Home
- **THEN** the same account's titles remain visible.
