# Note Editor — delta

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
