# UI Contract — Mermaid diagrams

**Project design system**: `UX/design-system/README.md`
**Related spec**: `intent.md`, `specs/mermaid-diagrams.md`, `specs/document-blocks.md`, `specs/note-editor.md`; retained FR-004–006 in `docs/product/requirements/mermaid-diagrams.md`.
**Reference status**: Approved — user, 2027-01-01

## Research Decisions

- Existing screens: `.scratch/2026-12-26-note-editor-code-blocks/UI_contract.md`; Android `EditorCodeCard.kt`, `EditorCodeInput.kt`, `EditorBlocksPanel.kt`; iOS `CodeCard.swift`, `CodeField.swift`, `EditorBlocksPanel.swift`. Existing code card, panel, keyboard, options, and conflict draft supply the closest conventions.
- Product decisions: approved specification and retained requirements; no new behavior decision.
- Editable inputs: `editor_title`, `editor_body`, `mermaid_source`. Keyboard-open states require actual keyboard asset. Insertion AC-014–017 additionally maps to the empty focused source state UI-17.
- Design-system exceptions: None approved. Dark follows design-system Dark values.
- Reused registered components: the Android Sheet heading maps to the Sheet heading instance in UI-12 and UI-19. The shared state rows list only components registered on both platforms. iOS uses its existing sheet heading pattern.

## Screen States

| Screen | State ID | Design source | Design node ID | Design node role | Design image | Viewport | Required regions | State controls | Reused components | Runtime fixture | Plan stage |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Editor | mermaid-panel | UX/NotesApp.fig | 0:23246 | screen-frame | design/sol/mockup_mermaid-panel.png | 390x844 | primary-content; state-controls; persistent-controls | Advanced blocks panel with Mermaid enabled | None — no registered shared component applies | fixture-mermaid-panel | UI-01 |
| Editor | mermaid-source-empty | UX/NotesApp.fig | 0:23373 | screen-frame | design/sol/mockup_mermaid-source-empty.png | 390x844 | primary-content; state-controls; persistent-controls | empty source; Edit Code, View Chart, templates, more; bottom toolbar | None — no registered shared component applies | fixture-mermaid-source-empty | UI-02 |
| Editor | mermaid-source-keyboard | UX/NotesApp.fig | 0:23461 | screen-frame | design/sol/mockup_mermaid-source-keyboard.png | 390x844 | primary-content; state-controls; persistent-controls; keyboard-open; system-ime | focused populated source; templates and bottom toolbar; system keyboard | None — no registered shared component applies | fixture-mermaid-source-keyboard | UI-03 |
| Editor | mermaid-body-keyboard | UX/NotesApp.fig | 0:23556 | screen-frame | design/sol/mockup_mermaid-body-keyboard.png | 390x844 | primary-content; state-controls; persistent-controls; keyboard-open; system-ime | focused note body; bottom toolbar; system keyboard | None — no registered shared component applies | fixture-mermaid-body-keyboard | UI-04 |
| Editor | mermaid-title-keyboard | UX/NotesApp.fig | 0:23650 | screen-frame | design/sol/mockup_mermaid-title-keyboard.png | 390x844 | primary-content; state-controls; persistent-controls; keyboard-open; system-ime | focused title; system keyboard | None — no registered shared component applies | fixture-mermaid-title-keyboard | UI-05 |
| Editor | mermaid-source-ready | UX/NotesApp.fig | 0:23711 | screen-frame | design/sol/mockup_mermaid-source-ready.png | 390x844 | primary-content; state-controls; persistent-controls | source text; Edit Code, View Chart, templates, more; bottom toolbar | None — no registered shared component applies | fixture-mermaid-source-ready | UI-06 |
| Editor | mermaid-template-confirm | UX/NotesApp.fig | 0:23805 | screen-frame | design/sol/mockup_mermaid-template-confirm.png | 390x844 | primary-content; state-controls; persistent-controls; scrim; dialog | replacement confirmation; Cancel and Replace | None — no registered shared component applies | fixture-mermaid-template-confirm | UI-07 |
| Editor | mermaid-chart | UX/NotesApp.fig | 0:23907 | screen-frame | design/sol/mockup_mermaid-chart.png | 390x844 | primary-content; state-controls; persistent-controls | rendered chart; Edit Code, fullscreen, more | None — no registered shared component applies | fixture-mermaid-chart | UI-08 |
| Editor | mermaid-error | UX/NotesApp.fig | 0:23989 | screen-frame | design/sol/mockup_mermaid-error.png | 390x844 | primary-content; state-controls; persistent-controls | error with source retained; Edit Code | None — no registered shared component applies | fixture-mermaid-error | UI-09 |
| Editor | mermaid-unsupported | UX/NotesApp.fig | 0:24065 | screen-frame | design/sol/mockup_mermaid-unsupported.png | 390x844 | primary-content; state-controls; persistent-controls | unsupported syntax with source retained; Edit Code | None — no registered shared component applies | fixture-mermaid-unsupported | UI-10 |
| Editor | mermaid-empty-chart | UX/NotesApp.fig | 0:24141 | screen-frame | design/sol/mockup_mermaid-empty-chart.png | 390x844 | primary-content; state-controls; persistent-controls | source required; Edit Code | None — no registered shared component applies | fixture-mermaid-empty-chart | UI-11 |
| Editor | mermaid-options | UX/NotesApp.fig | 0:24220 | screen-frame | design/sol/mockup_mermaid-options.png | 390x844 | primary-content; state-controls; persistent-controls; scrim; sheet | diagram options including Copy and Delete | None — no component is registered on both platforms for this state | fixture-mermaid-options | UI-12 |
| Editor | mermaid-readonly | UX/NotesApp.fig | 0:24328 | screen-frame | design/sol/mockup_mermaid-readonly.png | 390x844 | primary-content; state-controls; persistent-controls | read-only diagram; viewer available; editing disabled | None — no registered shared component applies | fixture-mermaid-readonly | UI-13 |
| Conflict draft | mermaid-conflict-draft | UX/NotesApp.fig | 0:24412 | screen-frame | design/sol/mockup_mermaid-conflict-draft.png | 390x844 | primary-content; state-controls; persistent-controls | read-only draft with source available to copy and View latest | None — no registered shared component applies | fixture-mermaid-conflict-draft | UI-14 |
| Viewer | mermaid-viewer | UX/NotesApp.fig | 0:24500 | screen-frame | design/sol/mockup_mermaid-viewer.png | 390x844 | primary-content; state-controls; persistent-controls | diagram; Back, zoom out, zoom percentage, zoom in, Fit to Screen, Copy source, Share SVG | None — no registered shared component applies | fixture-mermaid-viewer | UI-15 |
| Viewer | mermaid-share-error | UX/NotesApp.fig | 0:24534 | screen-frame | design/sol/mockup_mermaid-share-error.png | 390x844 | primary-content; state-controls; persistent-controls; scrim; dialog | share failure message; dismiss; retained source | None — no registered shared component applies | fixture-mermaid-share-error | UI-16 |


