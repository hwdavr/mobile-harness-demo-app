# Note Editor

**Capability ID**: `note-editor`
**Updated**: 2027-01-02

> Approved by the user on 2026-11-30. Reconstructed from Android source; consult the product tracker for feature review status and verification limits.

## User goal

Compose and revise rich notes.

## Requirements

### Requirement: FR-001 Format a selection
The apps SHALL let the user apply bold, italic, underline, strikethrough and inline code to selected body text of an editable note from the format row, each as an independent mark that toggles.

#### Scenario: AC-001 Format a selection
- **WHEN** the user applies bold, italic, underline, strikethrough or inline code to selected body text
- **THEN** the selected range toggles the chosen mark, its text is unchanged, the selection is kept, and text outside the selection keeps its formatting.

#### Scenario: AC-043 Mixed selection
- **GIVEN** a selection in which only part of the text carries the mark
- **WHEN** the user toggles that mark
- **THEN** the whole selection receives the mark, and toggling again removes it from the whole selection.

#### Scenario: AC-044 Marks combine
- **WHEN** text carries several marks and the user toggles one of them
- **THEN** only that mark changes and the others are kept.

#### Scenario: AC-045 Selection across lines
- **WHEN** the selection spans several lines
- **THEN** the mark applies to the selected text of each line, and the lines and their order are unchanged.

### Requirement: FR-002 Set formatting for new typing
The apps SHALL give text typed or pasted at a collapsed cursor the marks active at the cursor, and let the user change them by toggling a mark.

#### Scenario: AC-002 Set formatting for new typing
- **WHEN** a mark is toggled at a collapsed cursor
- **THEN** newly typed text receives the active mark.

#### Scenario: AC-046 Toggle again
- **WHEN** the user toggles the same mark twice at a collapsed cursor before typing
- **THEN** newly typed text receives the marks it would have received before the first toggle.

#### Scenario: AC-047 Typing continues the marks at the cursor
- **WHEN** the user types inside or directly after marked text without toggling a mark
- **THEN** the new text carries the marks active at the cursor.

#### Scenario: AC-048 Moving the cursor discards the toggle
- **WHEN** the user toggles a mark at a collapsed cursor and then moves the cursor or changes the selection before typing
- **THEN** the toggle is discarded and the marks active at the new position apply.

#### Scenario: AC-049 Input method and paste
- **WHEN** the user enters text through an input method, dictation or paste at a collapsed cursor
- **THEN** no text is lost or altered, and the entered text carries the marks active at the cursor, pasted text arriving as plain text.

### Requirement: FR-003 Reset selection to Body
The apps SHALL let the user choose Body in the format row to remove all formatting from the selection, or from new typing at a collapsed cursor.

#### Scenario: AC-003 Reset selection to Body
- **WHEN** Body is selected over marked text
- **THEN** marks are removed within the selection and surrounding text keeps its formatting.

#### Scenario: AC-050 Body at a collapsed cursor
- **WHEN** Body is chosen at a collapsed cursor
- **THEN** all toggled and continued marks are cleared for new typing, existing text is unchanged, and nothing is recorded as an edit.

### Requirement: FR-004 Continue text formatting across a newline
The apps SHALL continue the marks active at the cursor onto the line created by Enter, whose block type follows FR-037.

#### Scenario: AC-004 Continue text formatting across a newline
- **WHEN** Enter splits a formatted text block
- **THEN** new typing on the new line carries the marks active at the cursor.

#### Scenario: AC-051 Split inside marked text
- **WHEN** Enter is pressed inside a marked span
- **THEN** both resulting lines keep that mark on their text.

### Requirement: FR-005 Insert and edit formulas
The apps SHALL let users insert and revise inline formulas using supported LaTeX-style source from the Format row or by tapping an existing formula.

#### Scenario: AC-005 Insert and edit formulas
- **WHEN** a user confirms valid source at a cursor or selected text
- **THEN** a rendered inline formula is inserted at the cursor or replaces the selection; tapping it opens its source for editing.

#### Scenario: AC-114 Invalid or empty source
- **WHEN** the source is empty, invalid or unsupported
- **THEN** an error explains the problem and the editor stays open until valid confirmation or cancellation, preserving source.

#### Scenario: AC-115 Cancel
- **WHEN** the user cancels insertion or editing
- **THEN** the original selection or formula remains unchanged.

#### Scenario: AC-116 Atomic edit and history
- **WHEN** a user selects or deletes a formula, or confirms insertion or a change
- **THEN** the formula behaves as one inline unit and each confirmed insertion or change is one undoable edit.

#### Scenario: AC-117 Common syntax
- **WHEN** the user enters `x^2` or `\frac{a}{b}`
- **THEN** both platforms accept and render the same mathematical meaning.

#### Scenario: AC-118 Wide formula
- **WHEN** a rendered inline formula is wider than the available note content width
- **THEN** it stays within the available width and can be scrolled horizontally to reveal its full rendering.
- **AND** its complete source remains accessible and can be edited when the note and formula are editable.

#### Scenario: AC-119 Excluded commands
- **WHEN** a formula contains the command `\ll` or `\gg`
- **THEN** both platforms treat the expression as unsupported and preserve existing formula data under AC-113.

#### Scenario: AC-120 Live preview
- **WHEN** the formula sheet holds valid source
- **THEN** a Preview section below the source field shows the rendered formula, and it updates as the source changes.
- **AND** a preview wider than the sheet can be scrolled horizontally, and a taller one stays reachable by scrolling, with the sheet's buttons still visible above the keyboard.

#### Scenario: AC-121 Preview without a rendering
- **WHEN** the source is empty
- **THEN** the Preview section says "Enter a formula to preview it."
- **WHEN** the source is invalid or unsupported
- **THEN** the Preview section shows the raw source in secondary text, the field shows the error "Enter a valid formula before inserting.", and confirmation is unavailable.
- **WHEN** accepted source cannot be rendered
- **THEN** the Preview section says "Preview unavailable".

