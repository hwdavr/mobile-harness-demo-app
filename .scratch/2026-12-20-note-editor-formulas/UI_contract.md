# UI Contract — Inline formulas

**Project design system**: `docs/product/design_system.md`
**Related spec**: `intent.md` and `specs/note-editor.md` in this workspace
**Reference status**: Approved — user, 2026-12-20

## Research Decisions

- Existing editor and formatting references: `.scratch/2026-12-19-note-editor-formatting/UI_contract.md`, including editor title and body keyboard states, and `UX/NotesApp.fig` editor frame 0:288. The latter passed a target-scoped strict export and was visually inspected.
- Product decisions: `intent.md` Clarifications. The formula control opens the approved sheet. The user approved the revised editable unavailable-formula state on 2026-12-20.
- Editable inputs: `editor_title`, `editor_body`, `formula_source`. Existing title/body states and their approved references are reused where unchanged. The formula sheet stays open over the keyboard. The keyboard reference asset is `docs/product/reference_components/iPhone 16/keyboard_light.png`.
- Design-system exceptions: existing approved compact editor rail exception only; no new exception is proposed.
- Reused registered components: sheet cancel button in formula sheets; Android implementation must also use its registered sheet heading. The design source has no matching registered sheet component nodes, so the candidate uses local visual layers; confirm reuse at implementation.

## Screen States

All states use the 390x844 full-window viewport and are shared between platforms. Approved frames use illustrative formula typography; renderer behavior still needs validation. The formula frames reuse the existing editor layouts and Rename sheet controls. The title keyboard state points directly to the existing approved editor-title-kb frame. Both title and body use the rendered editor frame when the keyboard is closed.

| Platform | Screen | State ID | Design source | Design node ID | Design node role | Design image | Viewport | Required regions | State controls | Reused components | Runtime fixture | Plan stage |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| both | Editor | formula-format-row | UX/NotesApp.fig | 0:14749 | screen-frame | design/mockup_formula-format-row.png | 390x844 | primary-content; state-controls; persistent-controls; toolbar | `editor_body`; `editor_format_formula` enabled; other format controls; Back; More | None — no registered shared component applies | fixture-formula-format-row | UI-01 |
| both | Editor | formula-insert-empty | UX/NotesApp.fig | 0:14800 | screen-frame | design/mockup_formula-insert-empty.png | 390x844 | primary-content; state-controls; persistent-controls; sheet | `formula_source` empty; `formula_cancel`; `formula_confirm` disabled | `Sheet cancel button` | fixture-formula-insert-empty | UI-02 |
| both | Editor | formula-insert-keyboard | UX/NotesApp.fig | 0:14928 | screen-frame | design/mockup_formula-insert-keyboard.png | 390x844 | primary-content; state-controls; persistent-controls; sheet; keyboard-open; system-ime | focused `formula_source` with `x^2`; `formula_cancel`; `formula_confirm` enabled | `Sheet cancel button` | fixture-formula-insert-keyboard | UI-03 |
| both | Editor | formula-invalid | UX/NotesApp.fig | 0:14992 | screen-frame | design/mockup_formula-invalid.png | 390x844 | primary-content; state-controls; persistent-controls; sheet; keyboard-open; system-ime; error | focused `formula_source` with invalid input; `formula_error`; `formula_cancel`; `formula_confirm` disabled | `Sheet cancel button` | fixture-formula-invalid | UI-04 |
| both | Editor | formula-edit-existing | UX/NotesApp.fig | 0:14862 | screen-frame | design/mockup_formula-edit-existing.png | 390x844 | primary-content; state-controls; persistent-controls; sheet | `formula_source` with `x^2`; `formula_cancel`; `formula_confirm` enabled | `Sheet cancel button` | fixture-formula-edit-existing | UI-05 |
| both | Editor | formula-rendered | UX/NotesApp.fig | 0:15057 | screen-frame | design/mockup_formula-rendered.png | 390x844 | primary-content; state-controls; persistent-controls; toolbar | `editor_body` with rendered `x^2`; formula tap target; bottom toolbar: `editor_tool_format`; `editor_tool_undo`; `editor_tool_redo`; Back; More | None — no registered shared component applies | fixture-formula-rendered | UI-06 |
| both | Editor | formula-readonly | UX/NotesApp.fig | 0:15111 | screen-frame | design/mockup_formula-readonly.png | 390x844 | primary-content; state-controls; persistent-controls; toolbar; status | read-only `editor_body` with rendered `x^2`; read-only status; disabled format and history | None — no registered shared component applies | fixture-formula-readonly | UI-07 |
| both | Editor | formula-title-keyboard | UX/NotesApp.fig | 0:14348 | screen-frame | design/mockup_formula-title-keyboard.png | 390x844 | primary-content; state-controls; persistent-controls; keyboard-open; system-ime | focused `editor_title`; `editor_body`; Back; More; toolbar dismissed | None — no registered shared component applies | fixture-formula-title-keyboard | UI-09 |
| both | Editor | formula-body-keyboard | UX/NotesApp.fig | 0:15161 | screen-frame | design/mockup_formula-body-keyboard.png | 390x844 | primary-content; state-controls; persistent-controls; keyboard-open; system-ime; toolbar | focused `editor_body`; bottom toolbar above keyboard: `editor_tool_format`; `editor_tool_undo`; `editor_tool_redo`; Back; More | None — no registered shared component applies | fixture-formula-body-keyboard | UI-10 |
| both | Editor | formula-unavailable | UX/NotesApp.fig | 0:15217 | screen-frame | design/mockup_formula-unavailable.png | 390x844 | primary-content; state-controls; persistent-controls; toolbar; error | editable `editor_body`; formula-unavailable explanation and preserved source; enabled formatting and available history; Back; More | None — no registered shared component applies | fixture-formula-unavailable | UI-11 |
| both | Editor | formula-wide-scroll | UX/NotesApp.fig | 0:15273 | screen-frame | design/mockup_formula-wide-scroll.png | 390x844 | primary-content; state-controls; persistent-controls; toolbar | editable `editor_body`; wide formula in horizontally scrollable viewport; Format; Undo; Back; More | None — no registered shared component applies | fixture-formula-wide-scroll | UI-12 |

