# US-2 Test-fix verification round 1 — 2026-12-05

## Result

**Test is non-passing.** The six structural state checks pass on both platforms and the production Retry journeys pass, but fresh approved-size captures expose unresolved **Major** Home card-frame and folder-icon differences. No conformance review or user visual approval is recorded. The Test receipt remains pending; no Test stage transition is recorded.

## Commands and outcomes

| Check | Result |
|---|---|
| Android focused Home/notes acceptance, shared-service integration, structure, tab selection, and six-state Roborazzi captures: `./gradlew :app:testDebugUnitTest -Proborazzi.test.record=true --tests 'com.example.notesapp.HomeViewModelTest' --tests 'com.example.notesapp.NotesSessionIntegrationTest' --tests 'com.example.notesapp.AppTabsStructureTest' --tests 'com.example.notesapp.TabSelectionViewModelTest' --tests 'com.example.notesapp.roborazzi.AppTabsReviewCaptureTest'` | Exit 0; 37 tests pass, including all 6 capture methods. Captures: `evidence/ui/UI-01.png`…`UI-06.png`. |
| Android production Retry: `ANDROID_SERIAL=emulator-5554 bash harness/scripts/run-android-instrumented-tests.sh --class com.example.notesapp.AuthenticatedHomeJourneyTest#testNoteManagementRetryLoadingTitles` | Exit 0; 1/1 pass. JUnit/log: `android/.qa-artifacts/android-instrumented/20261204T183039Z-65691/`. |
| Android journey registry `--run-all` | Latest attempt exited 1 because no serial was supplied; previously after the round-2 build the serial-selected registry run passed 3/3. A fresh registry rerun is deferred to the next Tester after implementation. |
| iOS focused run on simulator `D3D6FFF4-004C-4541-BB09-1391776102CB` | `xcodebuild` ran 11 UI structure/journey tests: 10 passed, 1 failed because Retry expected title-only label `Groceries` but UI exposes the approved visible body as a second label. Home state/tab structure and tab-return passed. Result bundle: `ios/Build/Logs/Test/Test-NotesTakingAppiOS-2026.12.05_02-31-07-+0800.xcresult`. |
| iOS Retry after test-only assertion correction: `xcodebuild … -only-testing:NotesTakingAppiOSUITests/AuthenticatedHomeJourneyTests/testNoteManagementRetryLoadingTitles` | Exit 0; 1/1 pass. Result bundle: `ios/Build/Logs/Test/Test-NotesTakingAppiOS-2026.12.05_02-35-30-+0800.xcresult`. Prior tab-return wrapper run passed 1/1. |
| Assertion-quality checks | Android and iOS both exit 0. |
| UI structural/runtime contract without stale plan path | Android and iOS both pass all 6 UI states. Android with approved plan fails because it names missing `app/src/main/java/com/example/notesapp/ui/sample/screen/SampleHomeScreen.kt`; iOS plan-aware check passes. |
| Traceability `--test US-2` | Android passes 8 acceptance rows. iOS fails TC-US-2-08: approved test plan references `tabReturnPreservesContent`, which is not a discoverable XCTest; the test-only discoverable wrapper is `testTabReturnPreservesContent`. Plan was not edited. |
| Traceability `--evaluate US-2` | Both platforms fail: `TC-US-2-01 has no successful evidence in feature_list.json`. Acceptance evidence/tracker is not manually updated. |
| Visual-evidence contract `--evaluate` | Both platforms fail because `ui_verification.android.json` and `ui_verification.ios.json` are absent. Correctly pending until conformance review and user decision. |

## Captures and visual findings

Swiftshot was run exactly as approved for `iPhone 16e`; it succeeded with 6 shots. Fresh files are `ios/Build/ui-review/en-US/iPhone 16e-{loading,populated,empty-folders,empty-notes,load-error,note-with-empty-body}.png`, copied to `evidence/ui/ios/UI-01.png`…`UI-06.png`. Each is 1170×2532 pixels (390×844 points at 3×). Android Roborazzi captures are 390×844 pixels at mdpi. Both six-image comparison suites were regenerated and contain 6 comparisons each under `evidence/android/ui/compare/` and `evidence/ios/ui/compare/`.

