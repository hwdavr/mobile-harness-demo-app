# Tasks — home-folders-search

Approved scope: [implementation-plan.md](implementation-plan.md) `## Slices` · Resume at the first
unchecked task of the current slice. Each task is done on Android and iOS.

## US-1 — Search notes on Home

- [x] T001 Search words match text the same way on both apps: every word, any order, partial words, case and accents ignored (AC-041, AC-042) — android 73535e3, ios 1dc698d
- [x] T002 [SUI] [L10N] The Home search field accepts text, offers clear and the search key, and has its label and identifiers (AC-036, AC-037) — android 73535e3, ios 1dc698d
- [x] T003 Home narrows the selected filter by title and full body as the user types, in list order (AC-005, AC-036, AC-037, AC-043) — android 73535e3, ios 1dc698d
- [x] T004 [SUI] [L10N] A search with no matching note shows the search empty message (AC-006) — android 73535e3, ios 1dc698d
- [x] T005 [SEC] The query survives filter changes, loading, failure with Retry and reloads, and is discarded when the session ends or changes (AC-038, AC-039, AC-040) — android 73535e3, ios 1dc698d
- [x] T006 [SUI] With the keyboard open the results scroll above it and the tab bar and add button are hidden; dismissing restores them and keeps the query (AC-036) — android 73535e3, ios 1dc698d

## US-2 — Search folders and notes on Folders

- [x] T007 Folders search has the note text and the account's shared items available, archived items excluded (AC-052, AC-053) — android 7801c5c, ios a644514
- [x] T008 [SUI] A query shows the matches under their parent folders in My Notes and Shared, including collapsed folders, in tree order; clearing restores the tree (AC-048, AC-050, AC-051, AC-056, AC-057, AC-058) — android 7801c5c, ios a644514
- [x] T009 [SUI] [L10N] The search shows no matches, loading, and failure with Retry (AC-054) — android 7801c5c, ios a644514
- [x] T010 [SUI] Result rows expand, collapse and open the add and actions sheets, with read-only limits for shared items (AC-049) — android 7801c5c, ios a644514
- [x] T011 Actions from the results keep the query and update the results; a create clears it and shows the new item (AC-059, AC-060) — android 7801c5c, ios a644514
- [x] T012 [SEC] The Folders query and results are discarded when the session ends or changes (AC-055) — android 7801c5c, ios a644514
- [x] T013 [SUI] With the keyboard open the Folders results scroll above it, and opening a sheet dismisses it (AC-049) — android 7801c5c, ios a644514
- [x] T014 The move-from-results journey is registered for both apps (AC-059) — android 7801c5c, ios a644514
- [x] T015 Final checks: code quality and coverage gates on both apps, conformance review of all 11 states, Product Document Update (archive-change.py) — code quality and coverage gates pass on both apps; UI review approved by user 2026-12-11; archive-change.py run 2026-12-12
