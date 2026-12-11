# Home Tab

**Capability ID**: `home-tab`
**Updated**: 2026-12-12

> Reconstructed from the current Android implementation. Runtime verification has not been rerun for this specification.

## User goal

Find, open and create notes from Home.

## Requirements

### Requirement: FR-001 Display notes on Home
The app SHALL show note cards for the selected Home filter.

#### Scenario: AC-001 Initial list
- **WHEN** the user opens Home
- **THEN** All Notes is selected and active and shared notes appear as cards with a title and preview.

#### Scenario: AC-002 Open a note
- **WHEN** the user selects a note card
- **THEN** the note opens in the editor.

#### Scenario: AC-003 Loading and empty states
- **WHEN** the initial synchronization is in progress
- **THEN** Home shows a loading indicator.
- **AND** after loading, an empty list shows an empty state.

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

### Requirement: FR-003 Search displayed notes
The app SHALL filter the selected Home list by note title or full note body, ignoring case.

#### Scenario: AC-005 Matching search
- **WHEN** the user enters a search query matching a note's title or body text in the selected Home filter
- **THEN** the matching note remains in the list, including when the match lies beyond the card's preview excerpt.

#### Scenario: AC-041 Several words
- **WHEN** the query has several words
- **THEN** a note matches only when every word appears in its title or body, in any order, including as part of a longer word.

#### Scenario: AC-042 Case and accents
- **WHEN** the query differs from a note's text only in letter case or accents
- **THEN** the note matches, so "cafe" finds "Café" and "café" finds "cafe".

#### Scenario: AC-043 Result order
- **WHEN** a search shows matching notes
- **THEN** they keep the order they have in the selected filter's list.

#### Scenario: AC-006 No search matches
- **WHEN** the search finds no notes in the selected Home filter
- **THEN** Home displays the search empty state.

### Requirement: FR-004 Create a note
The app SHALL offer text-note and recording entry points from Home.

#### Scenario: AC-007 Create text note
- **WHEN** the user opens the create menu and selects a text note
- **THEN** the note editor opens for a new note.

#### Scenario: AC-008 Record note
- **WHEN** the user selects the recording action
- **THEN** the app starts the Home recording flow described in [Voice Notes FR-001](voice-notes.md).

### Requirement: FR-005 Refresh Home
The app SHALL let the user refresh the Home list.

#### Scenario: AC-009 Pull to refresh
- **WHEN** the user pulls to refresh
- **THEN** Home shows refresh progress while synchronizing folders and notes.

### Requirement: FR-006 Manage accessible notes
The app SHALL provide available quick actions for a note and respect its access permissions.

#### Scenario: AC-010 Delete confirmation
- **WHEN** the user chooses to delete an editable note
- **THEN** the app asks for confirmation before deleting it.

#### Scenario: AC-011 Read-only note
- **WHEN** the user opens actions for a read-only shared note
- **THEN** mutation actions are omitted as described in [Note Sharing FR-005](note-sharing.md).

### Requirement: FR-007 Show real recent folders
The Android and iOS apps SHALL show the current account's actual recently updated folders on Home with a visible note count for each folder.

#### Scenario: AC-012 Loading Home content
- **WHEN** Home loads the current account’s folders and notes
- **THEN** it shows one shared loading indicator for both sections.

#### Scenario: AC-013 Display folders
- **WHEN** folders are available for the current account
- **THEN** Home shows their actual names in recently updated order.
- **AND** they are ordered newest first by each folder’s own last-updated time.

#### Scenario: AC-014 No folders
- **WHEN** the current account has no available folders
- **THEN** Home indicates that no folders are available instead of showing sample folders.

#### Scenario: AC-015 Shared Home load failure
- **WHEN** the shared Home content load fails while the user remains signed in
- **THEN** Home shows one failure state with a single Retry for both folders and notes.

#### Scenario: AC-024 Folder note count
- **GIVEN** a displayed folder contains available account notes directly or in subfolders at any depth
- **WHEN** Home displays the folder
- **THEN** its card shows the number of those notes with a correctly pluralized label.
- **AND** each note is counted once in that folder’s total.

#### Scenario: AC-025 Empty folder note count
- **GIVEN** a displayed folder and all its subfolders contain no available account notes
- **WHEN** Home displays the folder
- **THEN** its card shows a zero note count with a correctly pluralized label.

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

### Requirement: FR-015 Search field behavior on Home
The app SHALL update the Home list as the user changes the search query, without a submit action.

#### Scenario: AC-036 Live filtering
- **WHEN** the user types or deletes text in the Home search field
- **THEN** the list of the selected filter updates to the matching notes without any further action.

#### Scenario: AC-037 Blank query
- **WHEN** the search field is empty or contains only spaces
- **THEN** Home shows the full list of the selected filter.

#### Scenario: AC-038 Query kept across filter changes
- **GIVEN** the user has entered a query
- **WHEN** the user selects another Home filter
- **THEN** the query stays in the field and the new filter's list shows only its notes that match the query.

#### Scenario: AC-039 Search while loading or failed
- **GIVEN** Home is loading or shows the shared failure state
- **WHEN** the user has entered a query
- **THEN** the search field stays available, and when the content loads the list shows the notes that match the query.
- **AND** the shared failure keeps its single Retry, as in AC-015 and AC-019.

#### Scenario: AC-040 Session change clears search
- **WHEN** the active session ends or changes
- **THEN** the query is cleared and no result from the prior account appears.