## System Chrome

- Status bar height: 62 dp, matching the existing editor references.
- Dim scrim states: formula-insert-empty, formula-insert-keyboard, formula-invalid, formula-edit-existing.

## IME State Coverage

| Platform | Screen | Input tag | Window viewport | Keyboard closed state | Keyboard open state | Dismissed state | Layout policy | Keyboard behavior | Required visible tags |
|---|---|---|---|---|---|---|---|---|
| both | Editor | formula_source | 390x844 | formula-edit-existing | formula-insert-keyboard | formula-edit-existing | resize | sheet-stays-open | formula_source; formula_cancel; formula_confirm |
| both | Editor | editor_title | 390x844 | formula-rendered | formula-title-keyboard | formula-rendered | resize | screen-toolbar-dismissed | editor_title; editor_back |
| both | Editor | editor_body | 390x844 | formula-rendered | formula-body-keyboard | formula-rendered | resize | screen-toolbar-stays-visible | editor_body; editor_back; editor_tool_format; editor_tool_undo; editor_tool_redo |

- Toolbar stays visible (editor_body): existing formatting and history tools stay reachable while editing, per note-editor FR-017 AC-030.

## State Details

### UI-01 — formula-format-row
- Requirements: FR-019 AC-058–AC-062.
- Entry/exit and selected controls: Open Format while editing; formula opens the formula sheet; collapse returns to the toolbar.
- Primary content and deterministic values: Editable note with a body cursor and the existing nine-control row.
- State controls: Formula enabled; link disabled; other controls follow existing formatting behavior.
- Persistent controls: Back, More, title and body retain their existing behavior.
- Exact copy and interactions: Formula is labeled “Formula”; opening it preserves the original selection for cancel or confirmation.
- Accessibility/responsive behavior: Existing compact-rail exception applies; accessible labels and selection semantics remain available; horizontal scrolling follows the approved narrow-width behavior.
- Visual anchors and icon identities: Match the approved format row, with the formula glyph enabled.
- Design-system exception: Existing editor rail exception.
- Pen export check: Candidate frame rendered with font-provider access and viewed; no missing glyphs observed. User approved the design on 2026-12-20.

### UI-02 — formula-insert-empty
- Requirements: FR-005 AC-005, AC-114, AC-115.
- Entry/exit and selected controls: Open from Formula; Cancel closes without changing the selection; confirmation is unavailable until valid.
- Primary content and deterministic values: Empty formula source field and short input guidance in a modal sheet.
- State controls: `formula_source`, Cancel, disabled confirmation.
- Persistent controls: Editor remains visible behind the scrim; editing underneath is unavailable while the sheet is open.
- Exact copy and interactions: Draft copy “Formula”, “LaTeX”, “Cancel”, “Insert”; final copy is subject to design review.
- Accessibility/responsive behavior: Named controls; focus enters the sheet; 48x48 targets; supports large text and scrolls within safe areas.
- Visual anchors and icon identities: Use registered sheet heading and cancel components; surface, text and error tokens follow the design system.
- Design-system exception: None.
- Pen export check: Candidate frame rendered with font-provider access and viewed; no missing glyphs observed. User approved the design on 2026-12-20.

