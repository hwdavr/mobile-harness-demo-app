# mermaid-diagrams — Mermaid diagrams in notes

**Mode**: rigorous
**Mode override**: rigorous — approved by user, 2027-01-01
**Mode Reason**: User explicitly requested rigorous mode; product behavior remains uncertain and local rendering's security boundary needs assessment.
**Author**: planner
**Status**: Approved — user, 2027-01-01
**Input**: "Start the next feature using rigorous mode"
**Selection**: "Mermaid diagrams on Android and iOS" (user selection, 2027-01-01).
**UI scope**: Yes — note editor, diagram source and chart view, fullscreen viewer.

## Problem

The advanced block catalog currently disables Mermaid. Existing Mermaid requirements describe authoring and viewing but do not specify how those actions coexist with the current editor, persisted documents and conflict recovery.

## Proposed Outcome

Users of both apps can create and inspect diagrams in notes according to `docs/product/requirements/mermaid-diagrams.md#FR-001` through `#FR-006`. This draft proposes integration and preservation outcomes for approval; no change to living requirements is made at this stage.

**Success criteria**

- **SC-001**: On either platform, an editable note can contain a diagram that remains in place with its source after saving and reopening on either platform.
- **SC-002**: Valid supported source displays locally; invalid or unsupported source produces an actionable error without losing the source.
- **SC-003**: A user can inspect a diagram fullscreen, zoom and fit it, copy its source and share a rendered SVG; a read-only note cannot be edited.

## Affected Users and Systems

- **Users**: people authoring or reading notes on Android and iOS, including those with read-only access.
- **Systems**: note editor and document blocks, stored notes, drafts and conflict recovery, diagram viewer, clipboard and system share.

| Capability | Delta file | Change |
|---|---|---|
| `mermaid-diagrams` | `specs/mermaid-diagrams.md` | MODIFIED FR-001–003; ADDED FR-007–008; FR-004–006 retained. |
| `document-blocks` | `specs/document-blocks.md` | Draft modification to FR-001 enabling Mermaid. |
| `note-editor` | `specs/note-editor.md` | MODIFIED FR-017 and FR-035 to allow safely preserved Mermaid blocks and enable the tile. |

## User Scenarios

### US-1 — Author and preserve a diagram (Priority: P1)

Insert, choose a template and edit diagram source in a note; preserve it through ordinary note saving and recovery.

**Why this priority**: Authoring and preservation enable the core capability.
**Independent Test**: Create and edit a diagram, save and reopen it on either platform with source and surrounding content intact.
**Requirements**: mermaid-diagrams.md#FR-001, mermaid-diagrams.md#FR-002, mermaid-diagrams.md#FR-007, document-blocks.md#FR-001, note-editor.md#FR-017, note-editor.md#FR-035

### US-2 — Inspect and reuse a diagram (Priority: P2)

Render valid source locally, understand invalid source, view a diagram at scale and copy or share it, including from a read-only note.

**Why this priority**: Users can inspect and reuse preserved diagrams without changing them.
**Independent Test**: Open a saved diagram in chart and fullscreen views, use zoom and fit, copy source and share SVG, and exercise invalid source and read-only access.
**Requirements**: mermaid-diagrams.md#FR-003, mermaid-diagrams.md#FR-008

**Retained capability requirements**: `mermaid-diagrams.md#FR-004`, `mermaid-diagrams.md#FR-005`, and `mermaid-diagrams.md#FR-006` remain in scope for US-2 as defined in the living capability.

## Invariants

| ID | Must always hold | Scope | Proven by | Stories |
|---|---|---|---|---|
| INV-1 | Diagram source and unrelated note content are never silently lost or rewritten by viewing, rendering, an error, or recovery. | Logic + UI | `mermaid-diagrams#AC-007`, `mermaid-diagrams#AC-008`, `mermaid-diagrams#AC-009`, `mermaid-diagrams#AC-010`, `mermaid-diagrams#AC-011`, `mermaid-diagrams#AC-034`, `mermaid-diagrams#AC-035`, `mermaid-diagrams#AC-036`, `mermaid-diagrams#AC-037` | US-1, US-2 |
| INV-2 | Viewing never grants editing access or presents a failed operation as successful. | Logic + UI | `mermaid-diagrams#AC-006`, `mermaid-diagrams#AC-012` | US-2 |
| INV-3 | Rendering a diagram does not transmit its note or source to an external service. | Logic | `mermaid-diagrams#AC-013`, `mermaid-diagrams#AC-033` | US-2 |

