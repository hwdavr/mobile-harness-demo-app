# UI Contract — note-editor-checklists

**Project design system**: `UX/design-system/README.md`
**Related spec**: `intent.md` and `specs/note-editor.md` in this workspace
**Reference status**: Approved — user, 2026-12-24

## Research Decisions

- Existing screens inspected: the editor toolbar (Checklist drawn, disabled), format row (active tile), body, read-only status, and the draft view of conflict recovery.
- Product decisions (user, 2026-12-24): ticked items are dimmed and struck through; items keep their place; Enter and Backspace rules as in FR-033; read-only notes show checkboxes that cannot be tapped.
- Editable input inventory: `editor_body` (existing).
- Design-system exceptions: approved by user, 2026-12-24 — a checkbox target of 44 x 32 instead of 48 x 48, so list rows stay 32 high.
- The draft view of conflict recovery keeps its approved frame; its items are drawn as in editor-checklist-readonly.
- Reused registered components: none apply; the toolbar tile and the active tile of the format row are reused but are not in the registry.

## Screen States

| Screen | State ID | Design source | Design node ID | Design node role | Design image | Viewport | Required regions | State controls | Reused components | Runtime fixture | Plan stage |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Editor | editor-checklist-ready | UX/claude-design/ChecklistIdle.dc.html | ChecklistIdle | screen-frame | design/mockup_editor-checklist-ready.png | 390x844 | primary-content; state-controls; persistent-controls | unticked and ticked `editor_checkbox`; `editor_tool_checklist` enabled, inactive; `editor_body`; bottom toolbar | None — no registered common component applies | checklist-ready | UI-01 |
| Editor | editor-checklist-keyboard | UX/claude-design/ChecklistKeyboard.dc.html | ChecklistKeyboard | screen-frame | design/mockup_editor-checklist-keyboard.png | 390x844 | primary-content; state-controls; persistent-controls; keyboard-open; system-ime | focused `editor_body` with the cursor in a blank item; `editor_checkbox`; `editor_tool_checklist` active; bottom toolbar | None — no registered common component applies | checklist-typing | UI-02 |
| Editor | editor-checklist-readonly | UX/claude-design/ChecklistReadOnly.dc.html | ChecklistReadOnly | screen-frame | design/mockup_editor-checklist-readonly.png | 390x844 | primary-content; state-controls; persistent-controls | dimmed `editor_checkbox` that cannot be changed; all nine tools disabled | None — no registered common component applies | checklist-readonly | UI-03 |

## System Chrome

- Status bar height: 62 dp, as in the stored editor screens.
- Dim scrim states: None

## IME State Coverage

| Screen | Input tag | Window viewport | Keyboard closed state | Keyboard open state | Dismissed state | Layout policy | Keyboard behavior | Required visible tags |
|---|---|---|---|---|---|---|---|---|
| Editor | editor_body | 390x844 | editor-checklist-ready | editor-checklist-keyboard | editor-checklist-ready | resize | screen-toolbar-stays-visible | editor_body; editor_checkbox; editor_tool_checklist |

- Toolbar stays visible (editor_body): the editor keeps its toolbar above the keyboard (note-editor#AC-030).

## State Details

### UI-01 — editor-checklist-ready

- Requirements: AC-028, AC-029, AC-040, AC-145, AC-146, AC-147, AC-157, AC-158
- Entry/exit and selected controls: Editable note with items, body not focused. Tapping a checkbox ticks or unticks it and does not open the keyboard
- Primary content and deterministic values: as in the design frame, fixture `checklist-ready`
- State controls: unticked and ticked `editor_checkbox`; `editor_tool_checklist` enabled, inactive; `editor_body`; bottom toolbar
- Persistent controls: top bar and bottom toolbar
- Exact copy and interactions: "Launch plan", "Before the release:", "Confirm the date" (ticked), "Send the draft announcement to the design and support teams for review", "Book the demo room", "Notes from Monday are in the shared folder."
- Accessibility/responsive behavior: each checkbox is announced as a checkbox with the item's text and tick; text scales and wraps beside the checkbox
- Visual anchors and icon identities: 20 checkbox with 8 gap to the text, centered on the item's first line; rows at least 32 high; wrapped lines align with the text; ticked fill `primary`, unticked outline `textSecondary`, active tool tile `accentPurple`
- Design-system exception: approved by user, 2026-12-24 — checkbox target 44 x 32
- Pen export check: render viewed, no missing glyphs

### UI-02 — editor-checklist-keyboard

- Requirements: AC-030, AC-142, AC-143, AC-144, AC-150, AC-151, AC-152
- Entry/exit and selected controls: Checklist turns the touched lines into items or back; the tool is active while every touched line is an item; Enter and Backspace follow FR-033
- Primary content and deterministic values: as in the design frame, fixture `checklist-typing`
- State controls: focused `editor_body` with the cursor in a blank item; `editor_checkbox`; `editor_tool_checklist` active; bottom toolbar
- Persistent controls: top bar and bottom toolbar above the keyboard
- Exact copy and interactions: "Launch plan", "Before the release:", "Confirm the date" (ticked), "Send the draft announcement to the design and support teams for review", "Book the demo room", "Notes from Monday are in the shared folder."
- Accessibility/responsive behavior: each checkbox is announced as a checkbox with the item's text and tick; text scales and wraps beside the checkbox
- Visual anchors and icon identities: 20 checkbox with 8 gap to the text, centered on the item's first line; rows at least 32 high; wrapped lines align with the text; ticked fill `primary`, unticked outline `textSecondary`, active tool tile `accentPurple`
- Design-system exception: approved by user, 2026-12-24 — checkbox target 44 x 32
- Pen export check: render viewed, no missing glyphs

### UI-03 — editor-checklist-readonly

- Requirements: AC-148, AC-149
- Entry/exit and selected controls: Read-only note; tapping a checkbox does nothing
- Primary content and deterministic values: as in the design frame, fixture `checklist-readonly`
- State controls: dimmed `editor_checkbox` that cannot be changed; all nine tools disabled
- Persistent controls: top bar with "Read-only" and the disabled toolbar
- Exact copy and interactions: "Launch plan", "Before the release:", "Confirm the date" (ticked), "Send the draft announcement to the design and support teams for review", "Book the demo room", "Notes from Monday are in the shared folder."
- Accessibility/responsive behavior: each checkbox is announced as a checkbox with the item's text and tick; text scales and wraps beside the checkbox
- Visual anchors and icon identities: 20 checkbox with 8 gap to the text, centered on the item's first line; rows at least 32 high; wrapped lines align with the text; ticked fill `primary`, unticked outline `textSecondary`, active tool tile `accentPurple`
- Design-system exception: approved by user, 2026-12-24 — checkbox target 44 x 32
- Pen export check: render viewed, no missing glyphs

## Planning Handoff

Standard mode: no implementation plan. Tests are tagged `state:<State ID>`.

## Verification Quickstart

Gates `ui-contract` and `ux-design`, design approval, then the `ui-verification` conformance review per state.