#### Scenario: AC-122 Matrix environments
- **WHEN** the user enters a `pmatrix` or `bmatrix` environment whose cells hold sums, integrals or fractions
- **THEN** both platforms accept it and render the same mathematical meaning in the preview and in the note.

#### Scenario: AC-123 Sheet titles and actions
- **WHEN** the sheet opens to insert a formula
- **THEN** it is titled "Insert formula" and offers Cancel and Insert.
- **WHEN** it opens on an existing formula
- **THEN** it is titled "Edit formula" and offers Cancel and Update.

### Requirement: FR-006 Choose internal link targets
The apps SHALL let the user choose an internal link target in a full-screen picker that offers every non-archived note the account can open, shared notes included, except the current note, searchable by title and text.

#### Scenario: AC-006 Choose internal link targets
- **WHEN** the link picker opens
- **THEN** the current note is excluded and candidates can be searched.

#### Scenario: AC-124 Open the picker
- **GIVEN** an editable note whose body is focused, with the cursor or selection in one paragraph that holds no link or formula in the selected range
- **WHEN** the user chooses Link on the toolbar or in the format row
- **THEN** the picker opens and lists the candidates, each as the All Notes card does: its title ("Untitled note" for a note without one) and a preview of up to two lines from the start of its text, or the title alone when it has no text.

#### Scenario: AC-125 Search title and text
- **WHEN** the user types a query
- **THEN** the list shows the candidates whose title or text matches, by the same matching rules as the Home search, and "No matching notes" when none does.

#### Scenario: AC-126 Loading, empty and failure
- **WHEN** the candidates are loading
- **THEN** the picker shows a loading state.
- **WHEN** there is no other note to link to
- **THEN** it says "No notes to link to yet".
- **WHEN** the candidates cannot be loaded
- **THEN** it shows an error with Retry and the note is unchanged.

#### Scenario: AC-127 Cancel
- **WHEN** the user leaves the picker without choosing a note
- **THEN** the editor returns with the same content, selection and history.

#### Scenario: AC-128 Link unavailable for this selection
- **WHEN** the selection spans more than one line, or touches a link or a formula, or the note is read-only or in conflict recovery
- **THEN** the Link controls are disabled.

### Requirement: FR-007 Preserve the link label
The app SHALL preserve the link label as described below.

#### Scenario: AC-007 Preserve the link label
- **WHEN** a target is selected with text selected
- **THEN** the existing selected text becomes the label.

#### Scenario: AC-129 Label stays editable text
- **WHEN** the user edits the text of a link label
- **THEN** the link and its target remain on the label text that is left, and removing all of it removes the link.

#### Scenario: AC-130 Typing next to a link
- **WHEN** the user types directly before or after a link label
- **THEN** the new text is not part of the link.

### Requirement: FR-008 Insert a label at the cursor
The app SHALL insert a label at the cursor as described below.

#### Scenario: AC-008 Insert a label at the cursor
- **WHEN** a target is selected with no text range
- **THEN** the target note title is inserted as the link label.

#### Scenario: AC-131 Untitled target
- **WHEN** the chosen note has no title and no text is selected
- **THEN** the inserted label is "Untitled note".

#### Scenario: AC-132 One history step
- **WHEN** the user inserts or removes a link and then chooses Undo
- **THEN** the whole change is reverted in one step, and Redo applies it again.

### Requirement: FR-009 Undo and redo edits
The apps SHALL let the user undo and redo edits to body text and formatting of an editable note with the toolbar Undo and Redo tools and with keyboard shortcuts, leaving the title to the platform's own text-field behavior.

#### Scenario: AC-009 Undo and redo edits
- **WHEN** an editable note has an available history step and the user chooses Undo or Redo on the toolbar, or uses the platform's undo or redo shortcut
- **THEN** the latest edit is reversed or restored, including its formatting, and on Android Ctrl+Z undoes and Ctrl+Shift+Z or Ctrl+Y redoes, while iOS uses the system undo and redo shortcuts.

#### Scenario: AC-052 Enabled only when possible
- **WHEN** no step can be undone or redone
- **THEN** the matching toolbar tool is disabled, and a new edit after an undo discards the steps that could be redone.

#### Scenario: AC-053 Undo is saved like an edit
- **WHEN** an edit is undone or redone
- **THEN** the resulting body is autosaved and kept in the local draft like any other edit.

#### Scenario: AC-054 Title is not part of the history
- **WHEN** the user undoes or redoes
- **THEN** the title is unchanged by the toolbar tools.

### Requirement: FR-010 Start fresh history after reopening
The apps SHALL start every editor session with an empty edit history.

#### Scenario: AC-010 Start fresh history after reopening
- **WHEN** an edit is undone and the note is saved and reopened
- **THEN** the saved content reflects the undo and the reopened editor starts fresh history.

### Requirement: FR-011 Guard read-only formatting
The apps SHALL keep the format row, the formatting actions and the history unable to modify a note that is read-only or in conflict recovery.

#### Scenario: AC-011 Guard read-only formatting
- **WHEN** a read-only note is opened
- **THEN** formatting and history controls cannot modify it.

#### Scenario: AC-055 Read-only note shows its formatting
- **WHEN** a read-only note contains only supported formatting
- **THEN** it is shown with its formatting, the Format, Undo and Redo tools are disabled, and shortcuts do nothing.

#### Scenario: AC-056 Unsupported content is not changed by formatting controls
- **WHEN** a note with unsupported content is open
- **THEN** its stored content is unchanged by any formatting or history control and remains byte-for-byte as stored.

#### Scenario: AC-057 No change during recovery
- **WHEN** conflict recovery is shown
- **THEN** the formatting controls and history cannot modify the draft or the latest saved version.

