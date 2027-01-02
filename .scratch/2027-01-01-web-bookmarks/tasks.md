# Tasks — web-bookmarks

Approved scope: [implementation-plan.md](implementation-plan.md) `## Slices` · Resume at the first unchecked task of the current slice.

## US-1 — Save and revisit an address

- [x] T001 [SEC] Both apps accept, reject and trim the same addresses (web-bookmarks#AC-001, AC-002, AC-028). — android 7a9abaa, ios c1ef04f
- [x] T002 [SEC] A stored bookmark round-trips with its identity, details and neighbors unchanged, and unsupported bookmark data keeps the note read-only with a placeholder (web-bookmarks#AC-024, AC-027, AC-033, AC-034; note-editor#AC-028, AC-040, AC-041). — android 7a9abaa, ios c1ef04f
- [x] T003 [SUI] [L10N] Choose Web bookmark in the Add panel, enter an address and get one card with its host as title in the right place (web-bookmarks#AC-005, AC-006, AC-018; document-blocks#AC-001; note-editor#AC-160, AC-161, AC-162, AC-187, AC-188). — android 7a9abaa, ios c1ef04f
- [x] T004 [SUI] Editing text around a card leaves it intact, with the toolbar and keyboard behaving as approved (web-bookmarks#AC-026; note-editor#AC-029, AC-030, AC-163). — android 7a9abaa, ios c1ef04f
- [x] T005 [SUI] [L10N] Edit a bookmark in place or delete it after confirmation, each undone and redone in one step, and never in a read-only note (web-bookmarks#AC-007, AC-009, AC-012, AC-020). — android 7a9abaa, ios c1ef04f
- [x] T006 [NAV] An unfinished address survives recreation of the editor and is discarded on Cancel (web-bookmarks#AC-008). — android 7a9abaa, ios c1ef04f
- [x] T007 [NAV] [SEC] [L10N] Tapping a card opens the saved address in the browser and returns to the same note, or explains the failure (web-bookmarks#AC-010, AC-011, AC-029). — android 7a9abaa, ios c1ef04f
- [x] T008 [OBS] Bookmarks survive restart, failed or uncertain saves and conflicts, and reopen the same on the other platform (web-bookmarks#AC-019, AC-021, AC-022, AC-023). — android 7a9abaa, ios c1ef04f

## US-2 — Recognize a page from its details

- [x] T009 [SEC] Prove in both apps that a page can be fetched over TLS from an address the app has checked, and that bad certificates are refused; if either fails, stop and return to the user (web-bookmarks#AC-013). — android 094f366, ios 966fe21
- [x] T010 [SEC] No page request reaches an HTTP, non-public or unverified destination, directly or through a redirect (web-bookmarks#AC-014, AC-016). — android 094f366, ios 966fe21
- [x] T011 [SEC] [OBS] Page text becomes bounded plain-text details, and neither requests nor logs reveal private data (web-bookmarks#AC-003, AC-030). — android 094f366, ios 966fe21
- [x] T012 [SUI] [L10N] [OBS] Saving a new or changed address shows progress and commits exactly once within three seconds, and never after cancel or access loss (web-bookmarks#AC-004, AC-015, AC-017, AC-025, AC-031, AC-032). — android 094f366, ios 966fe21
- [x] T013 [NAV] Looked-up details persist after the sheet closes and the note is reopened (web-bookmarks#AC-013). — android 094f366, ios 966fe21
- [x] T014 Complete the conformance review of all 15 states on both platforms, pass the quality and security gates, and archive the verified requirements. — android 094f366, ios 966fe21
