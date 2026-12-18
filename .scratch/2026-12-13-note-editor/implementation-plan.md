# Implementation Plan — Note editor and bottom toolbar

**Feature ID**: `note-editor`
**Workspace**: `.scratch/2026-12-13-note-editor/`
**Workflow**: harness-planning
**Lane**: sliced
**Date**: 2026-12-14
**Status**: Approved — user, 2026-12-14; scope amendment — user, 2026-12-14; amendment (backend contract, content editability) approved — user, 2026-12-16; amendment (conflicting draft kept as history, AC-042) approved — user, 2026-12-16; AC-030 coverage layer exception approved — user, 2026-12-16

## Product Requirements

| Artifact | Capability file | Requirement IDs | Approved SHA-256 | Approved by / date |
|---|---|---|---|---|
| `intent.md` | — | SC-001–SC-006 | `571dba4b48dd2b44191f11c388bd2398f1bb682bb02602d5219a6265f07451a1` | user, 2026-12-14; scope amendment approved by user, 2026-12-14; amendment approved by user, 2026-12-16 |
| `specs/note-editor.md` | `docs/product/requirements/note-editor.md` | ADDED FR-012–FR-018 | `b4fa168b798263d5f0cb8e3b4008df2677d2bfb389eca57bafde094800858ae9` | user, 2026-12-14; amendment approved by user, 2026-12-16; draft-history amendment (AC-042) approved by user, 2026-12-16 |
| `specs/folders-tab.md` | `docs/product/requirements/folders-tab.md` | MODIFIED FR-001, FR-007, FR-009, FR-016 | `af01b0834d063c8945e13ad8a6a227f26c40663b7883021a26a1d0f642bde5ad` | user, 2026-12-14 |

## Summary

Deliver the editor in two independently verified slices on Android and iOS. US-1 implements secure, account-isolated local drafts and editor behavior without claiming remote save; US-2 enables remote creation, synchronization, conflict recovery and eligible management actions only after the backend contract and real PostgreSQL evidence pass.

## Technical Context

- **Platforms in scope**: Android and iOS.
- **Language/Version**: Kotlin / Java 17; Swift / Xcode 16+.
- **Primary dependencies**: Compose, Hilt, Retrofit; SwiftUI, URLSession; platform cryptography and key storage. No new external library assumed.
- **Storage**: account-scoped encrypted transactional draft records and protected device keys; see Phase 1.
- **Network/API**: US-1 uses existing read paths only and never sends note mutations. US-2 uses existing item reads/management APIs plus, per the approved backend specification, retry-safe `POST /v1/notes` and `PATCH /v1/notes/{itemID}`; no format field. Neither is implemented yet.
- **Testing**: maintained unit, shared JSON integration and on-device journey and UI tests; state conformance captures; backend PostgreSQL integration evidence. Ephemeral device exploration is supplemental.
- **Target platform**: Android minSdk 24 / targetSdk 34; iOS 18+; supported simulator/device runtimes, keyboard and secure storage.
- **Constraints**: preserve saved and draft versions, isolate accounts, no user content in diagnostics, localized accessible controls.
- **Unknowns**: None for proposed mobile decisions; the backend contract is specified, but its implementation and service guarantees remain gated dependencies, not existing facts. UX references remain under review.

## Rule Applicability

| Rule ID | Rule document | Decision | Feature-specific trigger or reason | Planned work and evidence |
|---|---|---|---|---|
| ARCH | `android-architecture.md` / `ios-architecture.md` | Required | State, domain and repositories | Separate presentation, domain, data; review dependencies. |
| IMPL | `implementation-rules.md` | Required | New behavior and error paths | Complete real recovery, mutations and state branches; review and tests. |
| TEST | `testing-strategy.md` | Required | New feature | Unit, integration, runtime and coverage gates. |
| SUI | `compose-rules.md` / `swiftui-rules.md` | Required | Editor and sheet UI | Contract, identifiers, conformance and accessibility checks. |
| L10N | `localization-rules.md` | Required | New labels and errors | Platform string resources and localization checks. |
| NAV | `navigation-rules.md` | Required | Editor entry and return | Production navigation and recreation journey tests. |
| API | `api-contract-rules.md` | Required | New service contract and mutation responses | Approved OpenAPI and shared scenarios; integration tests. |
| OBS | `observability.md` | Required | Network, persistence and recovery | Safe diagnostics only if needed; error and redaction review. |
| ANL | `analytics-rules.md` | Not applicable — analytics: none | No product-approved event | No event added. |
| SEC | `android-security.md` / `ios-security.md` | Required | Account, storage and network trust boundaries | Encrypt drafts, isolate sessions, validate data and run security/source checks. |

