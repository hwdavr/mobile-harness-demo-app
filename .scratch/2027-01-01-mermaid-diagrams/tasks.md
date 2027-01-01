# Tasks — mermaid-diagrams

Scope: [implementation plan](implementation-plan.md) · Resume at the first unchecked task of the current slice when approved.

## US-1 — Author and preserve a diagram

- [x] T001 [SEC] Recognize a losslessly preservable Mermaid block while keeping malformed documents protected, and round-trip it without changing neighboring content (mermaid-diagrams#AC-010, AC-036, AC-037; note-editor#AC-028, AC-040, AC-041). — android 7998c5a, ios c328469
- [x] T002 [SUI] [L10N] Use the Advanced blocks picker to insert exactly one editable diagram and regain source focus while preserving ordinary picker behavior (mermaid-diagrams#AC-001, AC-014, AC-015, AC-016, AC-017; document-blocks#AC-001; note-editor#AC-160, AC-161, AC-162, AC-187). — android 7998c5a, ios c328469
- [x] T003 [SUI] Edit source with expected toolbar, IME, selection, history and explicit Delete behavior (mermaid-diagrams#AC-018, AC-019, AC-020; note-editor#AC-029, AC-030, AC-163). — android 7998c5a, ios c328469
- [x] T004 [SUI] [L10N] Select a starter template, keep edits on Cancel, and restore replaced source with Undo (mermaid-diagrams#AC-002, AC-030, AC-031, AC-032). — android 7998c5a, ios c328469
- [x] T005 [NAV] [OBS] Save and reopen encoded source on either platform, or recover the exact pending draft after failure, delayed acknowledgement or restart (mermaid-diagrams#AC-007, AC-008, AC-021, AC-034, AC-035). — android 7998c5a, ios c328469
- [x] T006 [SEC] [OBS] Preserve a conflicting diagram draft without modifying the stored latest note and allow source copy from its protected view (mermaid-diagrams#AC-009, AC-022). — android 7998c5a, ios c328469

## US-2 — Inspect and reuse a diagram

- [x] T007 [OBS] Prove the bundled Mermaid script renders the four templates in the real Android sandbox and iOS JavaScriptCore inside the apps, within the heap and time limits; if either fails, stop and return to the user (mermaid-diagrams#AC-013). — android b5ca991, ios 95d388f
- [x] T008 [OBS] Let code highlighting and diagrams share Android's single sandbox connection, each unaffected when the other fails. — android b5ca991, ios 95d388f
- [x] T009 [SEC] Accept only the approved syntax, and turn Mermaid's result into plain shapes and a self-contained SVG with no links, styles or external content (mermaid-diagrams#AC-023, AC-024, AC-025, AC-026, AC-027, AC-029). — android b5ca991, ios 95d388f
- [x] T010 [SUI] [L10N] [SEC] Draw the chart natively in light and dark, with distinct empty, invalid, unsupported and failed results and no network request (mermaid-diagrams#AC-003, AC-011, AC-013, AC-028, AC-033). — android b5ca991, ios 95d388f
- [x] T011 [SUI] [NAV] Enlarge and inspect the current chart, use the zoom and Fit controls and return without losing context, including in read-only notes (mermaid-diagrams#AC-004, AC-006). — android b5ca991, ios 95d388f
- [x] T012 [L10N] [NAV] [OBS] [SEC] Copy exact source and present a scoped SVG share through the OS with cancellable and recoverable behavior (mermaid-diagrams#AC-005, AC-012). — android b5ca991, ios 95d388f
- [x] T013 Complete conformance review for all 19 approved states on both platforms, pass quality and security gates, and archive verified product requirements. — android b5ca991, ios 95d388f