### UI-03 — formula-insert-keyboard

- Spacing (user change, 2026-12-23): under the buttons, 34 with the keyboard closed (UI-02, UI-05) and 12 with it open (UI-03, UI-04), per the design system, Bottom Buttons. User approved the updated frames on 2026-12-23.

- Requirements: FR-005 AC-005, AC-114, AC-117.
- Entry/exit and selected controls: Editing source in the insertion sheet with the system keyboard open; confirm inserts a valid formula.
- Primary content and deterministic values: Source `x^2`; authentic keyboard asset marked `system-ime`.
- State controls: Focused source, Cancel and enabled Insert remain visible above the keyboard.
- Persistent controls: The dimmed editor remains behind the sheet.
- Exact copy and interactions: Same as UI-02, with valid source and enabled Insert.
- Accessibility/responsive behavior: Sheet resizes or scrolls above the keyboard; real Android and iOS keyboards are checked separately; source and actions remain reachable.
- Visual anchors and icon identities: Sheet and controls match UI-02; keyboard asset is a reference, not application UI.
- Design-system exception: None.
- Pen export check: Candidate frame rendered with font-provider access and viewed; no missing glyphs observed. User approved the design on 2026-12-20.

### UI-04 — formula-invalid
- Requirements: FR-005 AC-114, AC-115.
- Entry/exit and selected controls: Invalid or unsupported source stays in the open sheet until corrected or canceled.
- Primary content and deterministic values: Invalid `\frac{`; visible error below the source field; keyboard open.
- State controls: Focused source, descriptive error, Cancel, disabled Insert.
- Persistent controls: Dimmed editor remains unchanged.
- Exact copy and interactions: Draft error “Check the formula and try again”; final error wording and unsupported-command explanation must be resolved during renderer assessment.
- Accessibility/responsive behavior: Error is associated with the source and announced; error state is not conveyed by color alone; controls remain reachable at large text sizes.
- Visual anchors and icon identities: Follow UI-03 with the design-system error token and visible error text.
- Design-system exception: None.
- Pen export check: Candidate frame rendered with font-provider access and viewed; no missing glyphs observed. User approved the design on 2026-12-20.

### UI-05 — formula-edit-existing
- Requirements: FR-005 AC-005, AC-114–AC-117.
- Entry/exit and selected controls: Tapping an editable formula opens its original source; Cancel leaves it unchanged; confirmation replaces it as one history step.
- Primary content and deterministic values: Source `x^2`, keyboard dismissed.
- State controls: Source, Cancel and enabled confirmation.
- Persistent controls: Dimmed note retains the original formula until confirmation.
- Exact copy and interactions: Draft confirmation label “Save”; Cancel preserves the original formula.
- Accessibility/responsive behavior: Same as UI-02, with an accessible formula editing label.
- Visual anchors and icon identities: Same sheet hierarchy as UI-02.
- Design-system exception: None.
- Pen export check: Candidate frame rendered with font-provider access and viewed; no missing glyphs observed. User approved the design on 2026-12-20.

### UI-06 — formula-rendered
- Requirements: FR-005 AC-005, AC-116, AC-117; FR-028 AC-110, AC-111.
- Entry/exit and selected controls: After insertion or reopening an editable note; tap formula to edit.
- Primary content and deterministic values: A paragraph containing rendered `x^2` inline with surrounding text.
- State controls: Atomic formula target, editor tools and history according to available history.
- Persistent controls: Back, More and title follow the existing editor.
- Exact copy and interactions: Formula is exposed accessibly with its source and an edit action; selection/deletion treats it as one unit.
- Accessibility/responsive behavior: Formula scales without clipping and has an accessible source; long formula behavior remains to be established with renderer feasibility.
- Visual anchors and icon identities: Inline formula aligns to the surrounding text baseline; existing toolbar is unchanged.
- Design-system exception: None.
- Pen export check: Candidate frame rendered with font-provider access and viewed; no missing glyphs observed. User approved the design on 2026-12-20.

### UI-07 — formula-readonly
- Requirements: FR-028 AC-112, AC-113; FR-017 AC-028.
- Entry/exit and selected controls: Open a supported formula in a note without edit permission; no edit action is offered.
- Primary content and deterministic values: Same inline `x^2` with read-only status.
- State controls: Formatting and history disabled; formula cannot be edited.
- Persistent controls: Existing Back and More access rules apply.
- Exact copy and interactions: Existing “Read-only” top-bar status; formula source remains accessible without edit action.
- Accessibility/responsive behavior: Read-only meaning is announced and the rendered formula does not rely on color.
- Visual anchors and icon identities: Match approved read-only editor reference; formula aligns inline.
- Design-system exception: None.
- Pen export check: Candidate frame rendered with font-provider access and viewed; no missing glyphs observed. User approved the design on 2026-12-20.

