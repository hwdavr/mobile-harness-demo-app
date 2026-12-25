# Document Blocks — delta

## MODIFIED Requirements

### Requirement: FR-001 Offer the basic block catalog
The app SHALL offer the basic and advanced block catalog, enabling the blocks it can edit.

#### Scenario: AC-001 Offer the basic block catalog
- **WHEN** the user opens the blocks panel
- **THEN** "Basic blocks" offers Text, headings 1–4, bulleted and numbered lists, to-do, toggle, callout and quote.
- **AND** "Advanced blocks" shows Code, Web bookmark, Mermaid, Bar chart, Line chart and Pie chart, disabled until each is delivered.

### Requirement: FR-002 Insert relative to focus
The app SHALL apply a chosen basic block type to the lines touched by the cursor or selection.

#### Scenario: AC-002 Insert relative to focus
- **WHEN** a block type is chosen
- **THEN** every touched line, a blank one included, takes that type, no line is added, and the panel closes.
