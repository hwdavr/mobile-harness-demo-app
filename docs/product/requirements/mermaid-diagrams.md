# Mermaid Diagrams

**Capability ID**: `mermaid-diagrams`
**Updated**: 2027-01-01

> Approved by the user on 2026-11-30. Reconstructed from Android source; consult the product tracker for feature review status and verification limits.

## User goal

Write and inspect diagrams in notes.

## Requirements

### Requirement: FR-001 Insert Mermaid blocks
The apps SHALL let the user insert a separate editable Mermaid block from Advanced blocks without moving or losing existing text.

#### Scenario: AC-001 Insert Mermaid blocks
- **WHEN** the user chooses Mermaid from Advanced blocks
- **THEN** an editable diagram block with empty source is inserted in the note.

#### Scenario: AC-014 Line with text
- **GIVEN** the cursor is in a line that has text
- **WHEN** the user chooses Mermaid
- **THEN** the panel closes and a diagram block is inserted directly after the unchanged line, with the cursor in the source and the keyboard shown.

#### Scenario: AC-015 Blank line
- **GIVEN** the cursor is on a blank line
- **WHEN** the user chooses Mermaid
- **THEN** that line is replaced by a diagram block with the cursor in its source.

#### Scenario: AC-016 Selection
- **GIVEN** a selection in text lines
- **WHEN** the user chooses Mermaid
- **THEN** a diagram block is inserted after the last line touched by the selection and no selected text is changed.

#### Scenario: AC-017 Closed toggle
- **GIVEN** the cursor is in a closed toggle that has text
- **WHEN** the user chooses Mermaid
- **THEN** the toggle opens and the diagram block is added directly below its line.

### Requirement: FR-002 Choose a source template
The apps SHALL let the user choose Flowchart, Sequence, Class or State starter source and protect edited source from accidental replacement.

#### Scenario: AC-002 Choose a source template
- **WHEN** the user chooses Flowchart, Sequence, Class or State with empty or unchanged starter source
- **THEN** the corresponding starter source replaces it in the editor immediately.

#### Scenario: AC-030 Replace edited source
- **GIVEN** source differs from the inserted starter source and is not empty
- **WHEN** the user chooses another template
- **THEN** the app asks for confirmation before replacing it.

#### Scenario: AC-031 Cancel template replacement
- **WHEN** the user cancels template replacement
- **THEN** the source remains unchanged.

#### Scenario: AC-032 Confirm template replacement
- **WHEN** the user confirms template replacement
- **THEN** the selected starter source replaces the existing source and one Undo restores it.

### Requirement: FR-003 Render diagram source
The apps SHALL render a documented common subset of Flowchart, Sequence, Class and State source locally on both platforms, and preserve and report invalid or unsupported source.

#### Scenario: AC-003 Render diagram source
- **WHEN** the user switches from source editing to chart view
- **THEN** valid supported source renders locally and invalid source displays an error.

#### Scenario: AC-023 Unsupported syntax
- **WHEN** source falls outside the supported subset
- **THEN** the app reports it as unsupported and preserves the source for correction or copying.

The supported baseline is deliberately bounded and identical on both platforms. Each source consists of one header and one or more statements, one per line; blank lines are permitted. Identifiers start with an ASCII letter and continue with ASCII letters, digits or underscores. Labels and messages are nonempty plain text on one line, without markup or Mermaid delimiters. The following forms are supported:

- Flowchart: `flowchart TD` or `flowchart LR`, nodes `A[Label]`, and directed edges `A --> B`; an edge may use declared nodes or identifiers alone.
- Sequence: `sequenceDiagram`, declarations `participant A` or `participant A as Label`, and messages `A->>B: Message` or `A-->>B: Message` between declared participants.
- Class: `classDiagram`, declarations `class A`, and relationships `A --> B` between declared classes.
- State: `stateDiagram-v2`, declarations `state A`, transitions `A --> B` and initial or final transitions using `[*]` in place of one endpoint; named endpoints must be declared.

Any other header, statement, delimiter, directive, style, link, external resource, or malformed construct is outside this baseline and is reported rather than silently omitted. Templates use only this baseline.

#### Scenario: AC-024 Flowchart baseline
- **WHEN** source contains `flowchart TD`, `A[Start]`, `B[Finish]` and `A --> B` on separate lines
- **THEN** both platforms render two labelled nodes with a directed edge from Start to Finish.

#### Scenario: AC-025 Sequence baseline
- **WHEN** source contains `sequenceDiagram`, `participant A`, `participant B` and `A->>B: Hello` on separate lines
- **THEN** both platforms render participants A and B and a Hello message from A to B.

#### Scenario: AC-026 Class baseline
- **WHEN** source contains `classDiagram`, `class A`, `class B` and `A --> B` on separate lines
- **THEN** both platforms render two classes and the directed relationship from A to B.

#### Scenario: AC-027 State baseline
- **WHEN** source contains `stateDiagram-v2`, `state A`, `state B`, `[*] --> A` and `A --> B` on separate lines
- **THEN** both platforms render the initial transition to A and transition from A to B.

