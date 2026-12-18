# Implementation Plan — Home Preview Rendering Corrections

**Feature ID**: `fix-home-preview-rendering`
**Workspace**: `.scratch/2026-12-05-fix-home-preview-rendering/`
**Workflow**: bug-fixing
**Lane**: single
**Date**: 2026-12-05
**Status**: Approved — user, 2026-12-05

## Product Requirements

| Artifact | Capability file | Requirement IDs | Approved SHA-256 | Approved by / date |
|---|---|---|---|---|
| `none — restores existing behavior` | `docs/product/requirements/home-tab.md` | FR-001 / AC-001 | N/A | Existing Home capability and user-approved Home design, 2026-12-04; related approved delta: `.scratch/2026-12-04-home-recent-previews/specs/home-tab.md`, `UI_contract.md` |

## Summary

Correct the Home folder strip so folder cards retain the approved uniform size, and convert serialized editor-document bodies into readable text before they reach note-card previews. The same defects exist in the Android and iOS source paths, so the fix covers both apps while leaving the server API and stored note bodies unchanged.

## Technical Context

- **Platforms in scope**: Android and iOS
- **Language/Version**: Kotlin / Java 17; Swift / Xcode 16+
- **Primary dependencies**: Jetpack Compose and Android `org.json`; SwiftUI and Foundation `JSONSerialization`; no new dependency
- **Storage**: No persistence change
- **Network/API**: Existing `GET /v1/items`; no endpoint, DTO, or OpenAPI changes
- **Testing**: Shared-scenario repository integration tests and on-device folder-layout tests on both platforms; Home UI conformance captures and structural checks
- **Target platform**: Android min API 24 / target API 34, verified on API 33 emulator; iOS deployment target 18.0, verified on iPhone 16e / iOS 26.5; review viewport 390 × 844 dp/pt
- **Constraints**: Keep the approved 96 × 103 folder-card design, left label alignment and color/icon order; compact very large visible note counts without losing the exact accessible count; do not expose serialized document metadata or log note content
- **Approved visual amendment**: On 2026-12-05 the user chose “Align iOS colors and recapture,” authorizing iOS Home color conformance. Match the approved frame colors for Home primary/supporting text, the loading skeleton, per-folder icon accents, floating add button, and shared search/profile header. The shared header is also used on Folders; layout, data, and interactions stay unchanged.
- **Unknowns**: None; the screenshot and connected Android emulator and iOS simulator show the reported behavior, and the source mappings explain both defects

## Root Cause & Reproduction

- **Violated requirement**: `docs/product/requirements/home-tab.md#FR-001/AC-001`; approved Home delta `.scratch/2026-12-04-home-recent-previews/specs/home-tab.md#FR-007/AC-013` and `#FR-008/AC-017`; approved `UI_contract.md#UI-02` folder geometry.
- **Observed vs expected**: On both platforms, variable-length folder names wrap and produce cards with different heights; note cards show the serialized editor-document JSON instead of readable note text. Expected: folder cards keep a uniform design size and note previews show the actual body text.
- **Root cause**: `DefaultNoteTitleRepository.mapPreview` and `DefaultNoteTitleRepository.mapHome` pass the API `content` string directly into `NoteTitle.body`, so Compose and SwiftUI render the serialized document verbatim. Android's folder title has no line limit and iOS permits two lines; both cards use only a 103 dp/pt minimum height, so wrapped titles enlarge individual cards.
- **Existing journey-test drift**: the older authenticated Home journey and its shared scenario still assert `noteBodiesVisible: false`. The approved Home feature added `FR-008/AC-017`, which requires each Home card to show an actual title and body excerpt. Those existing assertions must follow the approved requirement; this does not change product scope or acceptance criteria.

### Screen States

| Screen | State ID | Requirement | Acceptance Criteria |
|---|---|---|---|
| Home | loading | FR-007, FR-008 | AC-012, AC-016 |
| Home | populated | FR-007, FR-008 | AC-013, AC-017 |
| Home | empty-folders | FR-008 | AC-017 |
| Home | empty-notes | FR-007 | AC-013 |
| Home | load-error | FR-007, FR-008 | AC-015, AC-019 |
| Home | note-with-empty-body | FR-007, FR-008 | AC-017, AC-021 |

## Rule Applicability