## Phase 0 — Research

| Unknown | Decision | Rationale | Alternatives considered |
|---|---|---|---|
| Concurrent edits and partial writes | Use `PATCH /v1/notes/{itemID}` with `name`, `content`, `deviceId` and `expectedVersion` (the item `version`); `200` returns the committed item, `409` the current one. Serialize mobile writes. A favorite or move also bumps the version and can raise a conflict. | Existing separate mutations cannot establish atomic protection. | Client-side read before write is racy. |
| Unknown create/save outcome | Persist stable client note ID and request snapshot before dispatch. Replay the same create with the same `id`: `201` created, `200` already created, `409` the stored note differs (read it and reconcile); reconcile unknown saves by authorized read and exact fields/revision, retaining drafts on uncertainty. | Prevent duplicate creation and incorrect saved status. | Blind retry or content matching. |
| Content format | Classify the stored string (AC-040): empty, non-JSON text, or a `{"version":1,"blocks":[…]}` document whose blocks are all `paragraph`, unchecked, with unmarked text children and no unknown keys is editable; everything else is read-only. A string whose first non-space character is `{` or `[` but does not parse is read-only; a bare JSON scalar is text. | The backend adds no format field; unknown keys would be lost on save. | Backend format column and backfill, rejected by the user. |
| Paragraph identity | Save one paragraph block per line. Unchanged lines keep their block `id`, edited lines keep it by position, new lines get new ids, removed lines drop theirs. | Block comments are addressed by block `id`. | Regenerating ids would orphan comments. |
| Account draft retention | Encrypt separate account-bound local draft records with device-only protected keys; discard active memory and credentials on logout while preserving inaccessible records for the same reauthenticated account. | Reconciles restart recovery with session isolation; no account switch exposure. | Plain preferences or deleting unsaved drafts at logout. |

Backend decisions above are proposed acceptance boundaries, not claims of existing service behavior. The backend specification is approved (2026-12-16); its plan, implementation and PostgreSQL tests must precede enabling autosave. It needs no migration. Any incompatible API or changed behavior returns to the appropriate planning stage.

## Phase 1 — Design

### Project Structure

| Layer | Files affected | Change type |
|---|---|---|
| UI | `android/app/src/main/java/com/example/notesapp/ui/tabs/screen/HomeScreen.kt`, `android/app/src/main/java/com/example/notesapp/ui/tabs/screen/FoldersScreen.kt`, `android/app/src/main/java/com/example/notesapp/ui/folders/screen/CollectionListScreen.kt`, new editor screen; `ios/NotesTakingAppiOS/Views/Tabs/HomeScreen.swift`, `ios/NotesTakingAppiOS/Views/Tabs/FoldersScreen.swift`, `ios/NotesTakingAppiOS/Views/Tabs/CollectionListScreen.swift`, new editor view | modify / new |
| Presentation and navigation | Android `ui/navigation/AppScreen.kt`, `ui/tabs/screen/MainTabsScreen.kt`, Home/Folders view models, new editor state holder; iOS `Views/Tabs/MainTabsScreen.swift`, Home/Folders view models, new editor state holder | modify / new |
| Domain and data | Android `data/notes/remote/NotesService.kt`, collections/action repositories, new editor repository and draft storage; iOS `Data/Notes/NotesService.swift`, collections/action repositories, new editor repository and draft storage; both platform domain interfaces and dependency composition | modify / new |
| Resources | Android string resources; iOS String Catalog | modify |
| Contract | `sharedContracts/openapi.yaml`, `sharedContracts/test-scenarios/` | modify / new with backend contract |
| Backend | See `backend-plan-proposal.md` and separately approved backend specification and plan | separately planned |

