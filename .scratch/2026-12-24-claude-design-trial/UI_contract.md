# UI Contract — Claude Design trial: formula sheet

**Project design system**: `UX/design-system/README.md`
**Related spec**: `.scratch/2026-12-24-formula-sheet-preview/` (delivered behavior, unchanged)
**Reference status**: Approved — user, 2026-12-24

## Research Decisions

- Inspected: both apps' delivered formula sheets and their approved OpenPencil frames. The trial redraws the same four states; no app code or behavior changes.
- Product questions resolved before design: none; behavior is as delivered.
- Editable input inventory: `formula_source`.
- Design-system exceptions: None.
- Reused registered components: Sheet cancel button.

## Screen States

| Screen | State ID | Design source | Design node ID | Design node role | Design image | Viewport | Required regions | State controls | Reused components | Runtime fixture | Plan stage |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Editor | formula-insert-empty | UX/claude-design/FormulaInsertEmpty.dc.html | FormulaInsertEmpty | screen-frame | design/mockup_formula-insert-empty.png | 390x844 | primary-content; state-controls; persistent-controls; sheet | `formula_source` empty; `formula_preview` hint; `formula_cancel`; `formula_confirm` disabled | `Sheet cancel button` | fixture-formula-insert-empty | UI-01 |
| Editor | formula-insert-keyboard | UX/claude-design/FormulaInsertKeyboard.dc.html | FormulaInsertKeyboard | screen-frame | design/mockup_formula-insert-keyboard.png | 390x844 | primary-content; state-controls; persistent-controls; sheet; keyboard-open; system-ime | focused `formula_source` with a `pmatrix`; rendered `formula_preview`; `formula_cancel`; `formula_confirm` enabled | `Sheet cancel button` | fixture-formula-insert-keyboard | UI-02 |
| Editor | formula-invalid | UX/claude-design/FormulaInvalid.dc.html | FormulaInvalid | screen-frame | design/mockup_formula-invalid.png | 390x844 | primary-content; state-controls; persistent-controls; sheet; keyboard-open; system-ime | focused `formula_source` invalid; `formula_error`; raw source in `formula_preview`; `formula_cancel`; `formula_confirm` disabled | `Sheet cancel button` | fixture-formula-invalid | UI-03 |
| Editor | formula-edit-existing | UX/claude-design/FormulaEditExisting.dc.html | FormulaEditExisting | screen-frame | design/mockup_formula-edit-existing.png | 390x844 | primary-content; state-controls; persistent-controls; sheet | `formula_source` with `x^2`; rendered `formula_preview`; `formula_cancel`; `formula_confirm` (Update) | `Sheet cancel button` | fixture-formula-edit-existing | UI-04 |

## System Chrome

- Status bar height: 62 dp, as in the existing editor frames.
- Dim scrim states: formula-insert-empty, formula-insert-keyboard, formula-invalid, formula-edit-existing.

## IME State Coverage

| Screen | Input tag | Window viewport | Keyboard closed state | Keyboard open state | Dismissed state | Layout policy | Keyboard behavior | Required visible tags |
|---|---|---|---|---|---|---|---|---|
| Editor | formula_source | 390x844 | formula-edit-existing | formula-insert-keyboard | formula-edit-existing | resize | sheet-stays-open | formula_source; formula_cancel; formula_confirm |

## State Details

### UI-01 — formula-insert-empty
- Requirements: FR-005 AC-114, AC-115, AC-121, AC-123.
- Entry/exit and selected controls: Open from Formula; Cancel closes.
- Primary content and deterministic values: Title "Insert formula"; field label "LaTeX formula"; "Preview"; "Enter a formula to preview it."; Cancel, Insert.
- State controls: `formula_source` empty; `formula_preview` hint; `formula_cancel`; `formula_confirm` disabled.
- Persistent controls: Dimmed editor behind the sheet.
- Exact copy and interactions: As above.
- Accessibility/responsive behavior: Labelled field, announced error, 48x48 targets; content scrolls, buttons stay visible; bottom spacing per the design system, Bottom Buttons.
- Visual anchors and icon identities: Drag handle, title, outlined field with floating label, error, Preview heading and area, two equal-width buttons.
- Design-system exception: None.
- Export check: extracted from the stored copy and viewed; no missing glyphs.

### UI-02 — formula-insert-keyboard
- Requirements: FR-005 AC-005, AC-120, AC-122.
- Entry/exit and selected controls: Typing valid source; Insert confirms.
- Primary content and deterministic values: Source is a `pmatrix` with a sum, an integral and a fraction; preview renders it.
- State controls: focused `formula_source` with a `pmatrix`; rendered `formula_preview`; `formula_cancel`; `formula_confirm` enabled.
- Persistent controls: Dimmed editor behind the sheet.
- Exact copy and interactions: As above.
- Accessibility/responsive behavior: Labelled field, announced error, 48x48 targets; content scrolls, buttons stay visible; bottom spacing per the design system, Bottom Buttons.
- Visual anchors and icon identities: Drag handle, title, outlined field with floating label, error, Preview heading and area, two equal-width buttons.
- Design-system exception: None.
- Export check: extracted from the stored copy and viewed; no missing glyphs.

### UI-03 — formula-invalid
- Requirements: FR-005 AC-114, AC-121.
- Entry/exit and selected controls: Stays open until corrected or canceled.
- Primary content and deterministic values: Error "Enter a valid formula before inserting."; preview shows `\frac{` in secondary text.
- State controls: focused `formula_source` invalid; `formula_error`; raw source in `formula_preview`; `formula_cancel`; `formula_confirm` disabled.
- Persistent controls: Dimmed editor behind the sheet.
- Exact copy and interactions: As above.
- Accessibility/responsive behavior: Labelled field, announced error, 48x48 targets; content scrolls, buttons stay visible; bottom spacing per the design system, Bottom Buttons.
- Visual anchors and icon identities: Drag handle, title, outlined field with floating label, error, Preview heading and area, two equal-width buttons.
- Design-system exception: None.
- Export check: extracted from the stored copy and viewed; no missing glyphs.

### UI-04 — formula-edit-existing
- Requirements: FR-005 AC-115, AC-116, AC-120, AC-123.
- Entry/exit and selected controls: Tap an existing formula; Update replaces it, Cancel keeps it.
- Primary content and deterministic values: Title "Edit formula"; Update.
- State controls: `formula_source` with `x^2`; rendered `formula_preview`; `formula_cancel`; `formula_confirm` (Update).
- Persistent controls: Dimmed editor behind the sheet.
- Exact copy and interactions: As above.
- Accessibility/responsive behavior: Labelled field, announced error, 48x48 targets; content scrolls, buttons stay visible; bottom spacing per the design system, Bottom Buttons.
- Visual anchors and icon identities: Drag handle, title, outlined field with floating label, error, Preview heading and area, two equal-width buttons.
- Design-system exception: None.
- Export check: extracted from the stored copy and viewed; no missing glyphs.