## Key Entities

- **Diagram block**: ordered note content with source text and a stable identity.
- **Diagram source**: user-authored Mermaid text; a template supplies starter text.
- **Rendered diagram**: view derived from source, distinct from the saved source.

## User Flow and Navigation

- **Entry**: Advanced blocks in an editable note; insertion follows code-block placement conventions. Existing diagrams can be opened from the note.
- **Back/cancel**: Return to the originating note or view without silently changing source; canceling template replacement preserves the source.
- **Success**: A diagram is available in the note; fullscreen viewing returns to its origin.
- **Error recovery**: An error keeps source available for correction; supported syntax is documented consistently on both platforms.

## Constraints

- Android and iOS share behavior and preserve notes across platforms.
- Rendering is local and offline; no diagram source or note is sent to a rendering service. Explicitly requested SVG sharing goes through the platform share action.
- Existing note save, draft, conflict and access protections remain in force. Unrecognized or unpreservable content must not be rewritten.
- Design follows the project design system; interactive controls need accessible names and stable identifiers.

**Out of scope**

- Remote rendering, collaboration changes, server API changes, additional block types and export formats other than the existing SVG share requirement.

**Assumptions**

| # | Assumption | Risk if wrong |
|---|---|---|
| A1 | The four existing template names remain Flowchart, Sequence, Class and State. | Existing approved behavior would change. |
| A2 | New blocks start empty; the bounded syntax baseline and the template and source-edit defaults in the Mermaid delta are proposed for specification approval. Other Mermaid constructs are reported unsupported and source is kept. | Users needing broader syntax may need a later change. |

## Product Decisions

| Decision | Chosen | Alternatives considered | Reason |
|---|---|---|---|
| Supported syntax | The bounded subset in `mermaid-diagrams.md#FR-003`, shared on both platforms; preserve and report unsupported syntax | Promise all Mermaid syntax or use a different scope | User decision, 2027-01-01; concrete baseline proposed for approval. |
| Template replacement | Replace empty or unchanged starter source immediately; confirm before replacing edited source, cancellation preserves it | Never replace edits; silently replace edits | User decision, 2027-01-01. |
| Editor integration | Follow existing code-block conventions for placement, explicit deletion, undo/redo, saving, drafts and conflict recovery, with a separate diagram block and source | Different editor conventions | User decision, 2027-01-01; preserves established editor behavior. |
| Rendering privacy | Local and offline | External rendering service | Existing FR-003 requires local rendering; note content is private. |
| Unsafe content | Preserve rather than rewrite | Attempt a lossy conversion | Existing editor protects unsupported documents. |

## Open Questions

None.

## Clarifications

### Session 2027-01-01

- Q: Editor behavior affects how diagrams fit into existing notes and recovery. Would you like Mermaid blocks to follow the existing code-block conventions for insertion relative to focus, explicit deletion, undo/redo, saving, drafts and conflict recovery, while keeping a separate diagram source and preserving surrounding content? Recommended: yes. Alternative: specify different behaviors. → A: Yes, use the existing code-block conventions. (Updated `mermaid-diagrams.md#FR-001` and `#FR-007`.)
- Q: Mermaid has more syntax than the four approved starter types, which affects consistency and errors. Should this feature support a clearly documented common subset of Flowchart, Sequence, Class and State on both platforms, with unsupported syntax preserved and reported rather than promising all Mermaid syntax? Recommended: yes. Alternative: require full Mermaid syntax or choose a different scope. → A: Use the documented common subset. (Updated `mermaid-diagrams.md#FR-003`.)
- Q: Choosing another template could overwrite the user’s source. Should a template replace empty or unchanged starter source immediately, but require confirmation before replacing edited source, with cancel preserving it? Recommended: yes. Alternative: never replace edited source or choose another behavior. → A: Ok, sure. (Updated `mermaid-diagrams.md#FR-002`.)

## Review Checklist

- [x] No open product questions remain; affected requirements and the proposed syntax boundary are recorded.
- [x] Stories cite requirements and invariants identify their evidence; assumptions are disclosed for review.
- [x] Preliminary ten Rule Applicability decisions are recorded in summary; the implementation plan will own their final verification.
