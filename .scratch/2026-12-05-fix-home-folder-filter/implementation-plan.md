# Implementation Plan — Home All Notes Card and Folder Note Filter

**Feature ID**: `fix-home-folder-filter`
**Workspace**: `.scratch/2026-12-05-fix-home-folder-filter/`
**Workflow**: bug-fixing
**Lane**: single
**Date**: 2026-12-05
**Status**: Approved — user, 2026-12-05 (design and Fix Plan decisions 1–6). Implementation starts after `fix-home-preview-rendering` completes.

## Product Requirements

| Artifact | Capability file | Requirement IDs | Approved SHA-256 | Approved by / date |
|---|---|---|---|---|
| `none — restores home-tab.md#FR-002` | `docs/product/requirements/home-tab.md` | FR-002 / AC-004; FR-001 / AC-001 | N/A | User, 2026-12-05 (chose “Restore FR-002”, include subfolder notes, All Notes first and selected by default) |

## Summary

Restore the Home folder filter that `home-tab.md` FR-002 requires. The first recent-folder card becomes a fixed **All Notes** card, selected when Home opens. Selecting a folder card shows the active notes assigned to that folder or any of its subfolders, so a filtered list matches its card count. The fix covers Android and iOS. The design is three new Home frames in `UX/NotesApp.candidate.fig`; the approved frames are unchanged until the design is approved.

## Root Cause & Reproduction

- **Violated requirement**: `docs/product/requirements/home-tab.md#FR-002` / `AC-004` (Home offers All Notes and folder filters, and selecting a folder displays its matching notes); `docs/product/requirements/note-management.md#FR-002` / `AC-002` (a folder shows active notes assigned to it).
- **Observed vs expected**: Observed — the first Home folder card is the most recently updated folder, not All Notes; folder cards do nothing when tapped; the Notes section always lists every available account note. Expected — All Notes is the first card and is selected on open; selecting a folder limits the Notes section to that folder's notes and its subfolders.
- **Root cause**: Home's data path discards the folder relationship it already reads. Android `DefaultNoteTitleRepository.mapPreview` (`android/app/src/main/java/com/example/notesapp/data/notes/repository/DefaultNoteTitleRepository.kt`, lines 77–103) reads each note's `parentId` to compute folder counts, then returns `NoteTitle(id, title, body)` (`android/app/src/main/java/com/example/notesapp/domain/notes/model/NoteTitle.kt:4`), which has no folder field. iOS `DefaultNoteTitleRepository` (`ios/NotesTakingAppiOS/Data/Notes/DefaultNoteTitleRepository.swift`, lines 86–90) walks `parentId` for counts and then drops it from `NoteTitle` (`ios/NotesTakingAppiOS/Domain/Notes/NoteTitle.swift:4–10`). The view models hold only `state` and `folders` with no selection (`android/app/src/main/java/com/example/notesapp/ui/notes/viewmodel/HomeViewModel.kt`; `ios/NotesTakingAppiOS/ViewModels/HomeViewModel.swift:25–26`), and the views render folder cards with no click handler and no All Notes entry (`android/app/src/main/java/com/example/notesapp/ui/tabs/screen/HomeScreen.kt:169–199`; `ios/NotesTakingAppiOS/Views/Tabs/HomeScreen.swift:109–151`). The approved Home design made folder cards non-interactive (`.scratch/2026-12-04-home-recent-previews/design.md` “folder selection is outside scope”; `UI_contract.md` “Folder and note cards do not navigate or filter”), so this behavior follows from that design, which the user's request now reverses.
- **Reproduction**: Runtime behavior on both platforms (tap, selection, and visible list). RED results are recorded in `test-plan.md` (Android: `evidence/red-android-folder-filter.log`; iOS: `evidence/red-ios-folder-filter.log`).

### Screen States

Design source: `UX/NotesApp.fig` (approved 2026-12-05 and promoted from the candidate). Design nodes, images, and runtime fixtures are in `UI_contract.md` → Screen States.

| Screen | State ID | Requirement | Acceptance Criteria |
|---|---|---|---|
| Home | folder-filter-populated | FR-002 | AC-004 |
| Home | folder-filter-plans-selected | FR-002 | AC-004 |
| Home | folder-filter-empty-selected | FR-002 | AC-004 |

## Rule Applicability

