# Home Tab — delta

## ADDED Requirements

### Requirement: FR-009 Show Home note options
The Android and iOS apps SHALL show a Home note options sheet for each Home note. Add to Favorites, Move to and Rename are disabled. Archive is enabled for an editable note and disabled for a read-only note.

#### Scenario: AC-029 Open and dismiss options
- **WHEN** the user opens a Home note's options for an editable note
- **THEN** a modal sheet identifies the note and shows Add to Favorites, Move to and Rename as disabled actions, and Archive as enabled.
- **AND** dismissing the sheet returns to Home without changing note data.

#### Scenario: AC-032 Read-only note options
- **GIVEN** the Home note is a read-only shared note
- **WHEN** the user opens its options
- **THEN** Add to Favorites, Move to, Rename and Archive are all disabled, and selecting any of them changes nothing.

### Requirement: FR-010 Archive a Home note
The Android and iOS apps SHALL archive an editable Home note through the server's archive operation when the user selects Archive.

#### Scenario: AC-030 Archive removes the note from Home
- **GIVEN** an editable note is shown on Home
- **WHEN** the user selects Archive
- **THEN** the Archive row shows progress and is disabled, the sheet stays open, and the app sends one archive request for the note.
- **AND** when the server answers `merged`, the sheet closes and Home stops showing the note in All Notes, Favorites, Shared, folder previews and folder counts.

### Requirement: FR-011 Keep a note when archiving fails
The Android and iOS apps SHALL keep the note on Home unchanged and show an error dialog when the archive request fails. On both platforms, no local archive is applied unless the server merges the request, including when no HTTP response is received.

#### Scenario: AC-031 Archive failure
- **WHEN** the request gets an HTTP error, gets no response, or the server answers `conflict`
- **THEN** the sheet closes, the note remains on Home unchanged, and an error dialog is shown over Home; dismissing it returns to Home, where the user can reopen the options and retry.