Bounds were checked against `design/fidelity_home_populated.layout.json` and `design/fidelity_home_note_with_empty_body.layout.json`, not only title/body visibility. The approved UI-02 cards are: Project 187dp at `(16,329,174,187)`, Reading 129dp at `(200,329,174,129)`, Shopping 131dp at `(16,526,174,131)`, and Untitled 165dp at `(200,468,174,165)`. Pixel-color runs in fresh 390×844 captures measured Android at approximately 66/80/52/66dp and iOS at 81/82/67/67dp. In UI-06, the approved title-only card is 187dp; actual card height is approximately 63dp Android and 64dp iOS. These clearly undersized cards leave large unused gaps and are **Major** spacing/hierarchy differences in UI-02, UI-03, and UI-06. UI-03 contains the same undersized four-card grid.

Per-state visual findings:

| State | Android | iOS |
|---|---|---|
| UI-01 loading | Full shell and four skeletons; capture shows a partial progress arc rather than a stable full ring (Minor frame timing). | Full shell and skeletons; capture shows a partial progress arc (Minor frame timing). |
| UI-02 populated | Fixture values now match Ideas/Work/Travel/Personal and four notes. Note cards materially undersized (Major). Folder strip uses the same notebook icon for all folders instead of approved notebook/lightbulb/star/heart identities (Major). | Fixture values match; all four note cards materially undersized (Major). Folder icons all render as folders instead of the four approved distinct icons (Major). |
| UI-03 empty-folders | Empty message, four notes, and shell present; cards materially undersized and folder icons wrong (Major). | Empty message, four notes, and shell present; cards materially undersized and folder icons wrong (Major). |
| UI-04 empty-notes | Four zero-count folders and shell present. “No notes yet” lacks the contract’s final period (Minor); folder icons are wrong (Major). | Four zero-count folders and shell present. Empty copy lacks final period (Minor); folder icons are wrong (Major). |
| UI-05 load-error | Search/status/plus/tab shell present, error text dark, and one Retry visible; no Major difference found. | Full shell present, error text now dark, and one Retry visible; no Major difference found. |
| UI-06 note-with-empty-body | Folders, title-only note, and shell present; title-only card ~63dp vs approved 187dp, and folder icons wrong (Major). | Folders, title-only note, and shell present; title-only card ~64dp vs approved 187dp, and folder icons wrong (Major). |

The Android and iOS structural tests cover semantics/presence and tab frame geometry but do not check individual note-card frames; card-bound measurements above are visual-review measurements. Inspection confirms Home search, profile, plus, and cards are inert; the single Retry remains the only Home state action and passes production journey testing on both platforms.

## Point-in-time source hashes

These identify the implementation and test sources inspected before the next implementation round:

```text
4366acef7423664eb485f92a1ed40e78e2a104ed86324c4d7796ddfc07a1add8  android/app/src/main/java/com/example/notesapp/ui/tabs/screen/HomeScreen.kt
a922180cf2ef63d280817ca9eb3a33a8df125d0d5191cefbab904dc13d263762  ios/NotesTakingAppiOS/Views/Tabs/HomeScreen.swift
9f3632de22fd7cbd653cb136ce647175d9824bc48ae628cab136f6b665ab2fa7  android/app/src/test/java/com/example/notesapp/roborazzi/AppTabsReviewCaptureTest.kt
6a2a1fc3d37bd4c2762baa43c77dea374c78db710f7347d2ee62ac3ac822c021  android/app/src/test/java/com/example/notesapp/AppTabsStructureTest.kt
b86561eade8c9be3b23372fe769c5d5db6a65eaf655d8abee7a3026710f56f27  ios/NotesTakingAppiOSUITests/AppTabsStructureTests.swift
b71bee45060e20418dfd81e90e2eed5e95162709d303968d7a6b5c51a3788904  ios/NotesTakingAppiOSUITests/AuthenticatedHomeJourneyTests.swift
74675ed66fb3ee57e19e5179768c0c60e4eaed94d6e6a38d820969b760674863  sharedContracts/test-scenarios/home-preview-items.json
408278d787bd4d53ce06065196433d552ea9eebbd40f2c861b6acf0e3fc1d3bb  .scratch/2026-12-04-home-recent-previews/UI_contract.md
bb9707441ab00392f8c1055b2ab8740010ae9b848741e1b965e03ba35ed73ee6  design/fidelity_home_populated.layout.json
425a70da5602dbb6399911fd9247072976463cb8cc6ccf136c4dfa82f279efda  design/fidelity_home_note_with_empty_body.layout.json
```

Test-only modifications in this round: Android Home geometry uses approved full-frame bounds; Android capture fixture/timing matches the contract; iOS added the XCTest-discoverable tab-return wrapper and corrected Retry/retention expected labels to include visible note body text. No production source was edited. Do not mark T026 complete or approve visual conformance. A fresh Tester must rerun after the current Implementer completes the Major card/icon fixes.