| Rule ID | Rule document | Decision | Feature-specific trigger or reason | Planned work and evidence |
|---|---|---|---|---|
| ARCH | `android-architecture.md` / `ios-architecture.md` | Required | Convert API-owned body data in the Data layer; keep layout rules in the UI layer. | Repository mapping tests; review confirms no parsing in Compose/SwiftUI and no DTO leaks. |
| IMPL | `implementation-rules.md` | Required | Both fixes add real behavior and must handle supported and legacy body values. | Versioned-document and plain-text regression cases; no placeholder branches. |
| TEST | `testing-strategy.md` | Required | Regression covers API mapping and rendered folder geometry on both platforms. | Shared-scenario integration tests and structural UI tests; exact commands in `test-plan.md`. |
| SUI | `compose-rules.md` / `swiftui-rules.md` | Required | Folder-title line layout changes in Compose and SwiftUI. | UI state structural checks, design-frame captures, and conformance review. |
| L10N | `localization-rules.md` | Required | Large folder counts need a localized compact visual value while screen readers retain the exact localized plural count. | Keep singular/plural strings in platform localization catalogs, use locale-aware compact number formatting, and verify visible plus accessible values on both platforms. |
| NAV | `navigation-rules.md` | Not applicable — no route, destination, tab, or back-stack behavior changes | Cards remain read-only and no navigation behavior changes. | No navigation changes. |
| API | `api-contract-rules.md` | Required | The existing `content` response value contains a serialized editor document that the repository must map into preview text. | Keep OpenAPI and DTO unchanged; shared JSON scenario exercises `GET /v1/items` through each production repository/client. |
| OBS | `observability.md` | Not applicable — no asynchronous, network, persistence, retry, or logging behavior changes | Transformation runs after the existing successful response; no new diagnostics are needed. | Review confirms no content logging or recovery-path changes. |
| ANL | `analytics-rules.md` | Not applicable — analytics: none | No event or interaction semantics change. | No analytics changes. |
| SEC | `android-security.md` / `ios-security.md` | Not applicable — no authentication, storage, transport, or trust-boundary changes | Existing authorization and network behavior are unchanged; note content is not logged. | Review confirms no new data exposure beyond the existing read-only preview. |

## Phase 0 — Research

| Unknown | Decision | Rationale | Alternatives considered |
|---|---|---|---|
| None | Existing API values use versioned editor-document JSON; plain-text bodies remain supported. | Confirmed by the attached screenshot, both connected runtimes, and both repository mappings. | No API schema change; do not render JSON verbatim or alter stored content. |

## Phase 1 — Design

### Project Structure

| Layer | Files affected | Change type |
|---|---|---|
| UI | `android/app/src/main/java/com/example/notesapp/ui/tabs/screen/HomeScreen.kt`; `android/app/src/main/res/values/strings.xml`; `ios/NotesTakingAppiOS/Views/Tabs/HomeScreen.swift`; `ios/NotesTakingAppiOS/Views/Tabs/AppComponents.swift`; `ios/NotesTakingAppiOS/DesignSystem/AppColors.swift`; `ios/NotesTakingAppiOS/Localizable.xcstrings` | Fix folder title/count overflow, compact counts of 1,000 or more using locale-aware notation while retaining the exact accessible count, enforce the approved card geometry, and expose a stable card semantics identifier for device assertions. On iOS, align Home text, loading skeleton, per-folder icon accents, floating add button, and shared search/profile header colors to the approved Home frames; the shared header also appears on Folders. |
| Data | `android/app/src/main/java/com/example/notesapp/data/notes/mapper/HomePreviewContentMapper.kt`; `android/app/src/main/java/com/example/notesapp/data/notes/repository/DefaultNoteTitleRepository.kt`; `ios/NotesTakingAppiOS/Data/Notes/HomePreviewContentMapper.swift`; `ios/NotesTakingAppiOS/Data/Notes/DefaultNoteTitleRepository.swift` | Add text extraction and map note bodies before constructing domain models |
| Project configuration | `ios/NotesTakingAppiOS.xcodeproj/project.pbxproj` | Register the planned `HomePreviewContentMapper.swift` source in the iOS app target |
| Platform capability | `platform-capability-matrix.md` | Declare required Android and iOS runtime checks |
| Test infrastructure | `sharedContracts/test-scenarios/home-preview-rich-content.json`; `sharedContracts/test-scenarios/notes-authenticated-titles.json` | Add a structured-document preview response and align the existing authenticated Home journey expectation with `FR-008/AC-017` (`noteBodiesVisible: true`) |
| Tests | `android/app/src/test/java/com/example/notesapp/NotesSessionIntegrationTest.kt`; `android/app/src/test/java/com/example/notesapp/AppTabsStructureTest.kt`; `android/app/src/androidTest/java/com/example/notesapp/HomePreviewBoundaryTest.kt`; `android/app/src/androidTest/java/com/example/notesapp/AuthenticatedHomeJourneyTest.kt`; `ios/NotesTakingAppiOSTests/NotesSessionIntegrationTests.swift`; `ios/NotesTakingAppiOSUITests/AppTabsStructureTests.swift`; `ios/NotesTakingAppiOSUITests/AuthenticatedHomeJourneyTests.swift` | Add API mapping and folder geometry regressions, including real Android and iOS runtime checks; update both existing authenticated Home journey assertions to require readable preview bodies while retaining title, sample-note, and single-request assertions |