| Editor | mermaid-source-empty-keyboard | UX/NotesApp.fig | 0:24574 | screen-frame | design/sol/mockup_mermaid-source-empty-keyboard.png | 390x844 | primary-content; state-controls; persistent-controls; keyboard-open; system-ime | focused empty `mermaid_source`; templates, more; toolbar and system keyboard | None — no registered shared component applies | fixture-mermaid-source-empty-keyboard | UI-17 |
| Editor | mermaid-document-unsupported | UX/NotesApp.fig | 0:24663 | screen-frame | design/sol/mockup_mermaid-document-unsupported.png | 390x844 | primary-content; state-controls; persistent-controls | `Editing unavailable` status; disabled editing toolbar; protected original content | None — no registered shared component applies | fixture-mermaid-document-unsupported | UI-18 |

| Editor | mermaid-options-empty | UX/NotesApp.fig | 0:24716 | screen-frame | design/sol/mockup_mermaid-options-empty.png | 390x844 | primary-content; state-controls; persistent-controls; scrim; sheet | diagram options with Copy disabled and Delete enabled | None — no component is registered on both platforms for this state | fixture-mermaid-options-empty | UI-19 |

## System Chrome

- Status bar height: 62 dp in editor frames; the viewer uses the same status instance.
- Dim scrim states: mermaid-template-confirm, mermaid-options, mermaid-options-empty, mermaid-share-error.

## IME State Coverage

