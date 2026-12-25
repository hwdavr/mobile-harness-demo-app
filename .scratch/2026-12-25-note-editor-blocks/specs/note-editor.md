# Note Editor — delta

## ADDED Requirements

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

#### Scenario: AC-187 Advanced blocks are not yet available
- **WHEN** the panel shows Advanced blocks
- **THEN** Code, Web bookmark, Mermaid, Bar chart, Line chart and Pie chart are visible, announced as disabled and cannot change the note.

#### Scenario: AC-163 Add unavailable
- **WHEN** the note is read-only or in conflict recovery
- **THEN** Add is disabled.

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

## MODIFIED Requirements

### Requirement: FR-004 Continue text formatting across a newline
The apps SHALL continue the marks active at the cursor onto the line created by Enter, whose block type follows FR-037.

#### Scenario: AC-004 Continue text formatting across a newline
- **WHEN** Enter splits a formatted text block
- **THEN** new typing on the new line carries the marks active at the cursor.

#### Scenario: AC-051 Split inside marked text
- **WHEN** Enter is pressed inside a marked span
- **THEN** both resulting lines keep that mark on their text.

### Requirement: FR-017 Protect unsupported content and limit the toolbar actions
The apps SHALL protect unsupported or ambiguous content from modification, and show the bottom toolbar with only Add, Format, Checklist, Link, Undo and Redo able to act and the remaining actions disabled.

#### Scenario: AC-028 Unsupported document
- **WHEN** an existing document contains rich, unknown, malformed or ambiguous content that cannot be safely edited without loss, including a web link, an inline mention, a mark other than bold, italic, underline, strikethrough or code, a ticked block that is not a to-do, or a block whose type is not one of the basic block types
- **THEN** it is read-only, its original content is preserved, and the user is informed that editing is unavailable by the top-bar status "Editing unavailable" of AC-107.

#### Scenario: AC-029 Toolbar actions
- **WHEN** the editor shows its bottom toolbar
- **THEN** Mention, Comment and Smile are visible and disabled and cannot change the note.
- **AND** Add, Format and Checklist are enabled for an editable note, Link is enabled as AC-124 and AC-128 describe, and Undo and Redo are enabled as FR-009 describes, and in a read-only note or during conflict recovery all nine tools are disabled.

#### Scenario: AC-030 Keyboard
- **WHEN** the software keyboard is visible and the body is focused
- **THEN** the bottom toolbar, or the format row when it is open, stays directly above the keyboard.
- **AND** when the title is focused and the keyboard is visible the toolbar is dismissed, and it returns when the keyboard is hidden.

#### Scenario: AC-040 Edit supported content
- **GIVEN** the user has full access to an existing note
- **WHEN** its content is empty, text that is not a JSON object or array, or a version-1 document whose blocks are of the basic block types, only a to-do being ticked, whose children carry formulas, including unsupported expressions that can be preserved unchanged, or text and marks limited to bold, italic, underline, strikethrough and code, including text that carries an internal note link
- **THEN** it opens editable and shows its text line by line with its formatting and block types.
- **AND** content that begins like a JSON object or array but cannot be read as one, or has anything else that cannot be preserved safely, including an unrecognized block or child, any other mark, a repeated or non-text mark entry or a line break inside a span, stays read-only.

#### Scenario: AC-041 Save supported content
- **WHEN** an edit to an editable note is saved
- **THEN** it is stored as a version-1 document of basic blocks, keeping the identity of each line that was not removed, also when its type changes.
- **AND** opening a note without editing it never rewrites its stored content.