| Rule ID | Rule document | Decision | Feature-specific trigger or reason | Planned work and evidence |
|---|---|---|---|---|
| ARCH | `android-architecture.md` / `ios-architecture.md` | Required | Membership mapping belongs in the Data layer; selection state belongs in the ViewModel; views only render. | Repository mapping tests (TC-06); review confirms no DTO leaks and no membership logic in views. |
| IMPL | `implementation-rules.md` | Required | The fix adds real filtering and selection behavior on both platforms. | No placeholder branches; TC-01 to TC-05 drive each branch. |
| TEST | `testing-strategy.md` | Required | Runtime interaction needs on-device tests on both platforms. | On-device UI tests and the repository integration test; exact commands in `test-plan.md`. |
| SUI | `compose-rules.md` / `swiftui-rules.md` | Required | The All Notes card, selected styling, and filtered list change Compose and SwiftUI. | Structural checks (TC-01, TC-04) and conformance review against the three candidate frames after approval. |
| L10N | `localization-rules.md` | Required | The All Notes label and the empty message must come from resources. | Reuse existing `sample_all` / `folders_all_notes_label` (All Notes label) and the existing "No notes yet." string; add no hardcoded strings. |
| NAV | `navigation-rules.md` | Not applicable — no route, destination, tab, or back-stack change | Folder selection is local Home state; it does not navigate. | None. |
| API | `api-contract-rules.md` | Not applicable — no endpoint, DTO, or OpenAPI change | Uses existing `GET /v1/items` and the `parentId` field already in the DTO. | None. |
| OBS | `observability.md` | Not applicable — no new network, retry, persistence, or logging behavior | Filtering runs in memory after the existing load. | Review confirms no new logging of note content. |
| ANL | `analytics-rules.md` | Not applicable — no analytics events | Selection emits no event. | None. |
| SEC | `android-security.md` / `ios-security.md` | Not applicable — no auth, storage, transport, or trust-boundary change | In-memory filtering of already-loaded account data. | Review confirms no new data exposure. |

## Decisions for Fix Plan Approval

Each row is a decision the user approves with this plan. The proposed resolution is what the plan and the candidate design implement.

1. **All Notes card**: first card, labelled "All Notes" (existing string), with the notebook icon (the Folders tab All Notes icon) and the approved mint Selected style. Count = all active, available account notes (2 in the fixture). Selected by default.
2. **Approved-decision supersession**: this reverses `.scratch/2026-12-04-home-recent-previews/design.md` ("folder selection is outside scope") and `UI_contract.md` ("Folder and note cards do not navigate or filter") for **folder cards only**. Folder cards become selectable. Note cards stay read-only and do not navigate.
3. **Approved frames**: keep the approved Home frames (`0:5178`, `0:5273`, `0:5338`, …) unchanged. The three `folder-filter-*` frames become the current Home design for these states. The approved populated frame (illustrative folders, mint "Work" selected) is superseded.
4. **Lint findings**: `design_check.py` reports 157 lint findings in the three new frames. Every one matches a finding already present in the approved Home frames (same rule, node path, and message), so none is unique to this change. Proposed: accept them as source-matching, as `home-recent-previews` did for its retained lint failure. Fixing them is design-system work outside this bug fix.
5. **Interaction defaults**: tapping the selected folder keeps it selected. Selection persists across tab switches (the existing regression `tabReturnPreservesContent` still expects both notes under All Notes) and resets to All Notes when Home loads fresh. The Notes heading stays "Notes".
6. **Sequencing**: implementation starts only after `fix-home-preview-rendering` completes, because both change the same Home files.

## Phase 0 — Research

Decided during scope clarification with the user (2026-12-05): subfolder notes are included; All Notes is the first card and is selected on open; the change restores FR-002 rather than adding a new capability. Fixture order for folder cards follows the approved rule (own update time, newest first): Empty (2026-04-01), Projects (2026-03-01), Plans (2026-02-01).

## Phase 1 — Design

### Project Structure