| Screen | Input tag | Window viewport | Keyboard closed state | Keyboard open state | Dismissed state | Layout policy | Keyboard behavior | Required visible tags |
|---|---|---|---|---|---|---|---|---|
| Editor | mermaid_source | 390x844 | mermaid-source-ready | mermaid-source-keyboard | mermaid-source-ready | resize | screen-toolbar-stays-visible | mermaid_source; editor_tool_undo; editor_tool_redo |
| Editor | editor_body | 390x844 | mermaid-source-ready | mermaid-body-keyboard | mermaid-source-ready | resize | screen-toolbar-stays-visible | editor_body; editor_tool_add |
| Editor | editor_title | 390x844 | mermaid-source-ready | mermaid-title-keyboard | mermaid-source-ready | resize | screen-toolbar-dismissed | editor_title |

- Empty insertion exercises the same `mermaid_source` tag and toolbar policy in a distinct fixture. The closed, open and dismissed references are `mermaid-source-empty`, `mermaid-source-empty-keyboard` and `mermaid-source-empty`; the source, Undo and Redo remain above the keyboard.
- Toolbar stays visible (mermaid_source): Existing editor body and code block conventions keep the toolbar above the keyboard for undo and redo.
- Toolbar stays visible (editor_body): Existing editor behavior retains editing tools above the keyboard.

## State Details

### UI-01 — mermaid-panel

- Scenario coverage and fixture: document-blocks AC-001; note-editor AC-160, AC-162, AC-187: Code and Mermaid enabled, Web bookmark, Bar chart, Line chart and Pie chart disabled; choosing Mermaid enters UI-17.

- Requirements: intent INV-1, INV-2; `specs/mermaid-diagrams.md` FR-001–003, FR-007–008; retained FR-004–006 as applicable.
- Entry/exit and selected controls: Advanced blocks panel with Mermaid enabled; return to originating note without silently changing source.
- Primary content and deterministic values: Launch plan note with the Advanced blocks panel open.
- State controls: Advanced blocks panel with Mermaid enabled.
- Persistent controls: editor navigation and toolbar, or viewer Back and controls.
- Exact copy and interactions: “Advanced blocks”, “Code”, “Web bookmark”, “Mermaid”, “Bar chart”, “Line chart”, “Pie chart”; Mermaid inserts an empty focused block.
- Accessibility/responsive behavior: accessible names and stable identifiers; touch targets and dynamic text follow design system; scroll content to keep focused input visible.
- Visual anchors and icon identities: The scrollable picker is positioned to show all six Advanced blocks tiles in full. Mermaid uses the same enabled treatment as Code, and the four unavailable blocks retain their disabled appearance.
- Design-system exception: None.
- OpenPencil export: inspected at scale 1. Screen States maps the source, image and layout.

### UI-02 — mermaid-source-empty

- Scenario coverage and fixture: mermaid-diagrams AC-001, AC-002, AC-028: source is empty; choosing a starter inserts it immediately; chart view explains source is required.

- Requirements: intent INV-1, INV-2; `specs/mermaid-diagrams.md` FR-001–003, FR-007–008; retained FR-004–006 as applicable.
- Entry/exit and selected controls: empty source; Edit Code, View Chart, templates, more; bottom toolbar; return to originating note without silently changing source.
- Primary content and deterministic values: Build notes with an empty diagram source.
- State controls: empty source; Edit Code, View Chart, templates, more; bottom toolbar.
- Persistent controls: editor navigation and toolbar, or viewer Back and controls.
- Exact copy and interactions: “Edit Code”, “View Chart”, “Flowchart”, “Sequence”, “Class”, “State”; selecting a starter inserts it immediately.
- Accessibility/responsive behavior: accessible names and stable identifiers; touch targets and dynamic text follow design system; scroll content to keep focused input visible.
- Visual anchors and icon identities: A named Mermaid card contains the mode switch, an empty numbered source field, and four template controls. The field shows the hint “Write Mermaid source”.
- Design-system exception: None.
- OpenPencil export: inspected at scale 1. Screen States maps the source, image and layout.

### UI-03 — mermaid-source-keyboard

- Scenario coverage and fixture: mermaid-diagrams AC-020, AC-030: source fixture is flowchart TD / A[Start] / B[Finish] / A --> B on separate lines; typing edits source; only Undo and Redo act in the bottom toolbar.

