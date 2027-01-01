# Mermaid UX redesign evidence

## Review

The user rejected the original candidate and requested GPT-6.2 Sol with medium reasoning effort. The redesign stage used that model and effort. The approved specification and its 19 state IDs and fixtures remain the basis of the new contract. The repository Skill interface was unavailable, so the Stage 2 workflow, UX design, UI design tool, and OpenPencil skills were read and applied from their files.

The approved design is in [NotesApp.fig](../../../UX/NotesApp.fig). The rejected candidate and its contract are preserved as historical evidence. See [current contract](../UI_contract.md) and [previous contract](../design/sol/rejected-contract.md).

- [Editing](../design/sol/review-editing.png) shows the named Mermaid card, mode switch, numbered source, four templates and both source keyboard states.
- [Chart states](../design/sol/review-chart.png) shows the inline chart, source-required and rendering messages, and read-only viewing.
- [Editor context](../design/sol/review-editor-context.png) shows title and body input, replace confirmation, conflict recovery and protected documents.
- [Viewer and options](../design/sol/review-viewer-actions.png) shows the large canvas, grouped zoom controls, share error, and both Copy states.

The interface uses the [Notes App Design System](../../../UX/design-system/README.md) without exceptions. Android's registered Sheet heading is represented by instances in UI-12 and UI-19. The shared table lists only components that apply on both platforms, and iOS retains its existing heading pattern. Dark mode follows the semantic tokens. All 19 states use complete frames.

## Verification

- Predesign inventories passed for [Android](../design/sol/inventory-android.log) and [iOS](../design/sol/inventory-ios.log).
- The fresh-reopen [geometry snapshot](../design/sol/bounds.json) confirms 19 phone artboards and one Sheet heading component with at least 32 units of clearance from existing artboards and from one another. The layout checks cover mode and template labels, the three input carets, viewer target sizes, option state, Advanced tile visibility and conflict action spacing.
- [Archive preservation](../design/sol/archive-preservation.log) confirms 23,575 original records kept their GUID, name, type and parent. The [20 reviewed hunks](../design/sol/reviewed-hunks.json) are the new frames and Sheet heading. [Normalization](../design/sol/normalization.json) reported no pre-existing structural changes.
- Each scale-1 export was visually inspected for copy, control visibility, chrome, contrast, clipping and graph legibility. Only final frames are mapped in the contract. Each PNG is 390×844 and has a source-bound layout with the same candidate SHA-256. See [verification](../design/sol/verification.log) and [layout checks](../design/sol/layout-checks.log).
- The four keyboard states use the existing authentic iPhone 16 keyboard reference at the contract width. The candidate's real-IME and native conformance checks belong to the later testing stage on each platform.
- OpenPencil required permission to render using its font provider. The offline document font inventory disables online providers and reports substitutions, including Roboto Mono. The target-frame export logs use the renderer with providers enabled and contain no substitution or missing-glyph warnings. The [strict source export](../design/sol/strict-font-export.log) also passed.
- Full UX gates passed for [Android](../design/sol/ux-android.log) and [iOS](../design/sol/ux-ios.log). The gates verified all 19 candidate mappings.
- Before promotion, the canonical source, rejected candidate and approved specification hashes matched their pre-redesign values.

## Fullscreen zoom-bar feedback

The supplied [zoom-bar reference](../design/sol/references/fullscreen-zoom-bar.png) is preserved byte-for-byte. The fullscreen viewer and the share-error underlay now use a floating white pill with a lavender border and shadow. Minus and plus surround a 100% readout, followed by a tinted Fit to Screen chip with a fit icon. The chip uses dark text and icon colors for contrast on the lavender fill. The readout is text and the existing three actions each retain a 48-unit minimum target.

The [fullscreen viewer](../design/sol/mockup_mermaid-viewer.png), [share-error overlay](../design/sol/mockup_mermaid-share-error.png) and [review sheet](../design/sol/review-viewer-actions.png) were visually inspected after the candidate reopened. The [scope comparison](../design/sol/zoom-scope-check.log) found geometry and rendered pixels identical in the other 17 frames. Pixel changes in the two edited frames are confined to the pill and its shadow. All 19 layout extracts match the revised candidate hash. Archive preservation and the full Android and iOS UX gates passed again.

## Approval and promotion

The user approved the revised design on 2027-01-01. The [UI contract](../UI_contract.md) records approval and points all 19 screen references to the canonical source. The promoted file matches the approved candidate byte-for-byte. The fresh canonical PNGs and extracted layouts match all 19 approved references. The final Android and iOS UX gates passed.

The [promotion log](../design/sol/promotion.log), [canonical verification](../design/sol/canonical-verification.log), and [comparison log](../design/sol/canonical-comparison.log) retain the evidence. The first rejected candidate is preserved.

**Status** — Approved and promoted.
