# Document Blocks

**Capability ID**: `document-blocks`
**Updated**: 2026-12-27

> Approved by the user on 2026-11-30. Reconstructed from Android source; consult the product tracker for feature review status and verification limits.

## User goal

Structure notes using content blocks.

## Requirements

### Requirement: FR-001 Offer the basic block catalog
The app SHALL offer the basic and advanced block catalog, enabling the blocks it can edit.

#### Scenario: AC-001 Offer the basic block catalog
- **WHEN** the user opens the blocks panel
- **THEN** "Basic blocks" offers Text, headings 1–4, bulleted and numbered lists, to-do, toggle, callout and quote.
- **AND** "Advanced blocks" shows Code, which is enabled, and Web bookmark, Mermaid, Bar chart, Line chart and Pie chart, disabled until each is delivered.

### Requirement: FR-002 Insert relative to focus
The app SHALL apply a chosen basic block type to the lines touched by the cursor or selection.

#### Scenario: AC-002 Insert relative to focus
- **WHEN** a block type is chosen
- **THEN** every touched line, a blank one included, takes that type, no line is added, and the panel closes.

### Requirement: FR-003 Dismiss without an insertion
The app SHALL dismiss without an insertion as described below.

#### Scenario: AC-003 Dismiss without an insertion
- **WHEN** the user taps outside the open panel or presses Back
- **THEN** the panel closes without inserting a block.

### Requirement: FR-004 Restore checklist and toggle state
The app SHALL restore checklist and toggle state as described below.

#### Scenario: AC-004 Restore checklist and toggle state
- **WHEN** a saved note with checked items or expanded toggles is reopened
- **THEN** the stored check and expansion states are restored.

### Requirement: FR-005 Read legacy text
The app SHALL read legacy text as described below.

#### Scenario: AC-005 Read legacy text
- **WHEN** a note contains legacy plain text instead of structured content
- **THEN** the text remains readable in the editor.

### Requirement: FR-006 Insert images and tables from the editor bar
The app SHALL insert images and tables from the editor bar as described below.

#### Scenario: AC-006 Insert images and tables from the editor bar
- **WHEN** the user chooses Image or Table on an editable note
- **THEN** the new block appears inline after the focused block or at the end when no block is focused.

### Requirement: FR-007 Edit image details
The app SHALL edit image details as described below.

#### Scenario: AC-007 Edit image details
- **WHEN** an editable image block is given a URL or caption
- **THEN** the block displays and retains the supplied details.
