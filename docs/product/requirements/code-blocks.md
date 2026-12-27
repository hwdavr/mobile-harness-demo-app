# Code Blocks

**Capability ID**: `code-blocks`
**Updated**: 2026-12-27

> Approved by the user on 2026-11-30. Reconstructed from Android source; consult the product tracker for feature review status and verification limits.

## User goal

Include readable code snippets in notes.

## Requirements

### Requirement: FR-001 Edit code in a dedicated block
The apps SHALL let the user add a dedicated code block to an editable note with the Code tile of the blocks panel, without moving or losing existing text.

#### Scenario: AC-001 Edit code in a dedicated block
- **WHEN** the user chooses Code from Advanced blocks and enters a snippet
- **THEN** the snippet and language are retained with the note.

#### Scenario: AC-037 Line with text
- **GIVEN** the cursor is in a line that has text
- **WHEN** the user chooses Code
- **THEN** the panel closes, an empty code block is added directly after that line with the cursor in it and the keyboard shown, and the line is unchanged.

#### Scenario: AC-038 Blank line
- **GIVEN** the cursor is on a blank line
- **WHEN** the user chooses Code
- **THEN** that line is replaced by an empty code block with the cursor in it.

#### Scenario: AC-039 Selection
- **GIVEN** a selection in text lines
- **WHEN** the user chooses Code
- **THEN** an empty code block is added after the last line the selection touches, and no selected text is changed.

#### Scenario: AC-040 Closed toggle
- **GIVEN** the cursor is in a closed toggle that has text
- **WHEN** the user chooses Code
- **THEN** the toggle opens and the code block is added directly below the toggle's line.

### Requirement: FR-002 Select syntax highlighting
The apps SHALL let the user choose a code block's language from Plain Text, Kotlin, Swift, Java, JavaScript, Python, JSON, Shell, TypeScript, HTML, CSS, SQL, C, C++, Go and Rust, and SHALL highlight the code for that language.

#### Scenario: AC-002 Select syntax highlighting
- **WHEN** the user chooses a supported language
- **THEN** the card displays that language with line numbers and language-specific highlighting where supported.

#### Scenario: AC-041 Languages offered
- **WHEN** the user opens a code block's language choice in an editable note
- **THEN** exactly the sixteen languages above are offered, the current one is shown as chosen, and leaving without a choice changes nothing.

#### Scenario: AC-042 Plain Text
- **WHEN** a block's language is Plain Text
- **THEN** its code is shown without highlighting.

#### Scenario: AC-043 Highlighting follows typing
- **WHEN** the user edits highlighted code
- **THEN** the colours follow the new text, the text and cursor are not changed by highlighting, and typing does not wait for it.

#### Scenario: AC-044 Highlighting fails
- **WHEN** code cannot be highlighted
- **THEN** it is shown without highlighting and stays readable, editable and copyable.

#### Scenario: AC-045 Language of a new block
- **WHEN** a code block is added with Code
- **THEN** its language is Plain Text.

#### Scenario: AC-056 Keyboard after the language choice
- **WHEN** the language choice closes, with or without a choice
- **THEN** the keyboard stays closed.

### Requirement: FR-003 Recover an unknown stored language
The apps SHALL show a code block whose language is unknown or missing as Plain Text without losing what was stored.

#### Scenario: AC-003 Recover an unknown stored language
- **WHEN** a previously saved code block declares an unknown language
- **THEN** the card uses Plain Text.
- **AND** the stored language is kept until the user chooses another one.

#### Scenario: AC-046 No stored language
- **WHEN** a previously saved code block declares no language
- **THEN** the card uses Plain Text and the block is editable as any other.

### Requirement: FR-004 Copy a snippet
The apps SHALL copy the whole text of a code block with the Copy option of its options sheet.

#### Scenario: AC-004 Copy a snippet
- **WHEN** the user chooses Copy in a block's options sheet, including in a read-only note
- **THEN** the sheet closes, the snippet is copied and the card shows feedback.

#### Scenario: AC-047 Exactly the code
- **WHEN** the copied snippet is pasted
- **THEN** it holds every line of the block, with indentation and blank lines, including parts scrolled out of view, and no line numbers or language name.

#### Scenario: AC-048 Feedback is announced
- **GIVEN** a screen reader is on
- **WHEN** the user copies a snippet
- **THEN** the feedback is announced once without moving the reader's focus.

#### Scenario: AC-049 Empty block
- **WHEN** the options of a code block that holds no text are open
- **THEN** Copy is disabled and the clipboard is unchanged.

### Requirement: FR-005 Delete an editable code block
The apps SHALL let the user delete a code block of an editable note with the Delete option of its options sheet, and SHALL NOT let any other editing action remove a code block.

