# Note Editor — delta

## ADDED Requirements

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

## MODIFIED Requirements

### Requirement: FR-017 Protect unsupported content and limit the toolbar actions
The apps SHALL protect unsupported or ambiguous content from modification, and show the bottom toolbar with only Format, Checklist, Link, Undo and Redo able to act and the remaining actions disabled.

#### Scenario: AC-028 Unsupported document
- **WHEN** an existing document contains rich, unknown, malformed or ambiguous content that cannot be safely edited without loss, including a web link, an inline mention, a mark other than bold, italic, underline, strikethrough or code, a checked paragraph or a block that is neither a paragraph nor a checklist item
- **THEN** it is read-only, its original content is preserved, and the user is informed that editing is unavailable by the top-bar status "Editing unavailable" of AC-107.

#### Scenario: AC-029 Toolbar actions
- **WHEN** the editor shows its bottom toolbar
- **THEN** Add, Mention, Comment and Smile are visible and disabled and cannot change the note.
- **AND** Format and Checklist are enabled for an editable note, Link is enabled as AC-124 and AC-128 describe, and Undo and Redo are enabled as FR-009 describes, and in a read-only note or during conflict recovery all nine tools are disabled.

#### Scenario: AC-030 Keyboard
- **WHEN** the software keyboard is visible and the body is focused
- **THEN** the bottom toolbar, or the format row when it is open, stays directly above the keyboard.
- **AND** when the title is focused and the keyboard is visible the toolbar is dismissed, and it returns when the keyboard is hidden.

#### Scenario: AC-040 Edit supported content
- **GIVEN** the user has full access to an existing note
- **WHEN** its content is empty, text that is not a JSON object or array, or a version-1 document whose blocks are unchecked paragraphs or ticked or unticked checklist items, whose children carry formulas, including unsupported expressions that can be preserved unchanged, or text and marks limited to bold, italic, underline, strikethrough and code, including text that carries an internal note link
- **THEN** it opens editable and shows its text line by line with its formatting and checkboxes.
- **AND** content that begins like a JSON object or array but cannot be read as one, or has anything else that cannot be preserved safely, including an unrecognized block or child, any other mark, a repeated or non-text mark entry or a line break inside a span, stays read-only.

#### Scenario: AC-041 Save supported content
- **WHEN** an edit to an editable note is saved
- **THEN** it is stored as a version-1 document of paragraphs and checklist items, keeping the identity of each line that was not removed, also when it changes between the two.
- **AND** opening a note without editing it never rewrites its stored content.