| Layer | Files affected | Change type |
|---|---|---|
| Data (Android) | `android/app/src/main/java/com/example/notesapp/data/notes/repository/DefaultNoteTitleRepository.kt` (`mapPreview`, lines 77–103) | modify: keep each note's folder ancestor IDs |
| Domain (Android) | `android/app/src/main/java/com/example/notesapp/domain/notes/model/NoteTitle.kt` | modify: add `folderIds: Set<String>` |
| Presentation (Android) | `android/app/src/main/java/com/example/notesapp/ui/notes/viewmodel/HomeViewModel.kt` | modify: `selectedFolderId: String?` (null = All Notes), `selectFolder()`, visible notes |
| UI (Android) | `android/app/src/main/java/com/example/notesapp/ui/tabs/screen/HomeScreen.kt` | modify: All Notes card first; folder cards clickable; icons by slot; filtered list; empty message |
| Data (iOS) | `ios/NotesTakingAppiOS/Data/Notes/DefaultNoteTitleRepository.swift` (lines 86–90) | modify: keep each note's folder ancestor IDs |
| Domain (iOS) | `ios/NotesTakingAppiOS/Domain/Notes/NoteTitle.swift` (lines 4–10) | modify: add `folderIds: Set<String>` |
| Presentation (iOS) | `ios/NotesTakingAppiOS/ViewModels/HomeViewModel.swift` (lines 25–26) | modify: `selectedFolderId`, `selectFolder(_:)`, visible notes |
| UI (iOS) | `ios/NotesTakingAppiOS/Views/Tabs/HomeScreen.swift` (lines 109–151) | modify: All Notes card first; folder cards tappable; icons by slot; filtered list; empty message |
| Tests (Android) | `android/app/src/androidTest/java/com/example/notesapp/HomeFolderFilterJourneyTest.kt` (exists, RED); `android/app/src/test/java/com/example/notesapp/NotesSessionIntegrationTest.kt` (TC-06, new) | exists; add |
| Tests (iOS) | `ios/NotesTakingAppiOSUITests/AuthenticatedHomeJourneyTests.swift` (RED tests exist; TC-03 to TC-05 added); `ios/NotesTakingAppiOSTests/NotesSessionIntegrationTests.swift` (TC-06, new) | modify; add |

### Data Model & Persistence

No persistence change. Folder membership is computed in memory from the existing `parentId` of already-loaded items. No schema, migration, or stored state.

### API Contract Changes

- **Classification**: none
- **Force update required**: no
- **OpenAPI status**: already defined (`GET /v1/items`, `parentId` on the item DTO)
- **Shared JSON scenarios**: reuse `sharedContracts/test-scenarios/home-preview-items.json`

### UiState Design *(UI scope)*

```kotlin
// Android (iOS: an equivalent immutable struct with the same fields)
data class HomeUiState(
    val folders: List<FolderPreview> = emptyList(),
    val notes: List<NoteTitle> = emptyList(),   // all active account notes
    val selectedFolderId: String? = null,        // null = All Notes
)
// Visible notes: all notes when selectedFolderId is null; otherwise notes whose folderIds contain it.
```

States covered: Loading · Content (All Notes selected) · Content (folder selected) · Empty folder (folder selected, no notes) · Error (unchanged).

### UI State Stages *(UI scope)*

Stage IDs are copied from `UI_contract.md`. The Component Registries are empty, so no state reuses a registered component.

| Stage ID | Reused registered components | Implementation |
|---|---|---|
| UI-01 | None — no registered common components | All Notes card first and selected; folder cards selectable; all account notes listed; icons by slot (notebook, lightbulb, star, heart) |
| UI-02 | None — no registered common components | Selected folder card in the mint style; notes limited to the folder's notes and its subfolders' notes |
| UI-03 | None — no registered common components | Selected empty folder: "No notes yet." replaces the note list; FAB row at its approved position |

## Test Strategy

Test design lives in [`test-plan.md`](test-plan.md). Reproduction tests are RED on both platforms. TC-01 to TC-06 cover every branch on both platforms, and `## UI State Verification` covers the three states.

## Delivery

Single-change plan: this plan, [`test-plan.md`](test-plan.md), [`UI_contract.md`](UI_contract.md), and [`summary.md`](summary.md). After approval, the candidate design is promoted to `UX/NotesApp.fig`, the review PNGs and layout files are written under the workspace's `design/`, and the design references in `UI_contract.md` are filled.

## Risks & Migration Notes

1. Risk: Both this fix and `fix-home-preview-rendering` edit the same Home files — Mitigation: implement after that workspace completes (Decision 6).
2. Risk: Android and iOS assign folder icons by list index, so adding the All Notes card shifts every icon — Mitigation: assign icons by slot as the design specifies (notebook, lightbulb, star, heart), and assert the slot icons in the UI-01 structural check.
3. Migration/compatibility: None — no persistence or API change.

## Explicit Assumptions

- The folder card counts already count notes at any depth and each note once per folder (`home-tab.md` AC-024). The filter uses the same ancestor walk, so a filtered list matches its card count.
- Only active, available account notes appear in Home (`home-tab.md` FR-007/FR-008). Deleted and duplicate items remain excluded, as now.
- The All Notes count is the number of those active, available account notes.
- Folder order stays newest-updated first, as approved in `home-recent-previews`.
- Note cards keep their approved palette by position: left column lavender, right column white.