Exact new source paths, schemas and migrations depend on the approved backend contract and platform persistence assessment; these are planned areas, not an exhaustive approved file inventory. No files are to be deleted without plan review.

### Data Model & Persistence

US-1 stores per account and stable note/draft ID: encrypted title/body, local generation and recovery metadata; it exposes a pending-sync state and makes no remote write. US-2 adds last known revision, create request snapshot, pending operation identity and conflict metadata after the backend contract is approved. Atomically persist each committed edit before any network dispatch; replace or delete only the exact acknowledged generation. When the latest version is saved after a conflict, the conflicting draft moves to local history with the same encryption and account isolation; it is retained, not shown, and does not count as unresolved (AC-042). Viewing and clearing history is a later change. A draft for a new note has a stable client-generated ID even before first nonblank edit; no remote create occurs while blank. Separate pending snapshots from newer edits. If a local draft cannot be persisted when the user attempts to leave, keep the editor open with unsaved text visible and offer Retry and Discard. Retry persists the current text and leaves only on success; failure keeps the same recovery choices. Discard permits leaving without those changes, preserves the saved note and does not present the failed draft as recoverable. Never claim an unpersisted draft was saved.

On Android use authenticated encryption with a non-exportable Android Keystore key and atomic app-private no-backup storage; on iOS use authenticated encryption with a device-only Keychain-protected key and atomic protected app-private storage excluded from backup. Bind account and record identity as authenticated data. Scope decryption and lookup to the verified active account; remove active in-memory state and credentials at sign-out, retain encrypted drafts and keys for the same account's return, never expose them to another account. Define file format version and migration before first release; no existing Room or SwiftData migration is assumed. Key invalidation, data corruption, storage failure and device loss must fail visibly without asserting recovery; no content in logs.

### API Contract Changes

- **Classification**: backward compatible — one new route, a new `200`/`409` result for a repeated create, and an atomic version check on the existing rename and content routes.
- **Force update required**: no; older clients see only `409` where a race previously overwrote data.
- **OpenAPI status**: requires approved update to `sharedContracts/openapi.yaml`; per the backend specification; made with T005.
- **Shared JSON scenarios**: add scenarios under `sharedContracts/test-scenarios/` for editable and read-only content (AC-040, AC-041), create replay/conflict, atomic update, stale revision, unauthorized access and unknown outcomes; reuse existing rich content fixtures where applicable.
- Existing item read and management endpoints and each new affected endpoint require shared-scenario integration evidence. Real PostgreSQL tests, not mock-only responses, prove server guarantees.

### UiState Design

Immutable platform state owns local persistence status and leave intent, load, editability and trusted format, title/body and local generation, pending-sync presentation, saving/error/conflict/retry, account epoch, More eligibility and serialized action progress. A response updates UI only for its account epoch and request generation; new edits are not replaced by older responses. On conflict stop autosave, retain draft and latest independently, and enable only specified manual copying. Management actions require a saved editable note with no pending, failed or conflicting save or unresolved draft; hold one mutation coordinator across actions and editor saves, refresh revision/state after success, return after archive. Read-only or unsupported data is never mutated.

### UI State Stages

Every state requires state-tagged maintained capture and layout verification on both platforms against the finally approved UI contract. Keyboard-open states are verified on-device. Reuse registered components as specified in the contract.