### Data Model & Persistence

No stored model, database, or migration change. The Data layer converts a supported editor-document JSON `blocks` array into paragraph-separated plain text before populating `NoteTitle.body`. It preserves legacy plain-text content, preserves `null`/empty bodies as empty previews, ignores document metadata and formatting marks, and returns an empty preview for a recognized but unsupported/malformed editor-document envelope instead of exposing its JSON.

### API Contract Changes

- **Classification**: none
- **Force update required**: no
- **OpenAPI status**: Existing `Item.content` remains a string; no contract or DTO change
- **Shared JSON scenarios**: add `sharedContracts/test-scenarios/home-preview-rich-content.json`

### UiState Design *(UI scope)*

No UiState change. Existing `HomeUiState.Loaded` / `HomeNotesState.loaded` continue to carry note titles, plain-text bodies, and folders. Folder counts below 1,000 retain the current exact localized singular/plural label. Counts from 1,000 use locale-aware compact notation (for example, `1.2K notes` for 1,234); the full exact localized count remains available in the folder card's accessibility value. The visible count stays on one line, with tail ellipsis only as a fallback for unusually long localized output.

### UI State Stages *(UI scope)*

Reference snapshot: `UI_contract.md` and `design/fidelity_home_*.{png,layout.json}` are unchanged copies of the user-approved Home contract from `.scratch/2026-12-04-home-recent-previews/` (source UI contract SHA-256: `408278d787bd4d53ce06065196433d552ea9eebbd40f2c861b6acf0e3fc1d3bb`).

| Stage ID | Reused registered components | Implementation |
|---|---|---|
| UI-01 | None — no registered common components | Verify loading shell remains unchanged. |
| UI-02 | None — no registered common components | Verify equal-height folder cards and readable note previews. |
| UI-03 | None — no registered common components | Verify folder empty state with readable note previews. |
| UI-04 | None — no registered common components | Verify uniform folder cards and note empty state. |
| UI-05 | None — no registered common components | Verify shared load error remains unchanged. |
| UI-06 | None — no registered common components | Verify uniform folder cards and a title-only empty-body note. |

## Platform Capability & Environment Contract

- **Platform-bound**: Yes — see [`platform-capability-matrix.md`](platform-capability-matrix.md).
- **Boundary tests**: Android instrumented Compose layout test hosted by `ComponentActivity`; iOS XCUITest launches the production app on the selected simulator. Required runtimes must be present and the tests must execute; host-only structural checks are supplemental.

## Test Strategy

Test design and exact cases are in `test-plan.md`. Every Required rule above maps to test, static, or review evidence there.

## Delivery

Single-change bug fix: `implementation-plan.md`, `test-plan.md`, `UI_contract.md` reference snapshot, `platform-capability-matrix.md`, and `summary.md`.

## Risks & Migration Notes

1. Risk: editor-document metadata could leak into preview text — Mitigation: parse the supported versioned block envelope, include only text children, and preserve legacy plain text unchanged.
2. Compact notation could obscure the exact folder count visually — Mitigation: keep the full localized value exposed to accessibility services; retain exact visible values below 1,000.
3. Migration/compatibility: None; the server payload and stored notes are unchanged.

## Explicit Assumptions

1. Current note documents use a versioned JSON envelope with textual children under blocks; paragraph text is separated with newlines in the preview.
2. Long folder names are visually constrained to one line with tail ellipsis. Counts remain exact below 1,000 and use locale-aware compact notation at 1,000 or more (for example, 1,234 appears as `1.2K notes`); accessibility exposes the full folder name and exact count. These rules keep the approved 96 × 103 card dimensions uniform.
