# Note Editor — delta

## ADDED Requirements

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

## MODIFIED Requirements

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

### Requirement: FR-017 Protect unsupported content and limit the toolbar actions
The apps SHALL protect unsupported or ambiguous content from modification, and show the bottom toolbar with only Format, Undo and Redo able to act and the remaining actions disabled.

#### Scenario: AC-028 Unsupported document
- **WHEN** an existing document contains rich, unknown, malformed or ambiguous content that cannot be safely edited without loss, including a link, an inline mention, a mark other than bold, italic, underline, strikethrough or code, a checked block or a block that is not a paragraph
- **THEN** it is read-only, its original content is preserved, and the user is informed that editing is unavailable by the top-bar status "Editing unavailable" of AC-107.

#### Scenario: AC-029 Toolbar actions
- **WHEN** the editor shows its bottom toolbar
- **THEN** Add, Checklist, Link, Mention, Comment and Smile are visible and disabled and cannot change the note.
- **AND** Format is enabled for an editable note and Undo and Redo are enabled as FR-009 describes, and in a read-only note or during conflict recovery all nine tools are disabled.

#### Scenario: AC-030 Keyboard
- **WHEN** the software keyboard is visible and the body is focused
- **THEN** the bottom toolbar, or the format row when it is open, stays directly above the keyboard.
- **AND** when the title is focused and the keyboard is visible the toolbar is dismissed, and it returns when the keyboard is hidden.

#### Scenario: AC-040 Edit supported content
- **GIVEN** the user has full access to an existing note
- **WHEN** its content is empty, text that is not a JSON object or array, or a version-1 document whose blocks are unchecked paragraphs whose children carry formulas, including unsupported expressions that can be preserved unchanged, or text and marks limited to bold, italic, underline, strikethrough and code
- **THEN** it opens editable and shows its text line by line with its formatting.
- **AND** content that begins like a JSON object or array but cannot be read as one, or has anything else that cannot be preserved safely, including an unrecognized block or child, any other mark, a repeated or non-text mark entry or a line break inside a span, stays read-only.

#### Scenario: AC-041 Save supported content
- **WHEN** an edit to an editable note is saved
- **THEN** it is stored as a version-1 document of paragraphs, keeping the identity of each paragraph that was not removed.
- **AND** opening a note without editing it never rewrites its stored content.


### Requirement: FR-019 Open the text-format row
The apps SHALL open a text-format row from the toolbar's Format tool in an editable note, offering Body, bold, italic, underline, strikethrough, link, inline code, formula and collapse controls, of which link is visible and disabled and formula is enabled.

#### Scenario: AC-058 Open the row
- **GIVEN** an editable note whose body is focused
- **WHEN** the user chooses Format on the toolbar
- **THEN** a format row replaces the toolbar tools and shows, in order, Body, bold, italic, underline, strikethrough, link, inline code, formula and collapse.
- **AND** the keyboard stays open and the selection or cursor in the body is unchanged.

#### Scenario: AC-059 Link stays disabled
- **WHEN** the format row is shown
- **THEN** link is visible and disabled and cannot change the note; formula is enabled for an editable note.

#### Scenario: AC-060 Controls keep focus
- **WHEN** the user uses any enabled format row control
- **THEN** the body keeps focus, the keyboard stays open and the selection is not lost or moved, except where the control's own scenario says otherwise.

#### Scenario: AC-061 Collapse
- **WHEN** the user chooses collapse in the format row
- **THEN** the toolbar tools return and the body keeps its focus, keyboard and selection.

#### Scenario: AC-062 Row follows access
- **WHEN** the note becomes read-only, or conflict recovery begins, while the format row is shown
- **THEN** every format row control becomes disabled and the note is not changed.
