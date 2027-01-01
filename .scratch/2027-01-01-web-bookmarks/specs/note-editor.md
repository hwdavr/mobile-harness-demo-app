# Note Editor — delta

## MODIFIED Requirements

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