- Requirements: intent INV-1, INV-2; `specs/mermaid-diagrams.md` FR-001–003, FR-007–008; retained FR-004–006 as applicable.
- Entry/exit and selected controls: focused populated source; templates and bottom toolbar; system keyboard; return to originating note without silently changing source.
- Primary content and deterministic values: Build notes with source `flowchart TD\nA[Start]\nB[Finish]\nA --> B` and the source caret after the final B.
- State controls: focused populated source; templates and bottom toolbar; system keyboard.
- Persistent controls: editor navigation and toolbar, or viewer Back and controls.
- Exact copy and interactions: “Edit Code”, “View Chart”, “Flowchart”, “Sequence”, “Class”, “State”; typing edits source; Undo and Redo remain available above the keyboard.
- Accessibility/responsive behavior: accessible names and stable identifiers; touch targets and dynamic text follow design system; scroll content to keep focused input visible.
- Visual anchors and icon identities: The numbered source field shows the active line and caret after the final B. Templates and the toolbar remain entirely above the authentic keyboard.
- Design-system exception: None.
- OpenPencil export: inspected at scale 1. Screen States maps the source, image and layout.

### UI-04 — mermaid-body-keyboard

- Scenario coverage and fixture: note-editor AC-030: body focused; toolbar stays directly above the system keyboard.

- Requirements: intent INV-1, INV-2; `specs/mermaid-diagrams.md` FR-001–003, FR-007–008; retained FR-004–006 as applicable.
- Entry/exit and selected controls: focused note body; bottom toolbar; system keyboard; return to originating note without silently changing source.
- Primary content and deterministic values: Build notes with the populated diagram and note body caret after “Diagram overview”.
- State controls: focused note body; bottom toolbar; system keyboard.
- Persistent controls: editor navigation and toolbar, or viewer Back and controls.
- Exact copy and interactions: “Diagram overview”; typing edits the note body; toolbar remains above the keyboard.
- Accessibility/responsive behavior: accessible names and stable identifiers; touch targets and dynamic text follow design system; scroll content to keep focused input visible.
- Visual anchors and icon identities: The caret appears in the note paragraph above the diagram. The editor keeps the bottom toolbar above the keyboard and shows the diagram nearby.
- Design-system exception: None.
- OpenPencil export: inspected at scale 1. Screen States maps the source, image and layout.

### UI-05 — mermaid-title-keyboard

- Scenario coverage and fixture: note-editor AC-030: title focused; bottom toolbar is dismissed while keyboard is visible and returns after dismissal.

- Requirements: intent INV-1, INV-2; `specs/mermaid-diagrams.md` FR-001–003, FR-007–008; retained FR-004–006 as applicable.
- Entry/exit and selected controls: focused title; system keyboard; return to originating note without silently changing source.
- Primary content and deterministic values: Build notes with the populated diagram and title caret after “Build notes”.
- State controls: focused title; system keyboard.
- Persistent controls: editor navigation and toolbar, or viewer Back and controls.
- Exact copy and interactions: “Build notes”; typing edits the title; the toolbar is dismissed above the keyboard.
- Accessibility/responsive behavior: accessible names and stable identifiers; touch targets and dynamic text follow design system; scroll content to keep focused input visible.
- Visual anchors and icon identities: The caret appears at the end of the existing title. The toolbar is dismissed above the keyboard.
- Design-system exception: None.
- OpenPencil export: inspected at scale 1. Screen States maps the source, image and layout.

### UI-06 — mermaid-source-ready

- Scenario coverage and fixture: mermaid-diagrams AC-002, AC-007, AC-011, AC-021, AC-036: populated source is preserved; selecting unchanged starter replaces it immediately, opening does not rewrite the note.

- Requirements: intent INV-1, INV-2; `specs/mermaid-diagrams.md` FR-001–003, FR-007–008; retained FR-004–006 as applicable.
- Entry/exit and selected controls: source text; Edit Code, View Chart, templates, more; bottom toolbar; return to originating note without silently changing source.
- Primary content and deterministic values: Build notes with source `flowchart TD\nA[Start]\nB[Finish]\nA --> B`.
- State controls: source text; Edit Code, View Chart, templates, more; bottom toolbar.
- Persistent controls: editor navigation and toolbar, or viewer Back and controls.
- Exact copy and interactions: “Edit Code”, “View Chart”, “Flowchart”, “Sequence”, “Class”, “State”; View Chart renders without changing source.
- Accessibility/responsive behavior: accessible names and stable identifiers; touch targets and dynamic text follow design system; scroll content to keep focused input visible.
- Visual anchors and icon identities: The selected Edit Code segment is above the numbered source field. The four separate template controls sit below the field.
- Design-system exception: None.
- OpenPencil export: inspected at scale 1. Screen States maps the source, image and layout.