| Stage ID | Reused registered components | Implementation |
|---|---|---|
| UI-01 | None — no registered common component applies | editor-loading |
| UI-02 | None — no registered common component applies | editor-ready |
| UI-03 | None — no registered common component applies | editor-new |
| UI-04 | None — no registered common component applies | editor-load-error |
| UI-05 | None — no registered common component applies | editor-save-error |
| UI-06 | None — no registered common component applies | editor-readonly |
| UI-07 | None — no registered common component applies | editor-unsupported |
| UI-08 | None — no registered common component applies | editor-conflict |
| UI-09 | None — no registered common component applies | editor-conflict-draft |
| UI-10 | None — no registered common component applies | editor-conflict-latest |
| UI-11 | None — no registered common component applies | editor-conflict-error |
| UI-12 | None — no common cross-platform registry entry; Android sheet heading reused as detailed below | editor-more-sheet |
| UI-13 | None — no common cross-platform registry entry; Android sheet heading reused as detailed below | editor-more-favorite |
| UI-14 | None — no common cross-platform registry entry; Android sheet heading reused as detailed below | editor-more-guarded |
| UI-15 | None — no common cross-platform registry entry; Android sheet heading reused as detailed below | editor-more-favorite-pending |
| UI-16 | None — no common cross-platform registry entry; Android sheet heading reused as detailed below | editor-more-archive-pending |
| UI-17 | None — no registered common component applies | editor-more-favorite-error |
| UI-18 | None — no registered common component applies | editor-more-archive-error |
| UI-19 | Sheet cancel button | editor-rename |
| UI-20 | Sheet cancel button | editor-rename-changed |
| UI-21 | Sheet cancel button | editor-rename-pending |
| UI-22 | Sheet cancel button | editor-rename-error |
| UI-23 | None — no registered common component applies | editor-move-ready |
| UI-24 | None — no registered common component applies | editor-move-loading |
| UI-25 | None — no registered common component applies | editor-move-empty |
| UI-26 | None — no registered common component applies | editor-move-pending |
| UI-27 | None — no registered common component applies | editor-move-error |
| UI-28 | None — no registered common component applies | editor-draft-write-error |
| UI-29 | None — no registered common component applies | editor-pending-sync |
| UI-30 | None — no registered common component applies | editor-new-pending-sync |

## Slices

| Slice | Title | Priority | Depends on | Independent test | Affects UI | Visual verification | Journey required | Journey reason |
|---|---|---|---|---|---|---|---|---|
| US-1 | Open and locally draft supported notes | 1 | Approved UX design; no remote mutation contract | From Home and Folders open notes, edit supported text, persist/recover an account-isolated local draft, and exercise local-write failure on both platforms | Yes | No | Yes | Entry, back, app restart and same-account restoration cross production navigation, lifecycle and secure-storage boundaries. |
| US-2 | Synchronize and manage notes safely | 2 | US-1 passes; independently approved backend contract, compatibility audit and real PostgreSQL evidence | From production entry points create, save, retry, resolve conflicts and perform eligible More actions without duplicates, stale overwrites or draft loss on both platforms | Yes | Yes | Yes | Remote save/create, management return, back stack and post-return persistence cross production navigation and server boundaries. |

## Verification Strategy

### Rule Verification

| Required Rule ID | Planned verification |
|---|---|
| ARCH | Review state ownership, layering and dependency wiring. |
| IMPL | Review all recovery paths and production branches; behavioral tests. |
| TEST | Maintained unit, integration, UI and platform boundary tests plus coverage and quality gates. |
| SUI | State-tagged capture, structure, accessibility and conformance review against approved frames. |
| L10N | Resource checker and accessibility labels in both platforms. |
| NAV | Real production journey covers entry, back, recreation and return. |
| API | Shared JSON integration scenarios for each affected endpoint; separately verified backend PostgreSQL race, retry and compatibility tests. |
| OBS | Review failure diagnostics and redaction; verify no note data is logged. |
| SEC | Unit/integration security tests, real device secure storage/session boundary, source/security gates and independent security review. |

### Acceptance Coverage

All rows are maintained regression coverage. Each AC has one primary automated test on each affected platform at the named layer; shared JSON integration, backend PostgreSQL and exploratory tests are supplemental. FR and SC rows summarize covered outcomes.

