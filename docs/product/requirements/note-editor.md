# Note Editor

**Capability ID**: `note-editor`
**Updated**: 2026-12-19

> Approved by the user on 2026-11-30. Reconstructed from Android source; consult the product tracker for feature review status and verification limits.

## User goal

Compose and revise rich notes.

## Requirements

### Requirement: FR-001 Format a selection
The app SHALL format a selection as described below.

#### Scenario: AC-001 Format a selection
- **WHEN** the user applies bold, italic, underline, strikethrough or inline code to selected text
- **THEN** the selected range toggles the chosen mark.

### Requirement: FR-002 Set formatting for new typing
The app SHALL set formatting for new typing as described below.

#### Scenario: AC-002 Set formatting for new typing
- **WHEN** a mark is toggled at a collapsed cursor
- **THEN** newly typed text receives the active mark.

### Requirement: FR-003 Reset selection to Body
The app SHALL reset selection to Body as described below.

#### Scenario: AC-003 Reset selection to Body
- **WHEN** Body is selected over marked text
- **THEN** marks are removed within the selection and surrounding text keeps its formatting.

### Requirement: FR-004 Continue text formatting across a newline
The app SHALL continue text formatting across a newline as described below.

#### Scenario: AC-004 Continue text formatting across a newline
- **WHEN** Enter splits a formatted text block
- **THEN** the new line preserves the block style and active typing marks.

### Requirement: FR-005 Insert and edit formulas
The app SHALL insert and edit formulas as described below.

#### Scenario: AC-005 Insert and edit formulas
- **WHEN** a valid formula is inserted or an existing formula is reopened
- **THEN** the editor shows the rendered formula and exposes its source for editing.

### Requirement: FR-006 Choose internal link targets
The app SHALL choose internal link targets as described below.

#### Scenario: AC-006 Choose internal link targets
- **WHEN** the link picker opens
- **THEN** the current note is excluded and candidates can be searched.

### Requirement: FR-007 Preserve the link label
The app SHALL preserve the link label as described below.

#### Scenario: AC-007 Preserve the link label
- **WHEN** a target is selected with text selected
- **THEN** the existing selected text becomes the label.

### Requirement: FR-008 Insert a label at the cursor
The app SHALL insert a label at the cursor as described below.

#### Scenario: AC-008 Insert a label at the cursor
- **WHEN** a target is selected with no text range
- **THEN** the target note title is inserted as the link label.

### Requirement: FR-009 Undo and redo edits
The app SHALL undo and redo edits as described below.

#### Scenario: AC-009 Undo and redo edits
- **WHEN** an editable note has an available history step
- **THEN** toolbar actions or Ctrl+Z, Ctrl+Shift+Z and Ctrl+Y reverse or restore edits as applicable.

### Requirement: FR-010 Start fresh history after reopening
The app SHALL start fresh history after reopening as described below.

#### Scenario: AC-010 Start fresh history after reopening
- **WHEN** an edit is undone and the note is saved and reopened
- **THEN** the saved content reflects the undo and the reopened editor starts fresh history.

### Requirement: FR-011 Guard read-only formatting
The app SHALL guard read-only formatting as described below.

#### Scenario: AC-011 Guard read-only formatting
- **WHEN** a read-only note is opened
- **THEN** formatting and history controls cannot modify it.

### Requirement: FR-012 Open notes in the editor
The Android and iOS apps SHALL open notes selected from Home and Folders in the editor with their available title and content, respecting access permissions.

#### Scenario: AC-012 Open existing note
- **WHEN** a user selects an available note on Home or a supported Folders list
- **THEN** its title and content open in the editor and back returns to the originating screen.

#### Scenario: AC-013 Cannot load note
- **WHEN** the selected note cannot be loaded
- **THEN** the user sees an error with Retry and no unavailable data is overwritten.

#### Scenario: AC-014 Read-only access
- **WHEN** a user opens a note without edit permission
- **THEN** the note is read-only and cannot be changed or saved.

### Requirement: FR-013 Create notes
The apps SHALL create a note from existing Home and Folders controls.

#### Scenario: AC-015 New note from Home
- **WHEN** the user chooses the Home new-note control
- **THEN** a new editor opens and no remote note is created until the first nonblank title or body edit.

#### Scenario: AC-016 Abandon blank note
- **WHEN** the user leaves the Home new editor without a nonblank edit
- **THEN** no remote note is created.

#### Scenario: AC-017 Create from Folders
- **WHEN** a named note is successfully created in Folders
- **THEN** the editor opens that note in the selected folder.

### Requirement: FR-014 Autosave supported text
The apps SHALL autosave supported editable note title and body changes without losing later edits or overwriting a newer saved version.

#### Scenario: AC-018 Save and reopen
- **WHEN** the user changes supported text and saving succeeds
- **THEN** returning to and reopening the note shows the saved title and body.

#### Scenario: AC-019 Edit during save
- **WHEN** the user makes another edit while a previous save is pending
- **THEN** the latest edit remains visible and is eventually saved without an older response replacing it.

#### Scenario: AC-020 Save failure and retry
- **WHEN** an autosave fails or its outcome is unknown
- **THEN** the editor shows a visible error and Retry, retains the unsaved text, attempts to persist it as a local draft, and does not claim the change was saved; local persistence failure follows AC-037–AC-039.
- **AND** retry preserves changes made since the failed request and does not duplicate a newly created note.

#### Scenario: AC-021 Account changes
- **WHEN** the active account ends or changes during editing or saving
- **THEN** the prior account's note and draft are not exposed to the new account and late results cannot update its screen.