### UI-07 — mermaid-template-confirm

- Scenario coverage and fixture: mermaid-diagrams AC-030–032: edited nonempty source (`A[Begin]` replaces the starter label `A[Start]`); Cancel preserves source; Replace substitutes selected starter and one Undo restores previous source.

- Requirements: intent INV-1, INV-2; `specs/mermaid-diagrams.md` FR-001–003, FR-007–008; retained FR-004–006 as applicable.
- Entry/exit and selected controls: replacement confirmation; Cancel and Replace; return to originating note without silently changing source.
- Primary content and deterministic values: Edited source `flowchart TD\nA[Begin]\nB[Finish]\nA --> B`, with replacement confirmation open.
- State controls: replacement confirmation; Cancel and Replace.
- Persistent controls: editor navigation and toolbar, or viewer Back and controls.
- Exact copy and interactions: “Replace diagram source?”, “Your edits will be replaced by the selected template.”, “Cancel”, “Replace”; Cancel preserves source and Replace substitutes the starter.
- Accessibility/responsive behavior: accessible names and stable identifiers; touch targets and dynamic text follow design system; scroll content to keep focused input visible.
- Visual anchors and icon identities: The centered dialog dims the edited source. Cancel precedes a red Replace action.
- Design-system exception: None.
- OpenPencil export: inspected at scale 1. Screen States maps the source, image and layout.

### UI-08 — mermaid-chart

- Scenario coverage and fixture: mermaid-diagrams AC-003, AC-024: flowchart fixture renders Start and Finish with a directed edge; fullscreen opens viewer.

- Requirements: intent INV-1, INV-2; `specs/mermaid-diagrams.md` FR-001–003, FR-007–008; retained FR-004–006 as applicable.
- Entry/exit and selected controls: rendered chart; Edit Code, fullscreen, more; return to originating note without silently changing source.
- Primary content and deterministic values: Rendered Start and Finish nodes with an arrow from Start to Finish.
- State controls: rendered chart; Edit Code, fullscreen, more.
- Persistent controls: editor navigation and toolbar, or viewer Back and controls.
- Exact copy and interactions: “Edit Code”, “View Chart”, “Start”, “Finish”, “Full screen”; the arrow points from Start to Finish.
- Accessibility/responsive behavior: accessible names and stable identifiers; touch targets and dynamic text follow design system; scroll content to keep focused input visible.
- Visual anchors and icon identities: View Chart is selected. The canvas shows Start above Finish with a directed edge. The fullscreen control sits at the lower right outside the canvas.
- Design-system exception: None.
- OpenPencil export: inspected at scale 1. Screen States maps the source, image and layout.

### UI-09 — mermaid-error

- Scenario coverage and fixture: mermaid-diagrams AC-003, AC-012: invalid source produces an error; Edit Code returns to unchanged source.

- Requirements: intent INV-1, INV-2; `specs/mermaid-diagrams.md` FR-001–003, FR-007–008; retained FR-004–006 as applicable.
- Entry/exit and selected controls: error with source retained; Edit Code; return to originating note without silently changing source.
- Primary content and deterministic values: Invalid diagram source, retained for correction; rendering error shown.
- State controls: error with source retained; Edit Code.
- Persistent controls: editor navigation and toolbar, or viewer Back and controls.
- Exact copy and interactions: “Unable to render diagram. Check your source.”; Edit Code returns to retained source.
- Accessibility/responsive behavior: accessible names and stable identifiers; touch targets and dynamic text follow design system; scroll content to keep focused input visible.
- Visual anchors and icon identities: The chart status region centers a warning icon and error text. Edit Code remains visible in the mode switch.
- Design-system exception: None.
- OpenPencil export: inspected at scale 1. Screen States maps the source, image and layout.

### UI-10 — mermaid-unsupported

- Scenario coverage and fixture: mermaid-diagrams AC-023, AC-029: unsupported source is reported without fetching external content; Edit Code returns to unchanged source.