#### Scenario: AC-005 Delete an editable code block
- **WHEN** the user deletes the block
- **THEN** it is removed from the document and stays removed after save.
- **AND** the text lines and other blocks around it are unchanged.

#### Scenario: AC-050 Delete and Undo
- **WHEN** the user chooses Delete in a block's options sheet
- **THEN** the sheet closes and the block is removed at once, without a confirmation.
- **AND** one Undo restores it in its place with its code and language.

#### Scenario: AC-051 No other way to delete
- **WHEN** the user presses Backspace or Delete, deletes or cuts a selection, or types or pastes over one
- **THEN** no code block is removed, also when all of its code was removed by editing inside it.
- **AND** only the Delete option of the block's sheet, or Undo of the step that added it, removes a block.

### Requirement: FR-006 Keep typed code as typed
The apps SHALL keep the text of a code block exactly as the user enters it, as plain text.

#### Scenario: AC-006 No automatic changes
- **WHEN** the user types in a code block
- **THEN** nothing is auto-capitalized or autocorrected, quotes and dashes are not replaced, and no character is added that the user did not enter.
- **AND** text entered through an input method or dictation is not lost.

#### Scenario: AC-007 Enter inside code
- **WHEN** the user presses Enter in a code block
- **THEN** the code gets a new line at the cursor, a blank one included, also on the last line; Enter never leaves the block.

#### Scenario: AC-008 Paste into code
- **WHEN** the user pastes text of one or more lines into a code block, copied in the app or elsewhere
- **THEN** it arrives as plain code lines in that block, with indentation and blank lines kept, and no block is added.

#### Scenario: AC-009 No formatting in code
- **WHEN** the cursor is in a code block
- **THEN** Undo and Redo are the only toolbar tools and formatting actions that work, so no text mark, link, formula or line type can be applied to the code.

#### Scenario: AC-010 Tools on selected code
- **WHEN** text is selected inside a code block
- **THEN** Undo and Redo are the only toolbar tools and formatting actions that work.

### Requirement: FR-007 Show code with line numbers
The apps SHALL show a code block as a card with numbered code lines that do not wrap.

#### Scenario: AC-011 Line numbers
- **WHEN** a code block is shown
- **THEN** each code line has its number, counting from 1 in that block, and an empty block shows line 1.

#### Scenario: AC-012 Long line
- **WHEN** a code line is wider than the card
- **THEN** it stays on one line and the code scrolls sideways inside the card.
- **AND** the card stays within the note's width and the rest of the note does not move sideways.

#### Scenario: AC-013 Large text
- **WHEN** the text size is large or the screen is narrow
- **THEN** the code, line numbers, language name, the more-options control and the options of its sheet stay readable and reachable, with nothing cut off for good.

#### Scenario: AC-014 Screen reader
- **GIVEN** a screen reader is on
- **WHEN** it reaches a code block
- **THEN** the block is announced as code with its language, its whole text can be read, and each control of the card has a name.

#### Scenario: AC-057 Dark theme
- **WHEN** a code block is shown in the dark theme
- **THEN** its code in every highlighting color, line numbers, language name and controls are readable against the card.

### Requirement: FR-008 Move between code and the surrounding text
The apps SHALL keep text lines and code blocks in one ordered note that the user can move between, and SHALL keep a selection inside one code block or inside one run of text lines between blocks.

#### Scenario: AC-015 Place the cursor
- **WHEN** the user taps in a code block or in a text line of an editable note
- **THEN** the cursor is placed there, the keyboard stays open if it was, and no block changes or moves.

#### Scenario: AC-016 Write around a code block
- **GIVEN** a code block with no text line below it, above it, or between it and another code block
- **WHEN** the user taps the empty space there in an editable note
- **THEN** a Body line with the cursor starts in that place.

#### Scenario: AC-017 A selection stays in one part
- **GIVEN** a note with code blocks
- **WHEN** the user selects in a code block or in a run of text lines between blocks, by gesture, selection handles, keyboard or Select All
- **THEN** the selection stays inside that block or that run of text lines and never reaches both text and code, or two blocks.
- **AND** Select All selects all the code of the block that holds the cursor, or otherwise all the text of the run of text lines that holds it; in a note without code blocks that is the whole body, as before this change.

#### Scenario: AC-036 Edit selected code
- **WHEN** the user deletes, cuts, types over or pastes over selected code, also when Select All selected it
- **THEN** the selected code is removed or replaced as in any text field, the block stays even when emptied, and one Undo restores the code.

#### Scenario: AC-019 Backspace at the start of a block
- **WHEN** the cursor is at the start of a code block's first line, with nothing selected, and the user presses Backspace, in an empty block or one with code
- **THEN** nothing changes.