#### Scenario: AC-028 Empty source
- **WHEN** the user switches to chart view with empty source
- **THEN** the app explains that source is required and preserves the empty source.

#### Scenario: AC-029 External content
- **WHEN** source requests a link, external resource, style or directive outside the baseline
- **THEN** the app reports unsupported syntax without following the link, fetching the resource or executing the directive.

### Requirement: FR-004 Inspect a diagram at scale
The app SHALL inspect a diagram at scale as described below.

#### Scenario: AC-004 Inspect a diagram at scale
- **WHEN** the user opens the fullscreen viewer
- **THEN** the viewer provides zoom and fit controls.

### Requirement: FR-005 Reuse diagram content
The app SHALL reuse diagram content as described below.

#### Scenario: AC-005 Reuse diagram content
- **WHEN** the user chooses copy or SVG sharing in the viewer
- **THEN** the source can be copied or the diagram shared as SVG.

### Requirement: FR-006 Protect read-only diagrams
The app SHALL protect read-only diagrams as described below.

#### Scenario: AC-006 Protect read-only diagrams
- **WHEN** a read-only note contains a diagram
- **THEN** the viewer remains available and source edits are disabled.

### Requirement: FR-007 Preserve diagram content
The apps SHALL preserve diagram source and surrounding content across editing, saving and recovery.

#### Scenario: AC-007 Save and reopen across platforms
- **WHEN** a note containing a supported diagram is saved and reopened on either platform
- **THEN** the diagram remains in place with its source unchanged.

#### Scenario: AC-008 Failed or retried save
- **WHEN** a diagram edit cannot be saved or its save is retried
- **THEN** the existing note save and draft recovery behavior retains the unsaved source without presenting the failed save as successful.

#### Scenario: AC-009 Conflict recovery
- **WHEN** a diagram edit is preserved in a conflicting draft
- **THEN** the draft and latest saved version remain available without automatic overwrite or merge.

#### Scenario: AC-010 Unpreservable content
- **WHEN** a diagram block contains data the editor cannot preserve safely
- **THEN** the original document remains unchanged and editing is unavailable.

#### Scenario: AC-011 Opening and rendering
- **WHEN** a user opens or renders an existing diagram without editing
- **THEN** the stored note is not rewritten.

#### Scenario: AC-018 Delete and undo
- **WHEN** the user chooses Delete for a diagram in an editable note
- **THEN** the block is removed without changing surrounding content and one Undo restores it in place with its source; Redo removes it again.

#### Scenario: AC-019 Other editing actions
- **WHEN** the user presses Backspace or Delete, deletes or cuts a selection, or types or pastes over one
- **THEN** no diagram block is removed; only its explicit Delete action or undoing its insertion removes it.

#### Scenario: AC-020 Diagram edits in history
- **WHEN** the user inserts a diagram or edits its source and chooses Undo or Redo
- **THEN** insertion is one history step and source typing follows the existing note typing history grouping.

#### Scenario: AC-021 Recovered draft
- **WHEN** an unsaved diagram is recovered from a local draft
- **THEN** its source and position are retained, and drafts created before this change open as before.

#### Scenario: AC-022 Conflict draft access
- **WHEN** a diagram is shown in the draft during conflict recovery
- **THEN** its source can be copied but the draft cannot be edited.


#### Scenario: AC-034 Save acknowledgement delayed
- **WHEN** the save outcome is unknown because acknowledgement is delayed or lost
- **THEN** the app follows existing note retry and conflict handling without silently losing the diagram source.

#### Scenario: AC-035 Restart with pending draft
- **WHEN** the app restarts with a successfully persisted pending diagram draft
- **THEN** recovery offers the source and keeps the saved note intact.

#### Scenario: AC-036 Earlier unsupported diagram
- **WHEN** a safely preservable Mermaid block saved before this change is opened after upgrade
- **THEN** it is available without rewriting the note and its source is preserved.

#### Scenario: AC-037 Existing notes without diagrams
- **WHEN** a note without diagrams is edited and saved
- **THEN** its existing content and block behavior remain unchanged by this feature.

### Requirement: FR-008 Keep viewing safe and local
The apps SHALL render diagrams locally and preserve source when rendering or sharing fails.

#### Scenario: AC-012 Rendering or sharing fails
- **WHEN** rendering or sharing cannot complete
- **THEN** the user is informed and the source remains available and unchanged.

#### Scenario: AC-013 Offline rendering
- **WHEN** a supported diagram is rendered without network access
- **THEN** it renders locally.

#### Scenario: AC-033 No remote rendering
- **WHEN** a diagram is rendered while network access is available
- **THEN** no diagram source or note content is sent to a remote rendering service.

#### Scenario: AC-038 Source of an unrenderable read-only diagram
- **GIVEN** a read-only note whose diagram is invalid, unsupported or failed to render
- **WHEN** the user chooses Edit Code
- **THEN** the source is shown, selectable and copyable, and cannot be edited.
