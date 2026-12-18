# Review — fix-home-folder-filter

## Review Summary

**Feature / Bug**: `fix-home-folder-filter` — Home All Notes first and selected card; folder filter that includes subfolder notes (restores home-tab FR-002 / AC-004). Android + iOS.  
**Reviewer**: Agent (independent evaluator, fresh context; did not implement or test)  
**Date**: 2026-12-06

---

## Review Scope and Evidence Provenance

| Item | Value |
|---|---|
| Current commit | common `98edb7c`; android `52f43c5`; ios `3ed54d5` (app sources = `ec060cf`) |
| Merge base / prior reviewed commit | android `40fb01c`, ios `2e4acb8` (Bug Context receipts). Fix commits: android `5c55272` (+ `52f43c5` quality), ios `4dffc4e` (+ `f345966`, `ec060cf`). The ranges also hold `b036a1d` / `1a12cd0` (approved `home-selected-folder-border-title`) and repairs owned by `android-device-tests` / `lint-gates-green`. |
| Baselines reviewed | `implementation-plan.md` (approved Fix Plan + Rule Applicability + Decisions 1–6), `test-plan.md`, `UI_contract.md`, `ui_verification.*.json`, `summary.md`, `test_review.md`, `home-tab.md` |
| Changed production files reviewed | android: `data/notes/repository/DefaultNoteTitleRepository.kt`, `domain/notes/model/NoteTitle.kt`, `ui/notes/viewmodel/HomeViewModel.kt`, `ui/tabs/screen/HomeScreen.kt`, `ui/tabs/screen/MainTabsScreen.kt`, `MainActivity.kt`, `ui/theme/AppColors.kt`, `res/values/strings.xml`, `data/notes/mapper/HomePreviewContentMapper.kt` (detekt refactor). ios: `Data/Notes/DefaultNoteTitleRepository.swift`, `Domain/Notes/NoteTitle.swift`, `ViewModels/HomeViewModel.swift`, `Views/Tabs/HomeScreen.swift`, `Views/Tabs/MainTabsScreen.swift`, `DesignSystem/AppColors.swift`, `Localizable.xcstrings`, `ReviewPreviews/HomeFolderFilterReviewPreviews.swift`, `Data/Notes/NotesService.swift` (lint). |
| Changed tests reviewed | See `test_review.md` |
| Independently executed checks | Android: `testDebugUnitTest ktlintCheck detekt lintDebug` (exit 0), `ktlintCheck detekt --rerun-tasks` (0), Kover + `check-coverage.sh` (0, 83.90%), `check-full-source-rules.sh` (0), `check-localization-rules.sh` (0), on-device `HomeFolderFilterJourneyTest` + `AuthenticatedHomeJourneyTest` on emulator-5554 (0, 18/18). iOS: `check-test-simulator.py` (0), `swiftlint lint --quiet` (0), `check-full-source-rules.sh` (0, run outside the sandbox because SwiftPM's nested `sandbox-exec` is refused inside it), `check-localization-rules.sh` (0), full `xcodebuild test` on iPhone 16e with coverage (0). Logs: `evidence/review/`. |
| Recorded / up-to-date / skipped checks | Recorded: RED logs, Code Quality Fix receipts (android 52f43c5, ios ec060cf). Not run: the full Android instrumented suite (`--all`); only the two Home suites ran. `assembleDebug` not run on its own; the debug APK and test APK were built by the instrumented run and `lintDebug`. |

## Rule Applicability Reconciliation

| Rule ID | Approved decision / rationale | Trigger observed | Evidence checked | Result |
|---|---|---|---|---|
| ARCH | Required — membership mapping in Data, selection in ViewModel, views only render | Ancestor walk in `DefaultNoteTitleRepository` (both); `NoteTitle.folderIds` domain field; `selectFolder` + filtering in `HomeViewModel` (both); views forward `onSelectFolder` only | Diff read; no DTO outside Data (`NoteItemDto`/`NoteItemDTO` stay in Data); full-source bundles (architecture checkers) exit 0 | PASS |
| IMPL | Required — real filtering/selection, no placeholders | Every new branch implements a requirement; guards for unknown id / pre-load selection are defensive and reachable only from the view's own folder list | Diff read; no TODO/no-op; no suppressions added | PASS (test gaps are in `test_review.md`) |
| TEST | Required — on-device + repository integration | Tests exist and pass fresh | See `test_review.md` (REVISION REQUIRED for missing assertions) | REVISION REQUIRED (via test review) |
| SUI | Required — All Notes card, selected style, filtered list | Compose `selectable(selected, Role.Button)`; SwiftUI `HomeFolderCard` with `onTapGesture` + traits; selected fill mint / unselected gray per `UI_contract.md`; slot-based icons | Structural checks pass fresh; design bounds tests pass; ui_verification approvals present | PASS (non-blocking N-C1, N-C3) |
| L10N | Required — reuse existing All Notes labels, no hardcoded strings | Android `R.string.sample_all`, `home_empty_notes`; iOS `folders_all_notes_label`, `home_empty_message_label`; heading strings from the later change are resources too | `check-localization-rules.sh` 0 violations (both) | PASS |
| NAV | Not applicable — local Home state | No route/destination/back-stack change in the diff | `MainTabsScreen` only passes a callback / reformats | N/A (valid) |
| API | Not applicable — existing `parentId` | No DTO field or endpoint change; iOS `var content: String?` drops a redundant `= nil` (decoding unchanged) | Diff read | N/A (valid) |
| OBS | Not applicable — in-memory | No logging, retry, or persistence added | Diff read | N/A (valid) |
| ANL | Not applicable — no events | No analytics call | Diff read | N/A (valid) |
| SEC | Not applicable — no trust-boundary change | No storage, transport, auth, WebView, or logging change | Full-source bundles incl. AI/WebView evaluators exit 0 | N/A (valid) |

## Requirement-to-Production Traceability

| Source ID | Required behavior | Production entry point | Completion / cleanup path | Test evidence | Result |
|---|---|---|---|---|---|
| FR-001 / AC-001, Decision 1 | All Notes first, selected on open, count = all active notes | A: `HomeScreen.kt` `HomeLoaded` renders `home_all_notes_card` slot 0, `selected = selectedFolderId == null`, `allNotesCount = current.notes.size` (`HomeViewModel.kt:120`). I: `HomeScreen.swift` `HomeFolderCard(slot: 0, selected: selectedFolderID == nil)`, `allNotesCount = preview.titles.count` | `load()`/`startLoad()` reset `selectedFolderId` to null | TC-01 both; selected asserted on iOS only (test_review F-T2) | PASS (code) |
| FR-002 / AC-004 | Selecting a folder shows its notes | A: card `onClick → onSelectFolder(folder.id)` → `MainActivity` `home::selectFolder` → `HomeViewModel.selectFolder` → `loaded()` filter by `folderIds`. I: `onTapGesture → onSelectFolder` → `model.selectFolder` → `visibleItems()` | State re-emitted synchronously | TC-02 both (RED→GREEN) | PASS |
| AC-024 / Decision (subfolders) | Parent includes subfolder notes; filter agrees with counts | A: `folderAncestors()` shared by counts and `folderIds`. I: one `ancestors` walk feeds `folderIds` and `counts` | Cycle-safe (`visited`) on both | TC-03, TC-06 both | PASS (parity note N-C2) |
| note-management FR-002 | All Notes restores every note | `selectFolder(null)` | — | TC-04 both | PASS |
| AC-018 copy / UI-03 | Empty folder shows the empty message | A: `notes.isEmpty()` → `home_empty_notes` with `notes_empty_message` tag; I: existing `notes_empty_message` view | — | TC-05 both | PASS |
| Decision 5 | Re-tap keeps selection; persists across tab switch; resets on fresh load | A: VM survives tab switch (session-scoped `viewModel` in `MainActivity`), `load()` resets; I: model per session, `startLoad()` resets | `onSessionChanged` / `startLoad` clear selection | None (test_review F-T1) | PASS (code); tests missing |
| Decision 3 / UI_contract | Slot icons notebook, lightbulb, star, heart; mint selected, gray unselected | Both `slot % icons.size` with All Notes slot 0 | — | Design-bounds + review captures | PASS |

## State Completion and Reachability Audit

| Changed state, callback, job, or listener | Set / entry point | Production completion or cleanup call site | Test-only substitute found? | Result |
|---|---|---|---|---|
| A `HomeViewModel.selectedFolderId` / `preview` | `selectFolder()`, `load()` | Cleared in `onSessionChanged()` and `load()`; emitted via `loaded()` | No (`selectFolder` wired in `MainActivity.kt` `onSelectHomeFolder = home::selectFolder`) | PASS |
| A `onSelectFolder` / `onSelectHomeFolder` callbacks | `HomeScreen` / `MainTabsScreen` params (default `{}`) | `MainActivity.SignedInHome` passes `home::selectFolder` | No — the `{}` defaults are only used by previews/structure tests | PASS |
| I `HomeViewModel.selectedFolderID` / `titles` / `allNotesCount` | `selectFolder(_:)`, `apply(outcome)` | Reset in `startLoad()` | No (`HomeScreen` passes `model.selectFolder`) | PASS |
| I `HomeContent.onSelectFolder` default `{ _ in }` | Review previews | Production `HomeScreen` passes the model method | No | PASS |

---

## Build & Test Results

| Check | Exit code | Timestamp / commit | Provenance | Result | Failure detail / scope |
|-------|---:|---|---|---|---|
| Build (`assembleDebug` / `xcodebuild build`) | 0 / 0 | 12:43 android 52f43c5 / 2026-12-06 12:44–12:54 ios 3ed54d5 | Independently executed (as part of the instrumented run and `xcodebuild test`) | ✅ PASS | |
| Unit + integration tests | 0 / 0 | 12:41 android 52f43c5 / ios 3ed54d5 | Independently executed | Android ✅ 156/156; iOS 137/137 on iPhone 16e (390×844), fresh | |
| Coverage overall | 0 / 0 | 12:43 / 2026-12-06 12:44–12:54 | Independently executed | Android ✅ 83.90%; iOS 88.21% non-UI line (fresh) | |
| Coverage new classes | — | — | Independently executed (Kover XML / xcresult) | Android `HomeViewModel` 100% line, 78% branch; iOS 98.99% line (98/99, incl. UI-test execution) | No new classes; changed ViewModels listed |
| On-device UI tests | 0 / 0 | 12:43 emulator-5554 / 2026-12-06 12:44–12:54 iPhone 16e (390×844) | Independently executed | Android ✅ 18/18 (Home suites only); iOS ✅ 84/84 XCTest incl. 8 folder-filter UI tests | Full Android `--all` not run in this review |
| Formatting (`ktlintCheck` / `swiftlint`) | 0 / 0 | 12:43 / 12:47 | Independently executed (ktlint forced rerun) | ✅ PASS | |
| Static analysis (`detekt` / `swiftlint`) | 0 / 0 | 12:43 / 12:47 | Independently executed (forced rerun) | ✅ PASS | |
| Platform lint (`lintDebug` / Xcode warnings) | 0 / — | 12:41 | Independently executed / iOS not separately checked | ✅ PASS (Android) | |
| `check-full-source-rules.sh` | 0 / 0 | android 52f43c5 / ios 3ed54d5 | Independently executed | ✅ PASS | The `FAIL AISEC-*` lines in the logs are the bundle's own contract-test fixtures in temp dirs; the bundle ends `PASS: full-source rules bundle` |
| Suppression audit | — | android 40fb01c..52f43c5, ios 2e4acb8..ec060cf | Independently executed (`git diff` grep for `@Suppress`, `swiftlint:disable`, baselines) | ✅ PASS | No new `@Suppress`, `tools:ignore`, ktlint/detekt disables, baselines, or `swiftlint:disable`. The only new `#if DEBUG` wraps the review-preview file `HomeFolderFilterReviewPreviews.swift`, the established pattern for `ReviewPreviews/`, not a workaround |

---

## Rule Detail Findings

### Architecture

- [x] Business-logic ownership is correct — filtering lives in the ViewModels, membership in the repositories.
- [x] Layer boundaries and DTO containment hold.
- [x] State has a clear owner with complete transitions (load, select, reset on load/session change).
- [x] DTO → Domain mapping in Data (`toNoteTitle(item, folderIds)` / `NoteTitle(..., folderIds:)`); Domain → UI mapping in the ViewModels.
- [x] DI scope unchanged; Android ViewModel keyed per session, iOS model per session.

### Implementation and Testing

- [x] Every changed function, branch, and callback performs the required behavior; no placeholder, `TODO()`, no-op handler, or dummy comment.
- [ ] Every declared acceptance row has passing evidence — rows pass, but required assertions are missing (`test_review.md` F-T1–F-T4).

---

## Layer Violations

- [x] None found

---

## Unrelated Changes

- [ ] None found
- Found (owned by other approved workspaces, not this fix):
  - android `52f43c5`: detekt refactors (`HomePreviewContentMapper.kt`, `MainTabsScreen.kt` color `when`), test reformatting, device-test repairs (`AccountJourneyTest`, `AppTabsJourneyTest`, `NotesFixtureSupport`, `HomePreviewBoundaryTest`) — `lint-gates-green`, `android-device-tests`.
  - android `b036a1d` / ios `1a12cd0`: selected-card border and "Notes in <folder>" heading — `home-selected-folder-border-title`.
  - ios `f345966`: SwiftLint splits of `FoldersScreen.swift`, `SettingsScreen.swift`, `AppTabsReviewPreviews.swift`, test files (`NotesSessionTestSupport.swift`, `AccountJourneyTests+TabsAndSettings.swift`, …) — `lint-gates-green`.

---

## UI Verification

- [ ] Skipped (no UI changes)
- [x] Texts verified against design via the runtime UI tree (Compose semantics / XCUITest hierarchy in the structural tests)
- [x] Screenshot captured and compared — review captures approved by the user 2026-12-05 (`ui_verification.android.json`, `ui_verification.ios.json`); no golden
- [x] Design-critical anchors have bounds-based runtime proof (`HomeNotesHeadingStructureTest`, `testHomeFolderFilterSelectedStatesMatchTheDesignBounds`, first-card position tests)
- [ ] Differences remaining: the approved captures predate the border/heading change; Android capture files were overwritten 2026-12-06 (test_review N-T4). Accessibility claim "the selected card is announced as selected" has no runtime screen-reader evidence on iOS (N-C1).

---

## Security

- [x] No security boundary changed; full-source bundle AI/WebView evaluator and contract passed (both apps)
- [x] No secrets or tokens hardcoded
- [x] No user-generated text or identifiers logged
- [x] No new storage
- Concerns: none

---

## Release Risk

**Level**: low  
**Reason**: Client-only, in-memory filtering over data already loaded; no API, persistence, or navigation change. Behavior verified on device on both platforms.

- Backward compatible: yes
- Feature flag required: no
- Force update required: no
- Backend deployment dependency: no

---

## Findings

### Blocking

- None in production code. The verdict is held by the open test-review findings (`test_review.md` F-T1–F-T4): the review gate needs both reports clear.

### Non-blocking

- **N-C1 (iOS, accessibility)** — `HomeFolderCard` uses `.onTapGesture(perform:)` with `.accessibilityElement(children: .contain)` and `.accessibilityAddTraits([.isButton, .isSelected])` (`ios/NotesTakingAppiOS/Views/Tabs/HomeScreen.swift:296–298`). A `.contain` container is not itself a VoiceOver focus target, so the button/selected traits are unlikely to be announced, and the tap is not an accessibility action; `UI_contract.md` UI-01 says "the selected card is announced as selected". XCUITest reads `isSelected` from the container, so tests pass. Suggest a `Button` with `.accessibilityElement(children: .combine)` (keep the identifier) and a VoiceOver or `performAccessibilityAudit()` check. Android's `selectable(selected, Role.Button)` merges descendants and announces the state.
- **N-C2 (cross-platform parity, pre-existing)** — Android's `folderAncestors` walks through any folder item (`DefaultNoteTitleRepository.kt` `folders[parent]?.takeIf { it.type == "folder" }`), so a note inside a hidden (unnamed or undated) subfolder still counts toward, and filters into, its displayed ancestor. iOS stops at the first folder that is not displayed (`ios/NotesTakingAppiOS/Data/Notes/DefaultNoteTitleRepository.swift:84`, `folders[folderID] != nil`), so it undercounts and omits that note. The difference predates this fix (same in the old count loop) but now also affects the filter. AC-024 ("subfolders at any depth") favors Android. Follow-up bug.
- **N-C3 (Android, visual polish)** — `FolderPreviewCard` applies `selectable` without a `clip(RoundedCornerShape(18.dp))`, so the press ripple draws to the rectangular bounds past the rounded corners (`android/app/src/main/java/com/example/notesapp/ui/tabs/screen/HomeScreen.kt:288–298`).
- **N-C4 (process)** — `summary.md` still says "Independent review: not started; waiting for the user's decision" (line 53). bug-fixing Stage 7 requires the user's decision to start review to be recorded there.
- **N-C5 (docs)** — Decision 5 ("The Notes heading stays 'Notes'") and the `UI_contract.md` copy are superseded by the approved `home-selected-folder-border-title` change; note the supersession in this workspace before archiving.
- **N-C6 (iOS)** — The ancestor walk runs before the duplicate/invalid-id guard in `DefaultNoteTitleRepository.swift`, so skipped items still pay for it. Harmless; reorder if touched again.

## Remaining Risks

1. iOS screen-reader users may not hear which folder is selected (N-C1), unverified.
2. Accounts with unnamed or undated subfolders show different counts and filter results on Android and iOS (N-C2).

---

## Recommendation

- ❌ Do not merge yet — production code is sound and every gate run in this review exits 0, but the test review is **REVISION REQUIRED** (F-T1–F-T4: missing assertions for approved behaviors). After the tests are added and pass, this code review has no blocking finding.

**Verdict: REVISION REQUIRED** (held by the test review; no blocking code finding). Superseded by the re-review below.

---

## Re-review — 2026-12-06 (test fixes android `afaf888`, ios `6b9e158`)

Fresh evaluator context; did not implement or test the change.

| Item | Value |
|---|---|
| Current commit | common `ede64fd`; android `afaf888`; ios `6b9e158` (both clean) |
| Reviewed range | android `52f43c5..afaf888`: `HomeViewModelTest.kt`, `HomeFolderFilterJourneyTest.kt`, `NotesSessionIntegrationTest.kt` (rename). ios `ec060cf..6b9e158`: `HomeViewModelTests+HomeState.swift`, `AuthenticatedHomeJourneyTests+FolderFilter.swift`; the rest of the range (`3ed54d5`) is `.agents/` and `harness/` only |
| Production source | Unchanged since android `52f43c5` / ios `ec060cf` (empty `git diff` over `app/src/main` and `NotesTakingAppiOS`); the first-pass production review stands |
| Suppression audit | No `@Suppress`, ktlint/detekt disable, baseline or `swiftlint:disable` added in either range |

| Check | Exit | Timestamp / commit | Provenance | Result |
|---|---:|---|---|---|
| Android `testDebugUnitTest ktlintCheck detekt --rerun-tasks` (JBR) | 0 | 13:49–13:50, android afaf888 | Independently executed | 161/161; ktlint and detekt PASS. `evidence/review/rereview-android-unit-ktlint-detekt.log` |
| Android TC-06 plan command | 0 | 13:53, android afaf888 | Independently executed | 1/1. `evidence/review/rereview-android-tc06-plan-command.log` |
| Android Home journeys on emulator-5554 | 0 | 13:50–13:51, android afaf888 | Independently executed | `OK (20 tests)`. `evidence/review/rereview-android-device-folder-filter.log` |
| iOS `check-test-simulator.py` iPhone 16e | 0 | 13:49, ios 6b9e158 | Independently executed | 390 x 844 pt |
| iOS `xcodebuild test` (`HomeViewModelTests`, `AuthenticatedHomeJourneyTests`) on iPhone 16e | 0 | 13:50–13:52, ios 6b9e158 | Independently executed | 26/26 + 23/23. `evidence/review/rereview-ios-test.log` |
| iOS SwiftLint (changed test files) | 0 | 13:53, ios 6b9e158 | Independently executed | 0 violations. `evidence/review/rereview-ios-swiftlint.log` |
| Full-source rules, Android Lint, full iOS suite, coverage | — | — | Recorded (author retest, `evidence/retest/`) and first-pass review; not re-run | Production unchanged; test-only diff |

### Findings

- Blocking: none. The test review re-review is PASS (F-T1–F-T4 closed).
- Non-blocking: first-pass N-C1 (iOS card accessibility), N-C2 (hidden-subfolder parity), N-C3 (ripple clip), N-C5 (stale Decision 5 heading text), N-C6 remain open; N-C4 is resolved (`summary.md` now records the review). New test-only notes N-T7/N-T8 are in `test_review.md`.

**Re-review Verdict: PASS** — no blocking finding in code or tests. Remaining non-blocking items are for the user to decide.
