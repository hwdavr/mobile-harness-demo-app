# Tasks — note-editor-formatting

Approved scope: [implementation-plan.md](implementation-plan.md) `## Slices` · Resume at the first unchecked task of the current slice.

## US-1 — Editor status and loading

- [x] T001 [SUI] Add the shared shimmer registry rows and the two approved design-system exceptions to the design system, create one shared shimmer per platform, and make Home's loading folder strip use it with its animated look unchanged and the plain fill when motion is reduced (AC-103, AC-104, AC-105) — android c8a90b0, ios d9b0a79
- [x] T002 [SUI] [L10N] Replace the loading ring and label with the shimmering skeleton (title bar above seven lines, Back visible, static under reduced motion, announced once, fits largest text and right-to-left), keep open and load-error behavior, and never show a title early (AC-012, AC-013, AC-084, AC-085, AC-086, AC-087, AC-088, AC-106) — android c8a90b0, ios d9b0a79
- [x] T003 [SUI] [L10N] Move the draft status out of the line above the title into the top bar between Back and More, derive one status by precedence (Saving…, Pending sync, Read-only, Editing unavailable), keep it on one line with an ellipsis, expose and announce it politely, and remove the old status line, badge and outline (AC-014, AC-089, AC-090, AC-091, AC-092, AC-093, AC-094, AC-095, AC-096, AC-107, AC-108, AC-109) — android c8a90b0, ios d9b0a79
- [x] T004 [SUI] [L10N] Show "Draft not saved locally" with Retry in a fixed banner on both platforms, announced assertively and wrapping, with no draft status while it or a dialog applies, and keep the save-failure, draft-persistence-failure and conflict dialogs unchanged (AC-037, AC-038, AC-039, AC-098, AC-099, AC-100, AC-101, AC-102) — android c8a90b0, ios d9b0a79
- [x] T005 Keep local draft retention working with the new presentation: leaving, restart and exact-generation cleanup (AC-022, AC-023, AC-024) — android c8a90b0, ios d9b0a79

## US-2 — Format text

- [x] T006 [SEC] Promote the revised shared content-classification scenario, update the delivered classification tests, read and write the five marks on a version-1 document (fail closed, canonical write, unmarked documents saved exactly as before), and keep unsupported content byte-identical (AC-028, AC-040, AC-041, AC-056, AC-068, AC-069, AC-070, AC-071) — android 7dec808, ios c3a40d2
- [x] T007 Build the framework-free styled-text model and the shared formatting-model scenario on both platforms: toggle, Body, active marks, edit derivation, typing marks and newline continuation (AC-001, AC-002, AC-003, AC-004, AC-043, AC-044, AC-045, AC-046, AC-047, AC-048, AC-050, AC-051, AC-063, AC-064) — android 7dec808, ios c3a40d2
- [x] T008 [SUI] [L10N] Enable the nine-tool rail with Format, open and collapse the text-format row with link and formula visible and disabled, keep focus, selection and keyboard, show active marks with accessible names and states, and keep the toolbar or row directly above the keyboard while the body is focused (AC-029, AC-030, AC-058, AC-059, AC-060, AC-061, AC-065, AC-066) — android 7dec808, ios c3a40d2
- [x] T009 [SUI] Edit the body through the real input paths: Android `TextFieldValue` with a mark-drawing transformation, iOS `UITextView` bridge with plain copy, cut and paste and no rewrite during composition, so typing, input methods, dictation and paste lose or alter no text (AC-049) — android 7dec808, ios c3a40d2
- [x] T010 [SEC] [OBS] Treat formatting as an edit and keep it in the encrypted local draft additively: autosave of formatting-only changes, no edit for a toggle at a cursor, draft recovery with formatting, old drafts still opening, bounded mark validation, cap failures kept truthful and content-free in diagnostics, kept conflict drafts retaining formatting (AC-067, AC-072, AC-073, AC-074, AC-075, AC-076, AC-079) — android 7dec808, ios c3a40d2
- [x] T011 [SUI] [L10N] Guard read-only, unsupported and recovery notes against formatting controls, and show the conflicting draft formatted and read-only with Copy draft copying plain text (AC-011, AC-055, AC-057, AC-062, AC-077, AC-078) — android 7dec808, ios c3a40d2

## US-3 — Undo and redo

- [x] T012 Build the bounded delta edit history on both platforms with the shared history scenario: merge typing within one second, start a new step for format, paste and delete, keep the latest 100 steps (AC-080, AC-081) — android cae197a, ios b634103
- [x] T013 [SUI] [L10N] Enable Undo and Redo on the toolbar and the keyboard shortcuts (Ctrl+Z, Ctrl+Shift+Z, Ctrl+Y on Android; the system routes on iOS), enabled only when a step exists, saved like any edit, leaving the title alone (AC-009, AC-052, AC-053, AC-054) — android cae197a, ios b634103
- [x] T014 Reset the history on reopen, on switching to the latest version and on newer content, and keep it disabled for read-only notes and during recovery (AC-010, AC-082, AC-083) — android cae197a, ios b634103
- [x] T015 Final checks: quality gates, coverage and architecture checks on both apps, the registered editor journeys, the conformance review of UI-01 to UI-26, and the Product Document Update (archive-change.py) — android cae197a, ios b634103
