# Tasks — note-editor

Approved scope: [implementation-plan.md](implementation-plan.md) `## Slices` · Resume at the first unchecked task of the current slice.

## US-1 — Open and locally draft supported notes

**Slice**: `US-1`

- [x] T001 [US-1] [SUI] [L10N] [NAV] [SEC] Open existing and Home-created notes from approved entry points and persist/restore supported edits as encrypted, account-isolated local drafts with explicit pending-sync status (note-editor AC-012, AC-013, AC-014, AC-015, AC-016, AC-022, AC-023, AC-037, AC-038, AC-039). (android b5de468, ios f2e7074)
- [x] T002 [US-1] [SUI] [L10N] [SEC] Preserve unsupported content as read-only and keep deferred toolbar actions inert while honoring the real keyboard boundary (note-editor AC-028, AC-029, AC-030). (android b5de468, ios f2e7074)
- [x] T003 [US-1] [NAV] [L10N] Keep existing Folders collections, tree, collection lists, search behavior and note entry working (folders-tab AC-001, AC-002, AC-003, AC-018, AC-019, AC-020, AC-021, AC-048, AC-049, AC-050, AC-051, AC-052, AC-053, AC-054, AC-055, AC-056, AC-057, AC-058). (android b5de468, ios f2e7074)
- [x] T004 [US-1] [SUI] [L10N] [NAV] Present and dismiss the approved More sheet while all mutations remain disabled until the backend contract is approved (note-editor AC-031, AC-033, AC-036). (android b5de468, ios f2e7074)

## US-2 — Synchronize and manage notes safely

**Slice**: `US-2`

- [x] T005 [US-2] [API] [SEC] Deliver the approved backend specification (`NotesAppBackend/docs/product/2026-12-16-note-editor-sync/spec_v1.md`) with real PostgreSQL evidence for atomic version-checked saves and retry-safe creation; align `sharedContracts/openapi.yaml` and shared scenarios. (android uncommitted (commit pending user approval), ios uncommitted (commit pending user approval))
- [x] T010 [US-2] [SUI] [SEC] Classify stored content as editable or read-only and save editable notes as unformatted documents, keeping paragraph ids (note-editor AC-040, AC-041). (android uncommitted (commit pending user approval), ios uncommitted (commit pending user approval))
- [x] T006 [US-2] [API] [OBS] [SEC] Synchronize local drafts and reconcile save failure, unknown outcomes, conflicts, account changes and exact-generation cleanup without stale overwrites or duplicate notes (note-editor AC-017, AC-018, AC-019, AC-020, AC-021, AC-024, AC-025, AC-026, AC-027, AC-042). (android uncommitted (commit pending user approval), ios uncommitted (commit pending user approval))
- [x] T007 [US-2] [SUI] [L10N] [NAV] [API] [SEC] Enable eligible More actions with save coordination, permission gates, preserved drafts and failure recovery (note-editor AC-032, AC-034, AC-035; folders-tab AC-059). (android uncommitted (commit pending user approval), ios uncommitted (commit pending user approval))
- [x] T008 [US-2] [NAV] [L10N] [API] [SEC] Create notes from Folders and retain creation results and search context behavior (folders-tab AC-026, AC-027, AC-028, AC-029, AC-030, AC-060). (android uncommitted (commit pending user approval), ios uncommitted (commit pending user approval))
- [ ] T009 [US-2] [NAV] Complete final quality gates, independent review and Product Document Update.

## Slices

| Slice | Title | Tasks |
|---|---|---|
| US-1 | Open and locally draft supported notes | T001-T004 |
| US-2 | Synchronize and manage notes safely | T005-T010 |