| Source requirement | Capability file | Requirement summary | User story | Test layer | Handling |
|---|---|---|---|---|---|
| FR-012 | `note-editor.md` | Open notes in the editor | US-1 | Platform UI | In scope |
| AC-012 | `note-editor.md` | Open existing note | US-1 | Platform UI | In scope |
| AC-013 | `note-editor.md` | Cannot load note | US-1 | Platform UI | In scope |
| AC-014 | `note-editor.md` | Read-only access | US-1 | Platform UI | In scope |
| FR-013 | `note-editor.md` | Create notes | US-2 | Platform UI | In scope |
| AC-015 | `note-editor.md` | New note from Home | US-1 | Platform UI | In scope |
| AC-016 | `note-editor.md` | Abandon blank note | US-1 | Platform UI | In scope |
| AC-017 | `note-editor.md` | Create from Folders | US-2 | Platform UI | In scope |
| FR-014 | `note-editor.md` | Autosave supported text | US-2 | Platform UI | In scope |
| AC-018 | `note-editor.md` | Save and reopen | US-2 | Platform UI | In scope |
| AC-019 | `note-editor.md` | Edit during save | US-2 | Platform UI | In scope |
| AC-020 | `note-editor.md` | Save failure and retry | US-2 | Platform UI | In scope |
| AC-021 | `note-editor.md` | Account changes | US-2 | Platform UI | In scope |
| FR-015 | `note-editor.md` | Retain unsaved drafts | US-1 | Platform UI | In scope |
| AC-022 | `note-editor.md` | Leave with unsaved changes | US-1 | Platform UI | In scope |
| AC-023 | `note-editor.md` | Restart with unsaved changes | US-1 | Platform UI | In scope |
| AC-024 | `note-editor.md` | Draft cleanup | US-2 | Platform UI | In scope |
| AC-037 | `note-editor.md` | Local draft persistence fails before leaving | US-1 | Platform UI | In scope |
| AC-038 | `note-editor.md` | Retry local draft persistence | US-1 | Platform UI | In scope |
| AC-039 | `note-editor.md` | Discard after local draft persistence failure | US-1 | Platform UI | In scope |
| FR-016 | `note-editor.md` | Resolve save conflicts without overwriting | US-2 | Platform UI | In scope |
| AC-025 | `note-editor.md` | Conflict dialog | US-2 | Platform UI | In scope |
| AC-040 | `note-editor.md` | Edit plain content | US-2 | Platform UI | In scope |
| AC-041 | `note-editor.md` | Save plain content | US-2 | Platform UI | In scope |
| AC-042 | `note-editor.md` | Conflicting draft becomes history | US-2 | Platform UI | In scope |
| AC-026 | `note-editor.md` | Recover conflict manually | US-2 | Platform UI | In scope |
| AC-027 | `note-editor.md` | Latest version unavailable | US-2 | Platform UI | In scope |
| FR-017 | `note-editor.md` | Protect unsupported content and defer toolbar actions | US-1 | Platform UI | In scope |
| AC-028 | `note-editor.md` | Unsupported document | US-1 | Platform UI | In scope |
| AC-029 | `note-editor.md` | Toolbar actions deferred | US-1 | Platform UI | In scope |
| AC-030 | `note-editor.md` | Keyboard | US-1 | Platform UI | In scope |
| FR-018 | `note-editor.md` | Manage a note from More | US-2 | Platform UI | In scope |
| AC-031 | `note-editor.md` | Open More | US-1 | Platform UI | In scope |
| AC-032 | `note-editor.md` | Available actions | US-2 | Platform UI | In scope |
| AC-033 | `note-editor.md` | Guard actions | US-1 | Platform UI | In scope |
| AC-034 | `note-editor.md` | Prevent races and retain edits | US-2 | Platform UI | In scope |
| AC-035 | `note-editor.md` | Management action failure | US-2 | Platform UI | In scope |
| AC-036 | `note-editor.md` | Dismiss More | US-1 | Platform UI | In scope |
| FR-001 | `folders-tab.md` | Show collections and folder tree | US-1 | Platform UI | In scope |
| AC-001 | `folders-tab.md` | Open a collection | US-1 | Platform UI | In scope |
| AC-002 | `folders-tab.md` | Open a folder or note | US-1 | Platform UI | In scope |
| AC-003 | `folders-tab.md` | Show shared notes | US-1 | Platform UI | In scope |
| FR-007 | `folders-tab.md` | Open a collection list | US-1 | Platform UI | In scope |
| AC-018 | `folders-tab.md` | List contents | US-1 | Platform UI | In scope |
| AC-019 | `folders-tab.md` | Empty collection | US-1 | Platform UI | In scope |
| AC-020 | `folders-tab.md` | Return to Folders | US-1 | Platform UI | In scope |
| AC-021 | `folders-tab.md` | Open a collection note | US-1 | Platform UI | In scope |
| FR-009 | `folders-tab.md` | Add a folder or note from a sheet | US-2 | Platform UI | In scope |
| AC-026 | `folders-tab.md` | Open and dismiss the Add sheet | US-2 | Platform UI | In scope |
| AC-027 | `folders-tab.md` | Name and create | US-2 | Platform UI | In scope |
| AC-028 | `folders-tab.md` | Created item appears | US-2 | Platform UI | In scope |
| AC-029 | `folders-tab.md` | Create failure | US-2 | Platform UI | In scope |
| AC-030 | `folders-tab.md` | Session ends while creating | US-2 | Unit (ViewModel) — exception approved by user, 2026-12-16: no UI route while the Create sheet is open | In scope |
| FR-016 | `folders-tab.md` | Show search results on Folders | US-1 | Platform UI | In scope |
| AC-048 | `folders-tab.md` | Results are shown as a tree | US-1 | Platform UI | In scope |
| AC-049 | `folders-tab.md` | Result rows keep the tree actions | US-1 | Platform UI | In scope |
| AC-059 | `folders-tab.md` | Results after an action | US-2 | Platform UI | In scope |
| AC-060 | `folders-tab.md` | Add during search | US-2 | Platform UI | In scope |
| AC-050 | `folders-tab.md` | Result row contents | US-1 | Platform UI | In scope |
| AC-051 | `folders-tab.md` | Collapsed folders are searched | US-1 | Platform UI | In scope |
| AC-052 | `folders-tab.md` | Matching rules | US-1 | Platform UI | In scope |
| AC-056 | `folders-tab.md` | Several words | US-1 | Platform UI | In scope |
| AC-057 | `folders-tab.md` | Case and accents | US-1 | Platform UI | In scope |
| AC-058 | `folders-tab.md` | Result order | US-1 | Platform UI | In scope |
| AC-053 | `folders-tab.md` | Archived items are excluded | US-1 | Platform UI | In scope |
| AC-054 | `folders-tab.md` | Results while loading or failed | US-1 | Platform UI | In scope |
| AC-055 | `folders-tab.md` | Session change clears search | US-1 | Platform UI | In scope |
| SC-001 | `intent.md` | An editable text note can be opened, edited, saved and reopened with its changes on both platforms. | US-2 | Platform UI journey | In scope |
| SC-002 | `intent.md` | Save failures, conflicts, and leaving or restarting with unsaved edits preserve the user's recoverable draft; no conflicting saved version is silently overwritten. | US-2 | Platform UI journey | In scope |
| SC-003 | `intent.md` | Unsupported or ambiguous document content remains unchanged and read-only. | US-1 | Platform UI journey | In scope |
| SC-004 | `intent.md` | Home and Folders reach the editor through their existing note entry and creation controls; deferred toolbar actions cannot change data. | US-2 | Platform UI journey | In scope |
| SC-005 | `intent.md` | The editor More menu presents the approved eight rows; supported actions respect permissions and do not race with saves or discard drafts. | US-2 | Platform UI journey | In scope |
| SC-006 | `intent.md` | Supported edits are encrypted, account-isolated, recoverable local drafts clearly marked pending sync; local-write failure keeps text visible with Retry and Discard. | US-1 | Platform UI journey | In scope |
## Platform Capability & Environment Contract