### UI-09 — formula-title-keyboard
- Requirements: FR-017 AC-030.
- Entry/exit and selected controls: Title focused; dismiss keyboard returns to UI-06.
- Primary content and deterministic values: Focused title and shared keyboard asset at the full viewport.
- State controls: Title remains reachable; toolbar is dismissed.
- Persistent controls: Back and More remain visible.
- Exact copy and interactions: Existing title behavior.
- Accessibility/responsive behavior: Focus and controls remain above the real keyboard.
- Visual anchors and icon identities: Match the existing approved title keyboard state.
- Design-system exception: None.
- Pen export check: Candidate frame rendered with font-provider access and viewed; no missing glyphs observed. User approved the design on 2026-12-20.

### UI-10 — formula-body-keyboard
- Requirements: FR-017 AC-030; FR-005 AC-005.
- Entry/exit and selected controls: Body focused; dismiss keyboard returns to UI-06.
- Primary content and deterministic values: Body with inline formula and shared keyboard asset.
- State controls: Body and toolbar, including Format, Undo and Redo.
- Persistent controls: Back and More.
- Exact copy and interactions: Formula can be tapped to edit; toolbar stays above the keyboard.
- Accessibility/responsive behavior: Input and actions remain reachable above the real keyboard.
- Visual anchors and icon identities: Existing editor body keyboard state plus inline formula.
- Design-system exception: Existing editor rail exception.
- Pen export check: Candidate frame rendered with font-provider access and viewed; no missing glyphs observed. User approved the design on 2026-12-20.

### UI-11 — formula-unavailable
- Requirements: FR-028 AC-113; FR-017 AC-028 and AC-040.
- Entry/exit and selected controls: Open an editable note containing an unsupported formula that can be preserved unchanged. Edit and save surrounding content; Back returns to the originating screen.
- Primary content and deterministic values: Surrounding note text and a visible fallback for the source `\therefore`; the proposed fallback reads “Formula unavailable” and displays the preserved source.
- State controls: Body is editable and formatting and available history controls are enabled. The fallback has no formula edit action.
- Persistent controls: Back, More and the ordinary save status. No “Editing unavailable” status is shown solely for the unsupported formula.
- Exact copy and interactions: “Formula unavailable” explains the fallback; the source is readable and accessible. The user approved the editable fallback design on 2026-12-20.
- Accessibility/responsive behavior: Screen reader announces the fallback and source, and the full source remains accessible without clipping; error is not communicated by color alone. The full source remains accessible; wide rendered formulas scroll horizontally as AC-118 specifies.
- Visual anchors and icon identities: Follow the editable editor reference for toolbar and safe areas; the fallback sits in the note body.
- Design-system exception: None.
- Pen export check: Revised editable state rendered with font-provider access and inspected. User approved the revised design on 2026-12-20.

### UI-12 — formula-wide-scroll
- Requirements: FR-005 AC-118.
- Entry/exit and selected controls: Open or insert a formula wider than the content area. Scroll it horizontally and tap to edit when permitted.
- Primary content and deterministic values: Surrounding note text and a wide rendered formula within a viewport bounded by the note content width.
- State controls: Formula scroll viewport and accessible formula source; Format and available history controls.
- Persistent controls: Back, More, title and editor toolbar.
- Exact copy and interactions: Scroll horizontally to reveal the full formula; its source remains accessible and editable when permitted.
- Accessibility/responsive behavior: Full source is exposed to screen readers; the viewport stays within safe areas and the content width at large text sizes.
- Visual anchors and icon identities: Reuse the approved editable editor layout; the formula viewport aligns with the note text edges.
- Design-system exception: None.
- Pen export check: Rendered and inspected with font-provider access; the illustrative expression exceeds the viewport and a scroll indicator is visible. User approved UI-12 on 2026-12-20.

## Line Spacing

At the user's request (2026-12-23) Android body lines are spaced as on iOS: 4 dp extra in the editor, 7 dp on the latest-version and draft views. Tall formulas take their own height.

## Planning Handoff

The approved design covers all inventoried inputs, including the editable formula-unavailable state. UI-12 was approved by the user on 2026-12-20. The formula example is illustrative typography, not evidence of renderer output.