### Requirement: FR-012 Open notes in the editor
The Android and iOS apps SHALL open notes selected from Home and Folders in the editor with their available title and content, respecting access permissions, and SHALL show a skeleton placeholder, a title bar above the body lines, with the Back control while the note loads.

#### Scenario: AC-012 Open existing note
- **WHEN** a user selects an available note on Home or a supported Folders list
- **THEN** its title and content open in the editor and back returns to the originating screen.

#### Scenario: AC-013 Cannot load note
- **WHEN** the selected note cannot be loaded
- **THEN** the user sees an error with Retry and no unavailable data is overwritten.

#### Scenario: AC-014 Read-only access
- **WHEN** a user opens a note without edit permission
- **THEN** the note is read-only and cannot be changed or saved.
- **AND** the top bar shows "Read-only" as AC-107 states.

#### Scenario: AC-084 Skeleton while loading
- **WHEN** the editor is loading a note
- **THEN** it shows, in the content area below the top bar, a skeleton with a shimmer made of a title bar above seven placeholder body lines in two paragraphs, and the Back control stays visible and works as AC-012 states.
- **AND** the body lines follow the approved "note-reader-loading" design; the title bar is taller than a body line and narrower than the body lines, and is a deliberate addition, because that design has only body lines.
- **AND** no progress ring and no loading label are visible, and the title and body fields are not shown.

#### Scenario: AC-085 Reduced motion
- **GIVEN** the operating system setting that reduces or removes animation is on
- **WHEN** the editor is loading a note
- **THEN** the skeleton, its title bar included, is shown static, with no shimmer or other motion.

#### Scenario: AC-086 Loading is announced
- **GIVEN** a screen reader is on
- **WHEN** the editor starts loading a note
- **THEN** it announces "Loading note…" once, the skeleton blocks, the title bar included, are hidden from the reader, and Back is reachable with its label.

#### Scenario: AC-087 Loading ends
- **WHEN** loading succeeds
- **THEN** the skeleton is replaced by the note's title and body, shown together, and no shimmer keeps running.
- **AND** when loading fails, the skeleton is replaced by the error and Retry of AC-013, and Retry shows the skeleton again.

#### Scenario: AC-088 Skeleton fits the screen
- **WHEN** the skeleton is shown at the largest text size, on the narrowest supported screen, with a right-to-left language, or with system bars and cutouts
- **THEN** its title bar and lines stay inside the content width and safe areas, mirror for right-to-left, and need no horizontal scrolling.

#### Scenario: AC-106 The title does not load first
- **WHEN** the editor is loading a note
- **THEN** the title bar is a plain placeholder with no text: no real title is shown early, neither one known from a list or from an earlier load nor a draft's, because the title and the body come from one note load and appear together when it succeeds (AC-087).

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
The apps SHALL retain recoverable local drafts for unsaved changes, isolated by account, and SHALL mark a draft that has not reached the service as pending sync.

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

#### Scenario: AC-089 Pending sync is shown in the top bar
- **WHEN** an edit is durably stored in the local draft and has not reached the service
- **THEN** the top bar shows "Pending sync", meaning it is saved on this device with sync pending, as FR-025 states, and shows it only after the draft is durably stored.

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

### Requirement: FR-017 Protect unsupported content and limit the toolbar actions
The apps SHALL protect unsupported or ambiguous content from modification, and show the bottom toolbar with only Add, Format, Checklist, Link, Undo and Redo able to act and the remaining actions disabled.

#### Scenario: AC-028 Unsupported document
- **WHEN** an existing document contains rich, unknown, malformed or ambiguous content that cannot be safely edited without loss, including an inline web link, an inline mention, a mark other than bold, italic, underline, strikethrough or code, a ticked block that is not a to-do, a code, Mermaid or Web bookmark block with data that saving would lose, or a block whose type is unrecognized
- **THEN** it is read-only, its original content is preserved, and the user is informed that editing is unavailable by the top-bar status "Editing unavailable" of AC-107.

#### Scenario: AC-029 Toolbar actions
- **WHEN** the editor shows its bottom toolbar
- **THEN** Mention, Comment and Smile are visible and disabled and cannot change the note.
- **AND** Add, Format and Checklist are enabled for an editable note, Link is enabled as AC-124 and AC-128 describe, and Undo and Redo are enabled as FR-009 describes, and in a read-only note or during conflict recovery all nine tools are disabled.
- **AND** while the cursor is in a code block, only Undo and Redo can act, as `code-blocks.md#AC-009` states, and the same holds for text selected inside one (`code-blocks.md#AC-010`).

#### Scenario: AC-030 Keyboard
- **WHEN** the software keyboard is visible and the body is focused
- **THEN** the bottom toolbar, or the format row when it is open, stays directly above the keyboard.
- **AND** when the title is focused and the keyboard is visible the toolbar is dismissed, and it returns when the keyboard is hidden.

#### Scenario: AC-040 Edit supported content
- **GIVEN** the user has full access to an existing note
- **WHEN** its content is empty, text that is not a JSON object or array, or a version-1 document containing only supported blocks: basic blocks, code or Mermaid blocks holding unmarked text, and Web bookmark blocks as described in `web-bookmarks.md#FR-009`
- **AND** only to-do blocks are ticked, and basic blocks hold formulas that can be preserved or text with supported marks and optional internal note links
- **THEN** it opens editable. Basic blocks display their text and formatting, and code, Mermaid and Web bookmark blocks display as code cards, diagrams and bookmark cards respectively.
- **AND** content that begins like a JSON object or array but cannot be read as one, or has content that cannot be safely preserved, stays read-only. This includes unrecognized blocks or children, marks other than bold, italic, underline, strikethrough or code, repeated or non-text mark entries, and line breaks within a basic block's text span.