- Requirements: intent INV-1, INV-2; `specs/mermaid-diagrams.md` FR-001–003, FR-007–008; retained FR-004–006 as applicable.
- Entry/exit and selected controls: unsupported syntax with source retained; Edit Code; return to originating note without silently changing source.
- Primary content and deterministic values: Unsupported diagram source, retained for correction; unsupported message shown.
- State controls: unsupported syntax with source retained; Edit Code.
- Persistent controls: editor navigation and toolbar, or viewer Back and controls.
- Exact copy and interactions: “This diagram syntax is not supported.”; Edit Code returns to retained source.
- Accessibility/responsive behavior: accessible names and stable identifiers; touch targets and dynamic text follow design system; scroll content to keep focused input visible.
- Visual anchors and icon identities: The chart status region centers an information icon and the unsupported syntax message. Edit Code remains visible.
- Design-system exception: None.
- OpenPencil export: inspected at scale 1. Screen States maps the source, image and layout.

### UI-11 — mermaid-empty-chart

- Scenario coverage and fixture: mermaid-diagrams AC-028: empty source produces a source-required message; Edit Code returns to the empty source.

- Requirements: intent INV-1, INV-2; `specs/mermaid-diagrams.md` FR-001–003, FR-007–008; retained FR-004–006 as applicable.
- Entry/exit and selected controls: source required; Edit Code; return to originating note without silently changing source.
- Primary content and deterministic values: Empty diagram source; source-required message shown.
- State controls: source required; Edit Code.
- Persistent controls: editor navigation and toolbar, or viewer Back and controls.
- Exact copy and interactions: “Add source to view a chart.”; Edit Code returns to the empty source.
- Accessibility/responsive behavior: accessible names and stable identifiers; touch targets and dynamic text follow design system; scroll content to keep focused input visible.
- Visual anchors and icon identities: The chart status region centers a code icon and the source-required message. Edit Code remains visible.
- Design-system exception: None.
- OpenPencil export: inspected at scale 1. Screen States maps the source, image and layout.

### UI-12 — mermaid-options

- Platform component reuse: Android uses the registered Sheet heading instance; iOS uses the existing screen-specific sheet heading pattern.
- Scenario coverage and fixture: mermaid-diagrams AC-018–020: Copy copies source; Delete removes only the diagram, Undo restores it in place and Redo removes it again.

- Requirements: intent INV-1, INV-2; `specs/mermaid-diagrams.md` FR-001–003, FR-007–008; retained FR-004–006 as applicable.
- Entry/exit and selected controls: diagram options including Copy and Delete; return to originating note without silently changing source.
- Primary content and deterministic values: Populated diagram source and the options sheet, with Copy and Delete enabled.
- State controls: diagram options including Copy and Delete.
- Persistent controls: editor navigation and toolbar, or viewer Back and controls.
- Exact copy and interactions: “Diagram”, “Diagram options”, “Copy”, “Delete”; Copy copies source and Delete removes this block.
- Accessibility/responsive behavior: accessible names and stable identifiers; touch targets and dynamic text follow design system; scroll content to keep focused input visible.
- Visual anchors and icon identities: The existing sheet pattern uses the centered Sheet heading instance and leading copy/trash icons. Both actions are enabled.
- Design-system exception: None.
- OpenPencil export: inspected at scale 1. Screen States maps the source, image and layout.

### UI-13 — mermaid-readonly

- Scenario coverage and fixture: mermaid-diagrams AC-006: note is read-only, source editing disabled; viewer remains available; toolbar actions are disabled.

- Requirements: intent INV-1, INV-2; `specs/mermaid-diagrams.md` FR-001–003, FR-007–008; retained FR-004–006 as applicable.
- Entry/exit and selected controls: read-only diagram; viewer available; editing disabled; return to originating note without silently changing source.
- Primary content and deterministic values: Read-only note with a rendered Start-to-Finish chart.
- State controls: read-only diagram; viewer available; editing disabled.
- Persistent controls: editor navigation and toolbar, or viewer Back and controls.
- Exact copy and interactions: “Read-only”, “View Chart”, “Full screen”; editing and toolbar controls are disabled.
- Accessibility/responsive behavior: accessible names and stable identifiers; touch targets and dynamic text follow design system; scroll content to keep focused input visible.
- Visual anchors and icon identities: The Read-only status and disabled edit controls are visible. The selected Chart mode and Full screen remain reachable.
- Design-system exception: None.
- OpenPencil export: inspected at scale 1. Screen States maps the source, image and layout.

