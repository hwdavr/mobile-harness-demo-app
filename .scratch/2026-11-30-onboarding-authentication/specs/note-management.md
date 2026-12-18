# Note Management — delta

## ADDED Requirements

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