#### Scenario: AC-041 Save supported content
- **WHEN** an edit to an editable note is saved
- **THEN** it is stored as a version-1 document of basic, code, Mermaid and Web bookmark blocks, keeping the identity of each line, code block, Mermaid block and Web bookmark block that was not removed, also when a line's type changes.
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

### Requirement: FR-019 Open the text-format row
The apps SHALL open a text-format row from the toolbar's Format tool in an editable note, offering Body, bold, italic, underline, strikethrough, link, inline code, formula and collapse controls, of which link and formula are enabled.

#### Scenario: AC-058 Open the row
- **GIVEN** an editable note whose body is focused
- **WHEN** the user chooses Format on the toolbar
- **THEN** a format row replaces the toolbar tools and shows, in order, Body, bold, italic, underline, strikethrough, link, inline code, formula and collapse.
- **AND** the keyboard stays open and the selection or cursor in the body is unchanged.

#### Scenario: AC-059 Link and formula in the row
- **WHEN** the format row is shown
- **THEN** formula is enabled for an editable note and link is enabled as AC-124 and AC-128 describe.
- **AND** while the cursor or selection is in a code block, every control except collapse is disabled.

#### Scenario: AC-060 Controls keep focus
- **WHEN** the user uses any enabled format row control
- **THEN** the body keeps focus, the keyboard stays open and the selection is not lost or moved, except where the control's own scenario says otherwise.

#### Scenario: AC-061 Collapse
- **WHEN** the user chooses collapse in the format row
- **THEN** the toolbar tools return and the body keeps its focus, keyboard and selection.

#### Scenario: AC-062 Row follows access
- **WHEN** the note becomes read-only, or conflict recovery begins, while the format row is shown
- **THEN** every format row control becomes disabled and the note is not changed.

### Requirement: FR-020 Show the active formatting
The apps SHALL show in the format row which of bold, italic, underline, strikethrough and inline code apply at the cursor or to the selection.

#### Scenario: AC-063 Cursor state
- **GIVEN** a collapsed cursor
- **WHEN** the cursor rests in or after marked text, or the user has toggled a mark for new typing
- **THEN** the controls of the marks that new typing would receive show as active and the others as inactive.

#### Scenario: AC-064 Selection state
- **GIVEN** a selection
- **WHEN** every selected character carries a mark
- **THEN** that mark's control shows as active; a mark carried by only part of the selection shows as inactive.

#### Scenario: AC-065 State follows changes
- **WHEN** the selection moves, a mark is toggled, Body is applied, or an edit is undone or redone
- **THEN** the active states update immediately.

#### Scenario: AC-066 State is exposed to accessibility
- **WHEN** a screen reader reads a mark control
- **THEN** it announces the control's name and whether it is active.

### Requirement: FR-021 Store formatting as note content
The apps SHALL save formatting as marks on the text of a version-1 document, so that a note formatted on one platform shows the same formatting on the other.

#### Scenario: AC-067 Save and reopen formatted text
- **WHEN** the user formats text and the note is saved and reopened
- **THEN** the same text carries the same marks.

#### Scenario: AC-068 Same note on both platforms
- **WHEN** a note formatted on one platform is opened on the other
- **THEN** it opens editable with the same text and the same marks.

#### Scenario: AC-069 Canonical marks
- **WHEN** formatted text is saved
- **THEN** each span lists its marks without repeats in the order bold, italic, underline, strikethrough, code, adjacent spans with equal marks are saved as one span, and a span without text is not saved.

#### Scenario: AC-070 Unformatted notes save as before
- **WHEN** an edited note carries no formatting and is saved
- **THEN** its stored content is exactly what the editor stored before this change.

#### Scenario: AC-071 Remove the last formatting
- **WHEN** the user removes the last mark from a note and it is saved
- **THEN** the note is stored as an unformatted document.

#### Scenario: AC-133 Save and reopen a link
- **WHEN** a note with an internal link is saved and reopened on either platform
- **THEN** the same label text links to the same note and keeps its marks, and the note stays editable.

#### Scenario: AC-134 Drafts keep links
- **WHEN** unsaved linked text is recovered from a local draft or during conflict recovery
- **THEN** the label and its target are kept.

### Requirement: FR-022 Treat formatting as an edit
The apps SHALL treat a change that adds, removes or alters formatting of body text as an edit for autosave, local drafts and recovery, and keep formatting in local drafts.

#### Scenario: AC-072 Formatting-only change is saved
- **WHEN** the user changes only the formatting of existing body text
- **THEN** the note shows the same pending, saved and error states as for a text change, and the change is saved or retried like one.

#### Scenario: AC-073 Toggling at the cursor is not an edit
- **WHEN** the user toggles a mark at a collapsed cursor and types nothing
- **THEN** no change is recorded, no remote note is created for a new note, and nothing is saved.

#### Scenario: AC-074 Draft keeps formatting
- **WHEN** the user leaves the editor or the app restarts with unsaved formatted text and the local draft is persisted
- **THEN** returning to the note recovers the draft with its text and formatting.

#### Scenario: AC-075 Older drafts still open
- **GIVEN** a local draft written before this change
- **WHEN** the same account returns to the note
- **THEN** the draft is recovered with its text and without formatting, and is not lost.

#### Scenario: AC-076 Draft persistence failure
- **WHEN** a draft containing formatting cannot be persisted
- **THEN** the editor follows AC-037, AC-038 and AC-039 and keeps the formatted text visible.

### Requirement: FR-023 Keep formatting during conflict recovery
The apps SHALL show a conflicting draft with its formatting, read-only, during conflict recovery, and SHALL NOT merge it with the latest saved version automatically.

#### Scenario: AC-077 Formatted draft is shown read-only
- **WHEN** the user views a kept or conflicting draft that contains formatting
- **THEN** it is shown with its formatting, cannot be edited, and the formatting controls and history are disabled.

#### Scenario: AC-078 Copy draft copies plain text
- **WHEN** the user copies content from the draft into the latest saved version
- **THEN** the text is copied without formatting and nothing is merged or overwritten automatically.