### UI-14 — mermaid-conflict-draft

- Scenario coverage and fixture: mermaid-diagrams AC-009, AC-022: conflict draft is read-only; source can be copied, View latest opens saved version without overwrite or merge.

- Requirements: intent INV-1, INV-2; `specs/mermaid-diagrams.md` FR-001–003, FR-007–008; retained FR-004–006 as applicable.
- Entry/exit and selected controls: read-only draft with source available to copy and View latest; return to originating note without silently changing source.
- Primary content and deterministic values: Read-only conflict draft with source `flowchart TD\nA[Start]\nB[Finish]\nA --> B` and Copy / View latest.
- State controls: read-only draft with source available to copy and View latest.
- Persistent controls: editor navigation and toolbar, or viewer Back and controls.
- Exact copy and interactions: “Your draft”, “Diagram source”, “Copy”, “View latest”; the draft is read-only.
- Accessibility/responsive behavior: accessible names and stable identifiers; touch targets and dynamic text follow design system; scroll content to keep focused input visible.
- Visual anchors and icon identities: Use the existing conflict-draft header and actions. Its Diagram source card displays numbered source without an editing caret, mode switch or template controls.
- Design-system exception: None.
- OpenPencil export: inspected at scale 1. Screen States maps the source, image and layout.

### UI-15 — mermaid-viewer

- Scenario coverage and fixture: mermaid-diagrams AC-004–006: Back returns to origin; zoom in, zoom out and fit change view only; Copy source copies source; Share SVG opens platform share.

- Requirements: intent INV-1, INV-2; `specs/mermaid-diagrams.md` FR-001–003, FR-007–008; retained FR-004–006 as applicable.
- Entry/exit and selected controls: diagram; Back, zoom in, zoom out, fit, Copy source, Share SVG; return to originating note without silently changing source.
- Primary content and deterministic values: Fullscreen Start-to-Finish diagram at 100% zoom with zoom, fit, copy, and share controls.
- State controls: diagram; Back, zoom out, zoom in, Fit to Screen, Copy source and Share SVG. The zoom percentage is display text.
- Persistent controls: editor navigation and toolbar, or viewer Back and controls.
- Exact copy and interactions: “Diagram”, “100%”, “Fit to Screen”, “Copy source” and “Share SVG”. Back, zoom out and zoom in keep their existing actions. The percentage reflects the current magnification.
- Accessibility/responsive behavior: accessible names and stable identifiers; touch targets and dynamic text follow design system; scroll content to keep focused input visible.
- Visual anchors and icon identities: The lower canvas holds a floating white pill with a lavender border and a subtle shadow. A dark minus, zoom percentage and plus precede the tinted Fit to Screen chip with a fit icon. Copy source and Share SVG remain in the bottom action row. See the [supplied zoom-bar reference](design/sol/references/fullscreen-zoom-bar.png).
- Design-system exception: None.
- OpenPencil export: inspected at scale 1. Screen States maps the source, image and layout.

### UI-16 — mermaid-share-error

- Scenario coverage and fixture: mermaid-diagrams AC-012: failed share informs the user; dismissal returns to viewer with unchanged source.

- Requirements: intent INV-1, INV-2; `specs/mermaid-diagrams.md` FR-001–003, FR-007–008; retained FR-004–006 as applicable.
- Entry/exit and selected controls: share failure message; dismiss; retained source; return to originating note without silently changing source.
- Primary content and deterministic values: Fullscreen diagram with the share-failure dialog open.
- State controls: share failure message; dismiss; retained source.
- Persistent controls: editor navigation and toolbar, or viewer Back and controls.
- Exact copy and interactions: “Couldn’t share diagram”, “Your diagram source is unchanged. Try again.”, “OK”; OK returns to the viewer.
- Accessibility/responsive behavior: accessible names and stable identifiers; touch targets and dynamic text follow design system; scroll content to keep focused input visible.
- Visual anchors and icon identities: The centered failure dialog keeps the viewer and its revised zoom bar visible behind the scrim and offers a single OK action.
- Design-system exception: None.
- OpenPencil export: inspected at scale 1. Screen States maps the source, image and layout.


### UI-17 — mermaid-source-empty-keyboard