- **Platform-bound**: Yes — OS lifecycle, keyboard, device-backed key storage and private files.
- **Real boundary tests**: TC-US-1-PLATFORM
- **Real boundary signal**: MainActivity|AndroidKeyStore|XCUIApplication|SecItem

### Platform Capability Matrix

- Platform: Android; boundary: Android Keystore, private file persistence, IME and activity lifecycle.
- Minimum API: 24; Target API: 34.
- Single resource owner: editor draft repository and editor activity lifecycle.

#### Runtime Matrix

| Runtime/API | Capability under test | Required behavior | Test ID | Status |
|---|---|---|---|---|
| API 24 | Secure storage, IME, recreation | Restore same-account draft and hide toolbar with keyboard | TC-US-1-PLATFORM | Exception — user approved 2026-12-14; runtime unavailable; not run |
| API 34 | Secure storage, IME, recreation | Restore same-account draft and hide toolbar with keyboard | TC-US-1-PLATFORM | Exception — user approved 2026-12-14; runtime unavailable; not run |

#### Unsupported Environment Policy

- Policy: `fail_loudly`, with a user-approved exception dated 2026-12-14 for the unavailable API 24 and API 34 rows above. Those rows remain not run and never count as PASS; other unavailable requirements still block the slice.
- Explicit fallback for an API that is genuinely unsupported: None.

