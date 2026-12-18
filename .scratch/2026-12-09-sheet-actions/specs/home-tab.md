# Home Tab — delta

## ADDED Requirements

### Requirement: FR-012 Favorite a Home note
The Android and iOS apps SHALL add or remove an editable Home note from favorites in the note options sheet, as the Folders tab does (folders-tab FR-011).

#### Scenario: AC-033 Toggle favorite on Home
- **GIVEN** an editable note is shown on Home
- **WHEN** the user selects Add to Favorites, or Remove from Favorites for a favorite note
- **THEN** the row shows progress, the sheet stays open, and one favorite request is sent; when the server merges it the sheet closes and the Favorites filter and Home previews reflect the new state.
- **AND** while any request is in flight, the other rows are dimmed and inactive.
- **AND** when the request fails, the sheet closes, the note is unchanged, and an error dialog is shown over Home.

### Requirement: FR-013 Rename a Home note
The Android and iOS apps SHALL rename an editable Home note from the options sheet with the same name field, Save rules and failure behavior as folders-tab FR-012.

#### Scenario: AC-034 Rename on Home
- **GIVEN** an editable note is shown on Home
- **WHEN** the user selects Rename, enters a changed nonblank name and saves
- **THEN** when the server merges it the sheet closes and Home shows the new title.
- **AND** on failure the sheet stays open with the entered name and an error with Retry.

### Requirement: FR-014 Move a Home note
The Android and iOS apps SHALL move an editable Home note from the options sheet through the Move to screen of folders-tab FR-014.

#### Scenario: AC-035 Move on Home
- **GIVEN** an editable note is shown on Home
- **WHEN** the user selects Move to, chooses a destination and confirms
- **THEN** the note moves, Home returns showing the note under the new folder filter and folder counts, and a failure keeps the picker open with Retry.

## MODIFIED Requirements

### Requirement: FR-009 Show Home note options
The Android and iOS apps SHALL show a Home note options sheet for each Home note. Add to Favorites, Move to, Rename and Archive are enabled for an editable note and disabled for a read-only note.

#### Scenario: AC-029 Open and dismiss options
- **WHEN** the user opens a Home note's options for an editable note
- **THEN** a modal sheet identifies the note and shows Add to Favorites (or Remove from Favorites), Move to, Rename and Archive as enabled actions.
- **AND** dismissing the sheet returns to Home without changing note data.

#### Scenario: AC-032 Read-only note options
- **GIVEN** the Home note is a read-only shared note
- **WHEN** the user opens its options
- **THEN** Add to Favorites, Move to, Rename and Archive are all disabled, and selecting any of them changes nothing.