#### Scenario: AC-079 Draft kept as history
- **WHEN** the conflicting draft becomes local history after the latest version is saved (AC-042)
- **THEN** its formatting remains stored with it.

### Requirement: FR-024 Bound and reset the edit history
The apps SHALL keep an edit history of body text and formatting for each editor session, limited to the latest 100 steps, and SHALL clear it when the note is reopened, when the editor switches to the latest saved version after a conflict, and when the editor replaces its content with a newer saved version.

#### Scenario: AC-080 Typing merges into one step
- **WHEN** the user types characters less than one second apart
- **THEN** they form one history step, and a formatting change, a paste or a deletion starts a new step.

#### Scenario: AC-081 Limit of 100 steps
- **WHEN** more than 100 steps have been made in one session
- **THEN** Undo can reverse only the latest 100 and then becomes disabled.

#### Scenario: AC-082 History resets
- **WHEN** the note is reopened, the user switches to the latest saved version after a conflict, or the editor replaces its content with a newer saved version
- **THEN** Undo and Redo become disabled until a new edit is made.

#### Scenario: AC-083 History needs an editable note
- **WHEN** the note is read-only, or conflict recovery is shown
- **THEN** Undo and Redo are disabled and no history is applied.

### Requirement: FR-025 Show the editor status in the top bar
The apps SHALL show at most one editor status at a time, as one line of short text with a small icon in the top bar between Back and More, and SHALL NOT show any status above the title or anywhere else that moves the title or body. The statuses are "Saving…" while a local write is in progress, "Pending sync" once the draft is saved on this device, "Read-only" for a note the user cannot edit, and "Editing unavailable" for a note whose content cannot be edited safely.

#### Scenario: AC-090 Status never moves the note
- **WHEN** a status appears, changes or disappears: "Saving…" and "Pending sync" while the user types or the note is saved, "Read-only" or "Editing unavailable" as the note opens or its access changes
- **THEN** it is shown in the top bar between Back and More, and the position of the title and the body, and their scroll position, does not change.

#### Scenario: AC-091 Back and More stay in place
- **WHEN** a status is present, absent or changes
- **THEN** Back and More keep their position, size and touch targets, and the status never covers or pushes them.

#### Scenario: AC-092 Long status text
- **WHEN** a status text is longer than the space between Back and More, because of a long translation, a large text size or a narrow screen
- **THEN** it stays on one line and is cut with an ellipsis, it does not wrap or overlap Back or More, and a screen reader still reads the full wording.

#### Scenario: AC-093 Status is truthful
- **WHEN** a local write is in progress, succeeds or fails
- **THEN** "Saving…" is shown only while a local write is in progress, "Pending sync" (saved on this device, sync pending) only after the draft is durably stored, and neither is shown when the write failed; the failure is shown as FR-026 describes.

#### Scenario: AC-094 Status changes are announced politely
- **GIVEN** a screen reader is on
- **WHEN** the status reaches the settled state "Pending sync"
- **THEN** its full wording, "Saved on this device, pending sync", is announced once without moving the reader's focus and without interrupting typing or dictation (a polite live region on Android, a polite announcement on iOS).
- **AND** the saving state is not announced, and the status is exposed as plain text named by its full wording in the reading order between Back and More.

#### Scenario: AC-095 Nothing to show
- **WHEN** no edit has been made on an editable note, or the note is loading, failed to load, or in conflict recovery
- **THEN** no status is shown and the top bar looks as it does without one.

#### Scenario: AC-096 Status with the keyboard open
- **WHEN** the keyboard is open and the body or the title is focused
- **THEN** the top bar and its status stay visible and in place, and the toolbar or format row stays above the keyboard as AC-030 states.

#### Scenario: AC-107 Read-only and unsupported statuses
- **GIVEN** a note the user cannot edit (AC-014) or whose content cannot be edited safely (AC-028)
- **WHEN** the note is shown
- **THEN** from the first frame the note is shown, the top bar between Back and More shows "Read-only" (no edit permission) or "Editing unavailable" (unsupported content) with a small icon, as plain text that is not a control: it cannot be focused or tapped and starts no action.
- **AND** the status does not appear, change or disappear while the user scrolls or selects text, nothing is shown for these notes above the title or as a banner, and the title and body do not move because of it.

#### Scenario: AC-108 One status at a time, by precedence
- **WHEN** more than one state could show a status
- **THEN** the top bar shows exactly one, chosen in this order: "Read-only" when the user cannot edit the note, even if its content is also unsupported; otherwise "Editing unavailable" when its content is unsupported; otherwise, for an editable note, "Saving…" or "Pending sync" as the draft state says, or no status (AC-095, AC-100).
- **AND** a read-only note and a note with unsupported content cannot be edited, so no draft status is shown for them; when a note becomes read-only while it is open, "Read-only" replaces any draft status at once.

#### Scenario: AC-109 Information-only statuses are exposed and announced
- **GIVEN** a screen reader is on
- **WHEN** "Read-only" or "Editing unavailable" first appears, as the note opens or later when the note becomes read-only
- **THEN** it is exposed as plain text in the reading order between Back and More, named by its full wording ("Read-only"; "Editing unavailable for this note."), and announced once, politely, without moving the reader's focus (a polite live region on Android, a polite announcement on iOS).
- **AND** scrolling, selecting text, rotating the device or changing the text size does not announce it again.

### Requirement: FR-026 Keep draft-not-saved in a fixed banner and the other failures in dialogs
The apps SHALL show "Draft not saved locally", with Retry, in an inline banner at a fixed position directly below the top bar, SHALL keep save failure, local draft persistence failure on leaving and conflict in their approved dialogs, and SHALL NOT show the read-only and unsupported-content messages as banners (FR-025 shows them in the top bar).

