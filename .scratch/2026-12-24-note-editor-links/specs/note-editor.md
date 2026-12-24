# Note Editor — delta

## ADDED Requirements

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

### Requirement: FR-030 Keep links to unavailable notes
The apps SHALL keep a link whose target cannot be opened, and tell the user when they try to open it.

#### Scenario: AC-139 Target archived, deleted or no longer shared
- **WHEN** the user opens a link whose target the account can no longer open
- **THEN** a "Note unavailable" message is shown, the editor stays on the current note, and the label and stored link are unchanged.

#### Scenario: AC-140 Target cannot be checked
- **WHEN** the target cannot be loaded because of a connection or service failure
- **THEN** the app says the note could not be opened, so it is not reported as unavailable, and the link is unchanged.

## MODIFIED Requirements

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

### Requirement: FR-017 Protect unsupported content and limit the toolbar actions
The apps SHALL protect unsupported or ambiguous content from modification, and show the bottom toolbar with only Format, Link, Undo and Redo able to act and the remaining actions disabled.

#### Scenario: AC-028 Unsupported document
- **WHEN** an existing document contains rich, unknown, malformed or ambiguous content that cannot be safely edited without loss, including a web link, an inline mention, a mark other than bold, italic, underline, strikethrough or code, a checked block or a block that is not a paragraph
- **THEN** it is read-only, its original content is preserved, and the user is informed that editing is unavailable by the top-bar status "Editing unavailable" of AC-107.

#### Scenario: AC-029 Toolbar actions
- **WHEN** the editor shows its bottom toolbar
- **THEN** Add, Checklist, Mention, Comment and Smile are visible and disabled and cannot change the note.
- **AND** Format is enabled for an editable note, Link is enabled as AC-124 and AC-128 describe, and Undo and Redo are enabled as FR-009 describes, and in a read-only note or during conflict recovery all nine tools are disabled.

#### Scenario: AC-030 Keyboard
- **WHEN** the software keyboard is visible and the body is focused
- **THEN** the bottom toolbar, or the format row when it is open, stays directly above the keyboard.
- **AND** when the title is focused and the keyboard is visible the toolbar is dismissed, and it returns when the keyboard is hidden.

#### Scenario: AC-040 Edit supported content
- **GIVEN** the user has full access to an existing note
- **WHEN** its content is empty, text that is not a JSON object or array, or a version-1 document whose blocks are unchecked paragraphs whose children carry formulas, including unsupported expressions that can be preserved unchanged, or text and marks limited to bold, italic, underline, strikethrough and code, including text that carries an internal note link
- **THEN** it opens editable and shows its text line by line with its formatting.
- **AND** content that begins like a JSON object or array but cannot be read as one, or has anything else that cannot be preserved safely, including an unrecognized block or child, any other mark, a repeated or non-text mark entry or a line break inside a span, stays read-only.

#### Scenario: AC-041 Save supported content
- **WHEN** an edit to an editable note is saved
- **THEN** it is stored as a version-1 document of paragraphs, keeping the identity of each paragraph that was not removed.
- **AND** opening a note without editing it never rewrites its stored content.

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

#### Scenario: AC-060 Controls keep focus
- **WHEN** the user uses any enabled format row control
- **THEN** the body keeps focus, the keyboard stays open and the selection is not lost or moved, except where the control's own scenario says otherwise.

#### Scenario: AC-061 Collapse
- **WHEN** the user chooses collapse in the format row
- **THEN** the toolbar tools return and the body keeps its focus, keyboard and selection.

#### Scenario: AC-062 Row follows access
- **WHEN** the note becomes read-only, or conflict recovery begins, while the format row is shown
- **THEN** every format row control becomes disabled and the note is not changed.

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
