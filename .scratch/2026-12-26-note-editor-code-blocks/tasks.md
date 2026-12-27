# Tasks — note-editor-code-blocks

Approved scope: [implementation-plan.md](implementation-plan.md) `## Slices` · Resume at the first
unchecked task of the current slice. Each task covers both apps. An `AC-###` belongs to `code-blocks.md` in US-1 and
US-2, `app-navigation-and-settings.md` in US-3 and `settings-tab.md` in US-4, unless a task names another file.

## US-1 — Write, keep and copy code

- [x] T001 [SUI] Check of the segmented body on both apps: composing input in code with nothing changed or lost, sideways scroll, focus moving between fields with the keyboard open, Backspace at a field start; stop and ask if it fails (AC-006) — android 797bec9, ios 965867b
- [x] T002 [SEC] [OBS] A note body can hold code blocks that read, write and recover from drafts identically on both apps, with unsafe content left read-only (AC-025, AC-026, AC-028, AC-029, AC-030, AC-031; note-editor AC-028, AC-040, AC-041) — android 797bec9, ios 965867b
- [x] T003 Editing rules keep code safe across Backspace, Delete, Cut, typing, paste, Undo and delete, each edit staying in one block or text run (AC-036, AC-019, AC-020, AC-021, AC-022, AC-023, AC-050, AC-051) — android 797bec9, ios 965867b
- [x] T004 [SUI] [L10N] Code from the blocks panel adds a card with line numbers that scrolls sideways, works with large text and a screen reader, and saves like text (AC-001, AC-037, AC-038, AC-039, AC-040, AC-007, AC-011, AC-012, AC-013, AC-014, AC-024; note-editor AC-160, AC-161, AC-162, AC-187; document-blocks AC-001) — android 797bec9, ios 965867b
- [x] T005 [SUI] The user moves between text and code, a selection and Select All stay in one block or text run, and only Undo and Redo work on code (AC-015, AC-016, AC-017, AC-009, AC-010; note-editor AC-029, AC-030, AC-163, AC-058, AC-059, AC-060, AC-061, AC-062) — android 797bec9, ios 965867b
- [x] T006 [SEC] Code copies, cuts and pastes as plain text everywhere, including the conflict draft (AC-008, AC-032, AC-034, AC-035) — android 797bec9, ios 965867b
- [x] T007 [SUI] [L10N] The options sheet copies and deletes a block, offers Copy only where editing is not allowed, and announces Copied (AC-004, AC-005, AC-027, AC-047, AC-048, AC-049, AC-052, AC-053, AC-054, AC-055) — android 797bec9, ios 965867b

## US-2 — Highlight code by language

- [x] T008 [SEC] Confirm the sandbox on the project's emulator and the library's compile level, then bundle highlight.js with its licence and one token script used by both apps (AC-042, AC-044) — android 092babf, ios 4f4775c
- [x] T009 [SEC] [OBS] Code is colored on the device within size and time bounds, and stays plain and usable when highlighting fails (AC-042, AC-043, AC-044) — android 092babf, ios 4f4775c
- [x] T010 [SUI] [L10N] The user picks one of sixteen languages; unknown and missing languages show Plain Text and are kept (AC-002, AC-041, AC-045, AC-056, AC-003, AC-046) — android 092babf, ios 4f4775c

## US-3 — Use the app in dark theme

- [x] T011 [SUI] Both apps follow the device theme on every screen, including editor text, formulas, system bars and launch, with light unchanged (AC-008, AC-009, AC-011, AC-012, AC-013; code-blocks AC-057) — android 666e0da, ios 8371964
- [x] T012 [SUI] A device theme change keeps the screen and input, and a dark start draws no light screen (AC-010, AC-014) — android 666e0da, ios 8371964
- [x] T013 [SUI] The add-name, rename and description sheets leave 12 under their buttons with the keyboard open (SC-009) — android 666e0da, ios 8371964

## US-4 — Choose the theme in Settings

- [x] T014 [SEC] [OBS] The theme choice is kept on the device, survives restart and sign-out, and falls back to System (AC-018, AC-020, AC-021) — android 7eecd05, ios 0b35616
- [x] T015 [SUI] [L10N] Settings shows the Theme row and its choices, which apply at once and override the device (AC-014, AC-015, AC-016, AC-017, AC-019) — android 7eecd05, ios 0b35616
- [x] T016 Final checks: conformance review of every UI_contract state, code quality gates and coverage on both apps, Product Document Update (archive-change.py) — android 7eecd05, ios 0b35616