#### Scenario: AC-098 Draft not saved locally
- **WHEN** the local draft cannot be persisted while the user edits
- **THEN** a banner directly below the top bar, between it and the title, shows that the draft was not saved locally with a Retry action that retries persisting the current text, and no draft status is shown in the top bar.
- **AND** the banner appears once per failure, never while writes succeed, takes no focus from the field being edited, keeps the selection and keeps the edited text visible, and is removed when the draft is persisted.

#### Scenario: AC-099 Dialogs are unchanged
- **WHEN** a save fails or its outcome is unknown, a draft cannot be persisted on leaving, or the service reports a conflict
- **THEN** the editor shows the dialogs and choices of AC-020, AC-037–AC-039 and AC-025 as before this change.

#### Scenario: AC-100 No draft status while a banner or dialog applies
- **WHEN** the draft-not-saved banner or a dialog applies
- **THEN** the top bar shows no draft status ("Saving…" or "Pending sync"), and the draft status returns when the state is resolved and a draft is stored.

#### Scenario: AC-101 Banner is announced
- **GIVEN** a screen reader is on
- **WHEN** the draft-not-saved banner appears
- **THEN** its text is announced once, assertively because user text is at risk, and the announcement does not take focus from the field being edited.

#### Scenario: AC-102 Banner text wraps
- **WHEN** the draft-not-saved banner message is longer than the screen width, or the text size is large
- **THEN** it wraps to as many lines as needed and is never cut, and the title and body stay reachable by scrolling.

### Requirement: FR-027 Share one shimmer component
The apps SHALL provide the shimmer used for loading placeholders as one shared component per platform, listed in the design system registry, and SHALL use it for the editor's loading skeleton and the Home folder strip without changing Home.

#### Scenario: AC-103 One shared shimmer
- **WHEN** the editor loading skeleton and the Home folder-strip placeholders are shown
- **THEN** both use the same shared shimmer on each platform, with the same sweep and timing, and no separate copy of the Home shimmer remains.

#### Scenario: AC-104 Home loading is unchanged
- **WHEN** Home loads its folders and notes
- **THEN** the folder-strip placeholders look and behave as they did before this change (four placeholders of the same size, shape and colors, the same motion and timing, hidden from accessibility), and AC-012, AC-016 and AC-019 of Home still hold.

#### Scenario: AC-105 Reduced motion applies everywhere
- **WHEN** the operating system setting that reduces or removes animation is on
- **THEN** every use of the shared shimmer, the editor skeleton and the Home placeholders, shows its static look without animation, as Home does today on each platform.

### Requirement: FR-028 Preserve inline formulas
The apps SHALL retain formula source and rendered meaning in saved notes and recoverable drafts across Android and iOS, while protecting unsupported expressions from destructive changes.

#### Scenario: AC-110 Save and cross-platform reopen
- **WHEN** a note containing a supported formula is saved and reopened on either platform
- **THEN** its source and rendered meaning are retained and the formula remains editable with permission.

#### Scenario: AC-111 Recover a draft
- **WHEN** an unsaved draft with a formula is recovered after leaving or restarting
- **THEN** its formula source and rendered meaning are retained, subject to existing draft failure and conflict recovery rules.

#### Scenario: AC-112 Read-only formula
- **WHEN** a read-only note contains supported formulas
- **THEN** formulas are rendered and cannot be changed.

#### Scenario: AC-113 Unsupported expression
- **WHEN** a note contains an unsupported expression
- **THEN** an editable note remains editable around the formula, and saving, reopening, draft recovery and sync preserve the unsupported formula's original data unchanged.
- **AND** the formula is shown as unavailable with its source accessible, and it is protected from modification while surrounding content is edited.
- **AND** explicit selection and deletion of that formula removes it as one unit and can be undone. Ordinary edits outside the formula do not remove or alter it.

### Requirement: FR-029 Follow and remove a link
The apps SHALL show an internal link label in link style and let the user open its target or remove the link.

#### Scenario: AC-135 Tap in an editable note
- **WHEN** the user taps a link label in an editable note
- **THEN** the cursor is placed there and Open and Remove link are offered.

#### Scenario: AC-136 Open the target
- **WHEN** the user chooses Open
- **THEN** the target note opens in the editor, and Back returns to the note that holds the link with its edits kept as on leaving the editor.

#### Scenario: AC-137 Remove the link
- **WHEN** the user chooses Remove link
- **THEN** the label text and its marks stay and it is no longer a link.

#### Scenario: AC-138 Tap in a read-only note
- **WHEN** the user taps a link label in a read-only note or during conflict recovery
- **THEN** the target opens directly and the note is not changed.

#### Scenario: AC-141 Screen reader in a read-only note
- **GIVEN** a screen reader is on, in a read-only note or in the draft shown during conflict recovery
- **WHEN** the screen reader reaches a link
- **THEN** each link is announced as a link with its label
- **AND** activating it opens the target as AC-138 does, with the unavailable messages of AC-139 and AC-140.

### Requirement: FR-030 Keep links to unavailable notes
The apps SHALL keep a link whose target cannot be opened, and tell the user when they try to open it.

#### Scenario: AC-139 Target archived, deleted or no longer shared
- **WHEN** the user opens a link whose target the account can no longer open
- **THEN** a "Note unavailable" message is shown, the editor stays on the current note, and the label and stored link are unchanged.

#### Scenario: AC-140 Target cannot be checked
- **WHEN** the target cannot be loaded because of a connection or service failure
- **THEN** the app says the note could not be opened, so it is not reported as unavailable, and the link is unchanged.

### Requirement: FR-031 Turn lines into checklist items
The apps SHALL let the user turn lines of an editable note into checklist items, and back into plain lines, with the toolbar's Checklist tool.