#### Scenario: AC-020 Backspace on a blank line after a block
- **GIVEN** the Body line directly after a code block is blank
- **WHEN** the user presses Backspace on it
- **THEN** that line is removed, the cursor goes to the end of the code, and the block is unchanged.

#### Scenario: AC-021 Backspace on a text line after a block
- **GIVEN** the Body line directly after a code block has text
- **WHEN** the user presses Backspace at its start
- **THEN** nothing changes, and the text is not joined to the code.

#### Scenario: AC-022 Delete key next to a block
- **WHEN** the user presses the forward Delete key directly before a code block or at the end of its code
- **THEN** the block stays and no code or text is joined; only a blank Body line directly before the block is removed.

### Requirement: FR-009 Keep code blocks in history, notes and drafts
The apps SHALL treat code block changes as edits of the note body and keep code blocks wherever the body is kept.

#### Scenario: AC-023 History
- **WHEN** the user adds a code block, types in it or changes its language, and then chooses Undo
- **THEN** the change is reverted, typing grouped as `note-editor.md#AC-080` states, adding a block or changing a language being one step, and Redo applies it again.

#### Scenario: AC-024 Saved like text
- **WHEN** the user changes only a code block
- **THEN** the note shows the same pending, saved and error states as for a text change, and the change is saved or retried like one.

#### Scenario: AC-025 Same code on both platforms
- **WHEN** a note with code blocks is saved and reopened on either platform
- **THEN** each block is in the same place with the same text, character for character, and the same language, and the note stays editable.

#### Scenario: AC-026 Drafts and conflict recovery
- **WHEN** unsaved code is recovered from a local draft, or kept or shown during conflict recovery
- **THEN** its code blocks, text and languages are kept, and the draft shown during recovery offers Copy only for each block, as AC-053 states, and cannot be edited.
- **AND** a draft written before this change opens as it did.

#### Scenario: AC-027 Read-only note
- **WHEN** a note with code blocks is read-only
- **THEN** each block shows its language, line numbers and highlighting, long lines scroll sideways, and selecting and the Copy option work.
- **AND** the code and language cannot be changed, and Delete is not offered.

#### Scenario: AC-028 Code blocks stored earlier
- **WHEN** a saved note holds a code block whose content can be kept without loss
- **THEN** it opens editable with the block shown as a card, and opening it does not rewrite the stored note.

#### Scenario: AC-029 Code block that cannot be kept
- **WHEN** a code block carries anything that saving would lose, such as a text mark, a link, a formula or an unknown entry
- **THEN** the note is read-only as `note-editor.md#AC-028` states and its stored content is unchanged.

#### Scenario: AC-030 Notes without code
- **WHEN** an edited note has no code block and is saved
- **THEN** its stored content is exactly what the editor stored before this change.

#### Scenario: AC-031 Search and previews
- **WHEN** Home, Folders or the link picker searches or previews a note with code blocks
- **THEN** the code text is matched and previewed as plain text, and language names and line numbers are not.

### Requirement: FR-010 Copy and paste code as plain text
The apps SHALL give copied code as plain text wherever it is pasted, and SHALL NOT add a code block by pasting.

#### Scenario: AC-032 Paste into note text
- **GIVEN** the user copied or cut code: part of one block or its whole code, even one word
- **WHEN** the user pastes into a text line of an editable note
- **THEN** it arrives as plain text, with line breaks, indentation and blank lines kept, and no code block is added.

#### Scenario: AC-034 Paste outside the body
- **WHEN** copied code is pasted into the note title or another app
- **THEN** it is the same plain text.

#### Scenario: AC-035 Copy draft includes code
- **WHEN** the user copies content from the draft and pastes it into the latest saved version
- **THEN** the code is included as plain text, no code block is added, and nothing is merged or overwritten automatically.

### Requirement: FR-011 Offer code block actions in an options sheet
The apps SHALL give each code card a more-options control that opens a bottom sheet with the block's actions, in place of separate Copy and delete controls on the card.

#### Scenario: AC-052 Open the options
- **GIVEN** an editable note
- **WHEN** the user chooses the more-options control of a code block
- **THEN** a bottom sheet offers Copy and Delete for that block.
- **AND** the card itself keeps the language control and has no separate Copy or delete control.

#### Scenario: AC-053 Options that cannot edit
- **WHEN** the user opens the options of a code block in a read-only note or in the draft shown during conflict recovery
- **THEN** the sheet offers Copy only.

#### Scenario: AC-054 Dismiss without a choice
- **WHEN** the user closes the sheet without choosing an option
- **THEN** the note, the clipboard, the cursor and the selection are unchanged.

#### Scenario: AC-055 Keyboard after the options sheet
- **WHEN** the options sheet closes, with or without a choice
- **THEN** the keyboard stays closed.
