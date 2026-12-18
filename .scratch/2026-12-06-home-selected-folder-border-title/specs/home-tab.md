# Home Tab — delta

## MODIFIED Requirements

### Requirement: FR-002 Filter notes
The app SHALL offer All Notes, Favorites, Shared and available folder filters.

#### Scenario: AC-004 Select a filter
- **WHEN** the user selects Shared, Favorites or a folder
- **THEN** Home displays the matching notes according to [Note Management FR-002](note-management.md).

#### Scenario: AC-026 Selected folder card border
- **GIVEN** Home shows All Notes and the folder cards
- **WHEN** All Notes or a folder card is selected
- **THEN** only the selected card shows a green border in addition to its selected fill.

#### Scenario: AC-027 Heading names the selected folder
- **GIVEN** Home shows All Notes and the folder cards
- **WHEN** the user selects a folder card
- **THEN** the heading above the notes reads “Notes in <folder name>”, including when the folder has no notes.
- **AND** a name too long for one line is truncated.

#### Scenario: AC-028 Heading for All Notes
- **WHEN** All Notes is selected, on opening Home or after selecting its card
- **THEN** the heading above the notes reads “Notes”.

### Requirement: FR-008 Show real note-card previews
The Android and iOS apps SHALL show the current account's available notes as read-only Home card previews.

#### Scenario: AC-016 Shared loading indication
- **WHEN** Home loads the current account’s notes and folders
- **THEN** the same single loading indicator covers both sections.

#### Scenario: AC-017 Display note previews
- **WHEN** notes are available for the current account
- **THEN** with All Notes selected, Home shows all available account notes under “Notes” as cards with each actual title and a body excerpt.
- **AND** cards do not include folder names or update times.

#### Scenario: AC-018 No notes
- **WHEN** the current account has no available notes
- **THEN** Home shows the note empty state without illustrative note cards.

#### Scenario: AC-019 Retry the shared load
- **GIVEN** the shared Home load has failed and the user remains signed in
- **WHEN** the user selects the single Retry
- **THEN** Home starts a new load for both folders and notes, shows the shared loading indicator, and displays the resulting content, empty states, or shared failure.

#### Scenario: AC-020 Session changes
- **WHEN** the active session ends or changes while Home content is visible or loading
- **THEN** prior-account folder and note previews are no longer displayed and pending prior-account results cannot appear.

#### Scenario: AC-021 Empty note body
- **WHEN** an available note has no body text
- **THEN** its card shows the title without invented preview content.

#### Scenario: AC-022 Blank note title
- **WHEN** an available note has a blank title
- **THEN** its card displays “Untitled note”.

#### Scenario: AC-023 Retain same-session content
- **GIVEN** Home has loaded account content
- **WHEN** the user selects another tab and returns within the same session
- **THEN** the same account’s content remains visible.