#### Scenario: AC-142 Turn lines into items
- **WHEN** the user chooses Checklist and at least one line touched by the cursor or selection is not an item
- **THEN** every touched line, blank lines included, is an item, new items are unticked, and lines that already were items keep their tick.
- **AND** the text, marks, links, formulas, selection, focus and keyboard are unchanged.

#### Scenario: AC-143 Turn items back into text
- **WHEN** the user chooses Checklist and every touched line is an item
- **THEN** each becomes a plain line with its text, marks, links and formulas, and its tick is discarded.

#### Scenario: AC-144 Tool shows its state
- **WHEN** every line touched by the cursor or selection is an item
- **THEN** the Checklist tool shows as active, otherwise as inactive, and a screen reader announces its name and that state.

### Requirement: FR-032 Tick checklist items
The apps SHALL show each item with a checkbox before its text and let the user tick and untick it in an editable note.

#### Scenario: AC-145 Tick an item
- **WHEN** the user taps the checkbox of an unticked item
- **THEN** the checkbox is filled with a check mark, the item's text is shown dimmed and struck through, and the item keeps its place.
- **AND** the cursor and selection do not move, and the keyboard neither opens nor closes.

#### Scenario: AC-146 Untick an item
- **WHEN** the user taps the checkbox of a ticked item
- **THEN** the item is unticked and its text is shown with its own marks again, a Strikethrough mark included.

#### Scenario: AC-147 Tick styling is not a mark
- **WHEN** the cursor is in a ticked item
- **THEN** the format row shows only the text's own marks as active, and saving adds no mark to the text.

#### Scenario: AC-148 Read-only checklist
- **WHEN** a note with items is read-only, or a draft with items is shown during conflict recovery
- **THEN** the items show their checkboxes and ticks, and the checkboxes cannot be changed.

#### Scenario: AC-149 Checkbox and screen reader
- **WHEN** a screen reader reaches an item's checkbox
- **THEN** it is announced as a checkbox with the item's text and whether it is ticked, and can be activated in an editable note and is announced as disabled otherwise.

### Requirement: FR-033 Edit checklist items
The apps SHALL continue and end a checklist as the user types.

#### Scenario: AC-150 Enter adds an item
- **WHEN** the user presses Enter in an item that has text
- **THEN** the item splits at the cursor: the text before it stays in the item with its tick, and the text after it is in a new unticked item below, which has the cursor.
- **AND** with the cursor at the very start, a blank unticked item is added above and the item keeps its text and tick.

#### Scenario: AC-151 Enter on a blank item
- **WHEN** the user presses Enter in an item without text
- **THEN** it becomes a plain blank line, no line is added, and the cursor stays on it.

#### Scenario: AC-152 Backspace at the start
- **WHEN** the cursor is at the start of an item, with nothing selected, and the user presses Backspace, also when it is the first line of the note
- **THEN** the item becomes a plain line with its text, and it is not joined to the line above.

#### Scenario: AC-153 Joined lines
- **WHEN** an edit joins lines, by deleting a selection across them or by Backspace at the start of a plain line
- **THEN** the joined line is what the first of those lines was: an item with its tick, or a plain line.

#### Scenario: AC-154 Pasted lines
- **WHEN** the user pastes several lines into an item
- **THEN** the first pasted line joins the item and each further line is a new unticked item, as plain text.

### Requirement: FR-034 Keep checklists in history, notes and drafts
The apps SHALL treat checklist changes as edits of the note body and keep items and ticks wherever the body is kept.

#### Scenario: AC-155 One history step
- **WHEN** the user converts lines, ticks or unticks an item, or ends an item with Enter or Backspace, and then chooses Undo
- **THEN** the whole change is reverted in one step, and Redo applies it again.

#### Scenario: AC-156 Checklist change is saved
- **WHEN** the user changes only a tick or only converts lines
- **THEN** the note shows the same pending, saved and error states as for a text change, and the change is saved or retried like one.

#### Scenario: AC-157 Same checklist on both platforms
- **WHEN** a note with items is saved and reopened on either platform
- **THEN** the same lines are items with the same ticks, text, marks, links and formulas, and the note stays editable.

#### Scenario: AC-158 Drafts keep items
- **WHEN** unsaved items are recovered from a local draft, or kept or shown during conflict recovery
- **THEN** the items and their ticks are kept.
- **AND** a draft written before this change opens with its text as plain lines.

#### Scenario: AC-159 Plain notes save as before
- **WHEN** an edited note has no items and is saved
- **THEN** its stored content is exactly what the editor stored before this change.

### Requirement: FR-035 Choose a line's block type
The apps SHALL let the user set the block type of lines in an editable note with the toolbar's Add tool.

#### Scenario: AC-160 Open the blocks panel
- **WHEN** the user chooses Add
- **THEN** the keyboard is hidden and a panel opens below the toolbar, with tiles in two columns under "Basic blocks": Text, Heading 1, Heading 2, Heading 3, Heading 4, Bulleted list, Numbered list, To-do list, Toggle list, Callout and Quote.
- **AND** the panel scrolls to an "Advanced blocks" section, and Add shows that the panel is open.

#### Scenario: AC-161 Apply a type
- **WHEN** the user chooses a basic block tile
- **THEN** every line touched by the cursor or selection, blank lines included, takes that type and the panel closes.
- **AND** the text, marks, links, formulas and selection are unchanged, and focus and keyboard return to what they were before Add.
- **AND** a line that was a to-do loses its tick when it takes another type.

#### Scenario: AC-162 Close the panel
- **WHEN** the panel is open and the user chooses Add again, presses Back, taps the note's text or chooses another tool
- **THEN** the panel closes and no block changes; Back stays in the editor, a tap on the text places the cursor, and the other tool acts.

#### Scenario: AC-187 Offer advanced blocks
- **WHEN** the panel shows Advanced blocks
- **THEN** Code, Mermaid and Web bookmark are enabled. The tiles act as `code-blocks.md#FR-001`, `mermaid-diagrams.md#FR-001` and `web-bookmarks.md#FR-003` specify. Bar chart, Line chart and Pie chart are visible, announced as disabled and cannot change the note.