- Requirements: `mermaid-diagrams.md` AC-001, AC-014–017; `note-editor.md` AC-163.
- Entry/exit and selected controls: choosing Mermaid inserts an empty block and focuses its source; dismissing the keyboard retains the source and returns to mermaid-source-empty.
- Primary content and deterministic values: source is the empty string; surrounding note text remains unchanged.
- State controls: focused `mermaid_source`; template choices Flowchart, Sequence, Class, State; `mermaid_more`; Edit Code and View Chart.
- Persistent controls: editor navigation and bottom toolbar; only Undo and Redo can act while source is focused; system keyboard docked below toolbar.
- Exact copy and interactions: “Edit Code”, “View Chart”, “Flowchart”, “Sequence”, “Class”, “State”; selecting a template inserts its starter immediately.
- Accessibility/responsive behavior: accessible names and stable identifiers for each control; resize and scroll to keep the focused source and toolbar above the keyboard.
- Visual anchors and icon identities: The empty field shows line 1, the source hint and a focused caret. All templates and the bottom toolbar remain above the keyboard.
- Design-system exception: None.
- OpenPencil export: inspected at scale 1. Screen States maps the source, image and layout.

### UI-18 — mermaid-document-unsupported

- Requirements: `mermaid-diagrams.md` AC-010; `note-editor.md` AC-028, AC-029, AC-040.
- Entry/exit and selected controls: opening a document containing a diagram that cannot be safely preserved; Back leaves the original unchanged.
- Primary content and deterministic values: unpreservable diagram data with an original document retained unchanged; top bar says “Editing unavailable”.
- State controls: source and note editing unavailable; all nine bottom toolbar actions disabled.
- Persistent controls: editor navigation; read-only document content and disabled toolbar.
- Exact copy and interactions: “Editing unavailable”; no edit action may modify the document.
- Accessibility/responsive behavior: status announced; disabled controls exposed as disabled; preserve normal scrolling.
- Visual anchors and icon identities: Reuse the existing protected editor layout and Editing unavailable status. The disabled toolbar sits in its standard position.
- Design-system exception: None.
- OpenPencil export: inspected at scale 1. Screen States maps the source, image and layout.

### UI-19 — mermaid-options-empty

- Scenario coverage and fixture: mermaid-diagrams AC-018–019; empty source with the diagram options sheet open.
- Requirements: FR-007 and existing code-block option convention.
- Entry/exit and selected controls: open more on the empty block; Delete removes the block and closes the sheet; dismiss returns to source.
- Primary content and deterministic values: source is empty; the sheet names the diagram.
- State controls: Copy is disabled and Delete is enabled.
- Persistent controls: editor navigation and toolbar behind the scrim.
- Exact copy and interactions: “Diagram”, “Diagram options”, “Copy”, “Delete”; disabled Copy cannot change the clipboard.
- Platform component reuse: Android uses the registered Sheet heading instance; iOS uses the existing screen-specific sheet heading pattern.
- Accessibility/responsive behavior: Copy is announced disabled; sheet rows are at least 56 dp high and named; screen remains scrollable after dismissal.
- Visual anchors and icon identities: The open sheet uses the same headings and icon order as the populated options. Copy is dimmed at 38% and Delete remains actionable.
- Design-system exception: None.
- OpenPencil export: inspected at scale 1. Screen States maps the source, image and layout.


### Diagram control identifiers

- Mode and block actions use `mermaid_edit_code`, `mermaid_view_chart`, `mermaid_source`, `mermaid_more` and `mermaid_fullscreen`. The selected mode is announced and remains distinguishable by its shape.
- Template controls use `mermaid_template_flowchart`, `mermaid_template_sequence`, `mermaid_template_class` and `mermaid_template_state`. The four controls wrap with larger text or on narrow layouts. Each has a 48-unit minimum touch target.
- Fullscreen actions use `mermaid_viewer_back`, `mermaid_zoom_out`, `mermaid_fit`, `mermaid_zoom_in`, `mermaid_copy_source` and `mermaid_share_svg`. Icon-only controls have explicit localized labels. Expose `mermaid_zoom_value` as localized percentage text without a button role. Allow the Fit to Screen label and pill to grow with font scaling while preserving 48-unit targets.
- Options use `mermaid_option_copy` and `mermaid_option_delete`. Dialog buttons use `mermaid_template_cancel`, `mermaid_template_replace` and `mermaid_share_error_dismiss`.

## Planning Handoff

Copy state stages into the implementation plan after design approval.