### Approved Runtime Exception

- User approval: “Mark the test exceptional and continue” — 2026-12-14.
- Scope: `TC-US-1-PLATFORM` Android API 24 and API 34 runtime rows only, because those AVDs are unavailable. The existing API 33 execution is supplemental and does not claim either row passed.
- This exception does not waive other US-1 acceptance tests, iOS runtime rows, or coverage requirements.

- Platform: iOS; boundary: Keychain, protected files, software keyboard and application lifecycle.
- Minimum API: iOS 18; Target API: Xcode 16+ SDK.
- Single resource owner: editor draft repository and editor scene lifecycle.

#### Runtime Matrix

| Runtime/API | Capability under test | Required behavior | Test ID | Status |
|---|---|---|---|---|
| iOS 18 | Secure storage, keyboard, restart | Restore same-account draft and hide toolbar with keyboard | TC-US-1-PLATFORM | Exception — user approved 2026-12-15; runtime unavailable; not run |
| Current supported iOS SDK runtime | Secure storage, keyboard, restart | Restore same-account draft and hide toolbar with keyboard | TC-US-1-PLATFORM | Planned |

#### Unsupported Environment Policy

- Policy: `fail_loudly`, with a user-approved exception dated 2026-12-15 for the unavailable iOS 18 row above. That row remains not run and never counts as PASS; other unavailable requirements still block the slice.
- Explicit fallback for an API that is genuinely unsupported: None.

### Approved iOS Runtime Exception

- User approval: “Skip the ios 18 test also” — 2026-12-15.
- Scope: `TC-US-1-PLATFORM` iOS 18 runtime row only, because that simulator runtime is unavailable. The iOS 26.5 execution remains current-runtime evidence and does not claim iOS 18 coverage.
- This exception does not waive remaining US-1 acceptance tests or coverage requirements.

## Risks & Migration Notes

1. Backend compatibility, replay and atomicity remain unverified until approved, implemented and tested against PostgreSQL; no mobile rollout before evidence.
2. Non-JSON text is edited as plain text and saved as a document (accepted by the user 2026-12-16): a non-JSON markup format, if ever stored, would be treated as ordinary characters. Removing a line with block comments leaves those comments unattached. No bulk data conversion.
3. Draft encryption, key invalidation, backup exclusion, storage exhaustion and account switching need platform security and lifecycle evidence; verify storage-failure Retry and Discard on each platform against the completed design.
4. Separate atomic file format versioning requires explicit migration tests if an earlier version exists. No migration of existing saved notes is assumed.

## Explicit Assumptions

1. A verified account identity remains stable across a same-account sign-in; no draft is exposed before verification.
2. Backend guarantees require independent implementation and verification; they are not supplied by this plan.
3. Design is pending final conformance and user approval. A changed state inventory returns to UX or Specify as appropriate.