### Requirement: FR-015 Retain unsaved drafts
The apps SHALL retain recoverable local drafts for unsaved changes, isolated by account.

#### Scenario: AC-022 Leave with unsaved changes
- **WHEN** the user leaves the editor with changes not yet saved and local draft persistence succeeds
- **THEN** those changes remain in a local draft and are recoverable on returning to the note.

#### Scenario: AC-023 Restart with unsaved changes
- **WHEN** the app restarts before unsaved changes reach the service
- **THEN** the same account can recover its draft without losing the saved note.

#### Scenario: AC-024 Draft cleanup
- **WHEN** the exact draft has been saved successfully or the user explicitly discards it
- **THEN** that draft is removed without removing newer unsaved edits.

#### Scenario: AC-037 Local draft persistence fails before leaving
- **WHEN** the user attempts to leave with unsaved changes and the local draft cannot be persisted
- **THEN** the editor stays open with the unsaved text visible, explains that the draft was not saved locally, and offers Retry and Discard.

#### Scenario: AC-038 Retry local draft persistence
- **WHEN** the user chooses Retry after local draft persistence fails
- **THEN** the app retries persisting the current unsaved text; on success it may leave with a recoverable draft, and on failure it stays with the text visible and again offers Retry and Discard.

#### Scenario: AC-039 Discard after local draft persistence failure
- **WHEN** the user chooses Discard after local draft persistence fails
- **THEN** the user can leave without those unsaved changes; the saved note remains unchanged and the failed draft is not presented as recoverable.

### Requirement: FR-016 Resolve save conflicts without overwriting
The apps SHALL preserve the user's draft and latest saved version when an edit conflicts with a newer version.

#### Scenario: AC-025 Conflict dialog
- **WHEN** the service reports a conflicting update
- **THEN** automatic overwrite stops and a dialog explains the conflict and offers the draft and the latest saved version.

#### Scenario: AC-026 Recover conflict manually
- **WHEN** the user views the latest saved version after a conflict
- **THEN** both versions remain available and the user can copy content from the draft into the latest; no automatic overwrite or merge occurs.

#### Scenario: AC-027 Latest version unavailable
- **WHEN** the latest saved version cannot be loaded during conflict recovery
- **THEN** the draft remains available and the user sees an error with Retry.

#### Scenario: AC-042 Conflicting draft becomes history
- **WHEN** the latest version is saved successfully after a conflict
- **THEN** the conflicting draft is kept as local history, is no longer unresolved, and does not disable note actions. Viewing history is out of scope for this change.

### Requirement: FR-017 Protect unsupported content and defer toolbar actions
The apps SHALL protect unsupported or ambiguous content from modification and display the bottom toolbar with its actions disabled.

#### Scenario: AC-028 Unsupported document
- **WHEN** an existing document contains rich, unknown, malformed or ambiguous content that cannot be safely edited without loss
- **THEN** it is read-only, its original content is preserved, and the user is informed that editing is unavailable.

#### Scenario: AC-029 Toolbar actions deferred
- **WHEN** the editor shows its bottom toolbar
- **THEN** the toolbar actions are visible and disabled and cannot change the note.

#### Scenario: AC-030 Keyboard
- **WHEN** the software keyboard is visible
- **THEN** the bottom toolbar is dismissed and returns when the keyboard is hidden.


#### Scenario: AC-040 Edit plain content
- **GIVEN** the user has full access to an existing note
- **WHEN** its content is empty, text that is not a JSON object or array, or a version-1 document of unformatted paragraphs only
- **THEN** it opens editable and shows its text line by line.
- **AND** content that begins like a JSON object or array but cannot be read as one, or carries formatting or anything unrecognized, stays read-only.

#### Scenario: AC-041 Save plain content
- **WHEN** an edit to an editable note is saved
- **THEN** it is stored as a version-1 document of unformatted paragraphs, keeping the identity of each paragraph that was not removed.
- **AND** opening a note without editing it never rewrites its stored content.

### Requirement: FR-018 Manage a note from More
The apps SHALL open the original eight-row More sheet from the editor and offer existing note-management actions when they can safely run.

#### Scenario: AC-031 Open More
- **WHEN** the user selects More in the editor
- **THEN** a sheet shows, in order, Add to Favorites or Remove from Favorites, Share, Add comment, View comments, Move to, Rename, Export and Archive.
- **AND** Share, Add comment, View comments and Export are visible and disabled.

#### Scenario: AC-032 Available actions
- **GIVEN** a saved note is editable by the current user and has no pending, failed or conflicting save or unresolved draft
- **WHEN** the More sheet opens
- **THEN** Favorite, Move to, Rename and Archive are enabled and use the existing Home note-action behavior.

#### Scenario: AC-033 Guard actions
- **WHEN** the note is read-only, has not yet been created, or has pending, failed or conflicting changes or an unresolved draft
- **THEN** the mutation actions are disabled until the note is eligible; the draft and saved version remain unchanged.

#### Scenario: AC-034 Prevent races and retain edits
- **WHEN** an eligible management action is running
- **THEN** other mutation actions cannot run concurrently and note edits and autosave cannot race with the action; no draft is discarded.
- **AND** after success the editor reflects the resulting note state, or returns to its origin after archive.

#### Scenario: AC-035 Management action failure
- **WHEN** an enabled management action fails or conflicts
- **THEN** the app shows the existing action's failure and recovery behavior, keeps saved data and any draft intact, and does not present the action as successful.

#### Scenario: AC-036 Dismiss More
- **WHEN** the user dismisses the More sheet without choosing an action
- **THEN** the editor returns unchanged.