#### Scenario: AC-163 Add unavailable
- **WHEN** the note is read-only or in conflict recovery, or the cursor or selection is in code or Mermaid source
- **THEN** Add is disabled.

#### Scenario: AC-188 Open the Web bookmark editor
- **WHEN** the user chooses the Web bookmark tile in an editable note
- **THEN** the blocks panel closes and the address editor opens. The note changes only after a successful bookmark submission.

### Requirement: FR-036 Show each block type
The apps SHALL draw each line according to its block type, keeping its text marks, links and formulas.

#### Scenario: AC-164 Headings
- **WHEN** a note has Heading 1 to Heading 4 lines
- **THEN** each level is larger or heavier than the next and than Body, and no mark is added to the text.

#### Scenario: AC-165 Lists
- **WHEN** a note has bulleted and numbered lines
- **THEN** each shows its bullet or number before its text, and wrapped text aligns with the text.
- **AND** consecutive numbered lines count up from 1, and numbering starts again at 1 after any other line.

#### Scenario: AC-166 Quote and callout
- **WHEN** a note has quote and callout lines
- **THEN** a quote shows a bar beside its text and a callout shows an information icon on a highlighted background, consecutive lines of one of these types reading as one block.

#### Scenario: AC-167 Screen reader
- **WHEN** a screen reader reads a line that is not Body
- **THEN** its block type is conveyed with its text.

### Requirement: FR-037 Edit typed lines
The apps SHALL continue and end block types as the user types.

#### Scenario: AC-168 Enter after a heading or toggle
- **WHEN** the user presses Enter at the end of a heading or an open toggle that has text
- **THEN** the new line is Body and has the cursor.
- **AND** Enter inside its text keeps the type on the first part and makes the rest Body; Enter at its very start adds a blank Body line above.

#### Scenario: AC-169 Enter continues a block
- **WHEN** the user presses Enter in a bulleted, numbered, to-do, quote or callout line that has text
- **THEN** the line splits and the new line has the same type, a to-do being unticked as AC-150 describes.

#### Scenario: AC-170 Enter on a blank typed line
- **WHEN** the user presses Enter in a line without text that is not Body
- **THEN** it becomes Body, no line is added, and the cursor stays on it.

#### Scenario: AC-171 Backspace at the start
- **WHEN** the cursor is at the start of a line that is not Body, with nothing selected, and the user presses Backspace, also on the first line
- **THEN** the line becomes Body with its text and is not joined to the line above.

#### Scenario: AC-172 Joined lines
- **WHEN** an edit joins lines
- **THEN** the joined line keeps the type of the first of them.

#### Scenario: AC-173 Pasted lines
- **WHEN** the user pastes several lines into a typed line
- **THEN** the first joins it, and each further line takes the same type for a list, to-do, quote or callout, and is Body for a heading or toggle.

### Requirement: FR-038 Open and close toggle lines
The apps SHALL let the user collapse a toggle line to hide the Body lines that follow it, up to the next line that is not Body.

#### Scenario: AC-174 Collapse
- **WHEN** the user taps the arrow of an open toggle
- **THEN** the following Body lines, blank ones included, are hidden and the arrow shows closed; the toggle's own text stays visible.

#### Scenario: AC-175 Expand
- **WHEN** the user taps the arrow of a closed toggle
- **THEN** the hidden lines return unchanged and the arrow shows open.

#### Scenario: AC-176 Nothing below
- **WHEN** a toggle has no Body line after it
- **THEN** tapping the arrow changes only the arrow.

#### Scenario: AC-177 Enter on a closed toggle
- **WHEN** the user presses Enter at the end of a closed toggle that has text
- **THEN** the toggle opens and a new Body line with the cursor is added directly below it.

#### Scenario: AC-178 Hidden lines are not changed unseen
- **WHEN** an edit, such as Backspace at the start of the line after a closed toggle's hidden lines, a selection that spans them or a paste, would change or join hidden text
- **THEN** the toggle opens first and nothing is deleted by that keystroke.
- **AND** changing a closed toggle to another type shows its lines.

#### Scenario: AC-179 Read-only toggle
- **WHEN** a note is read-only and the user taps a toggle's arrow
- **THEN** it opens or closes on screen and the stored note is unchanged.

#### Scenario: AC-180 State is kept
- **WHEN** an editable note is saved and reopened
- **THEN** each toggle is open or closed as the user left it.

### Requirement: FR-039 Keep block types in history, notes and drafts
The apps SHALL treat block changes as edits of the note body and keep block types wherever the body is kept.

#### Scenario: AC-181 One history step
- **WHEN** the user applies a type, opens or closes a toggle, or ends a type with Enter or Backspace, and then chooses Undo
- **THEN** the whole change is reverted in one step, and Redo applies it again.

#### Scenario: AC-182 Block change is saved
- **WHEN** the user changes only a type or a toggle's state in an editable note
- **THEN** it is saved, retried and reported like a text change.

#### Scenario: AC-183 Same blocks on both platforms
- **WHEN** a note with these types is saved and reopened on either platform
- **THEN** the same lines have the same types, ticks, toggle states, text, marks, links and formulas, and the note stays editable.

#### Scenario: AC-184 Drafts keep types
- **WHEN** unsaved content is recovered from a draft, or kept or shown during conflict recovery
- **THEN** its types and toggle states are kept.
- **AND** a draft written before this change opens as it did.

#### Scenario: AC-185 Other notes save as before
- **WHEN** an edited note has only Body and to-do lines
- **THEN** its stored content is exactly what the editor stored before this change.

#### Scenario: AC-186 Older heading
- **WHEN** a note holds a block of the older type "heading"
- **THEN** it opens editable as Heading 1, and a saved edit stores it as Heading 1.
