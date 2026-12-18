# home-selected-folder-border-title — Selected folder border and folder name in the notes heading

**Mode**: standard
**Status**: Archived — 2026-12-06
**Platforms**: android, ios
**Input**: "when the folder is selected, it should show a border, and the Notes in ... title should show the folder name." (with a screenshot of the selected Ideas card and "Notes in Ideas")
**Design source**: `UI_contract.md` states UI-01 to UI-03 (frames `0:5561`, `0:5647`, `0:5608` in `UX/NotesApp.fig`, approved 2026-12-06)

## Intent

The Home folder filter marks the selected card only with a mint fill, and the heading below always reads
"Notes". Add a green border to the selected card and name the selected folder in the heading, so users
can see which folder the list shows. Affects signed-in users on both apps.

## Mode Reason

Fast `behavior` fails its entry check: the heading copy and card border change the folder-filter frames
approved on 2026-12-05 (Fix Plan decision 5 kept the heading "Notes"). No Rigorous trigger: no auth,
storage, network, navigation, or contract change.

## Scope

- In: border on the selected Home folder card (All Notes included); "Notes in <folder>" heading.
- Non-goals: card fills, card order and icons, note filtering, "See all" and other elements of the original
  Home mockup, the Folders tab.

## Acceptance Criteria

- `specs/home-tab.md` — MODIFIED FR-002 (AC-004, AC-026, AC-027, AC-028); MODIFIED FR-008 (AC-016 to AC-023; only AC-017 changes)

## Rule Applicability

Vocabulary and triggers: `harness/templates/rule-applicability-template.md`.

| Rule ID | Decision | Trigger / reason and planned evidence |
|---|---|---|
| ARCH | Required | The ViewModel exposes the selected folder name; views only render it. |
| IMPL | Required | Both heading branches and both card states are real. |
| TEST | Required | ViewModel unit tests and on-device UI tests below, RED first. |
| SUI | Required | Compose and SwiftUI card border and heading; ui-verification on three states. |
| L10N | Required | New format string "Notes in %s" in `strings.xml` and the String Catalog; localization checkers. |
| NAV | Not applicable — no route, destination, or back-stack change | |
| API | Not applicable — no endpoint, DTO, or OpenAPI change | |
| OBS | Not applicable — no new network, persistence, retry, or logging behavior | |
| ANL | Not applicable — no analytics event | |
| SEC | Not applicable — no auth, storage, transport, or trust-boundary change | |

## Decisions

- All Notes heading: "Notes" or "Notes in All Notes" → "Notes" (user, 2026-12-06).
- Border: every selected card or folders only → every selected card, All Notes included (user, 2026-12-06).
- Border style: from the original Home mockup's selected card in `UX/NotesApp.fig` (node `0:1198`): 2dp, inside, `#14906A`, the existing note-icon green; the mint selected fill stays.
- Long folder names: wrap or truncate → one line with an ellipsis, so the note grid does not move.
- This supersedes the "heading stays Notes" part of decision 5 in `.scratch/2026-12-05-fix-home-folder-filter/implementation-plan.md`.
- `fix-home-folder-filter` is still `In Progress` in the tracker on the same Home files; its code is already committed in both apps. This change builds on that code and leaves its record untouched.

## Verification

| AC / Rule | Android | iOS | Level |
|---|---|---|---|
| AC-004 | `HomeFolderFilterJourneyTest.selectingAFolderFiltersTheNotesBelow` | `AuthenticatedHomeJourneyTests.testHomeFolderFilterSelectingAFolderFiltersTheNotesBelow` | device |
| AC-026 | conformance review, three states; `HomeFolderFilterJourneyTest.reselectingAllNotesRestoresEveryNote` (selected state moves) | conformance review, three states; `AuthenticatedHomeJourneyTests.testHomeFolderFilterReselectingAllNotesRestoresEveryNote` | UI / device |
| AC-027 | `HomeViewModelTest.selectingAFolderExposesItsName`; `HomeFolderFilterJourneyTest.headingNamesTheSelectedFolder`; `HomeNotesHeadingStructureTest.longFolderNameIsCutToOneLine` | `HomeViewModelTests.testSelectingAFolderExposesItsName`; `AuthenticatedHomeJourneyTests.testHomeFolderFilterHeadingNamesTheSelectedFolder`; `.testHomeFolderFilterLongFolderNameKeepsTheHeadingOnOneLine` | unit / device |
| AC-028 | `HomeViewModelTest.allNotesExposesNoFolderName`; `HomeFolderFilterJourneyTest.headingNamesTheSelectedFolder` | `HomeViewModelTests.testAllNotesExposesNoFolderName`; `AuthenticatedHomeJourneyTests.testHomeFolderFilterHeadingNamesTheSelectedFolder` | unit / device |
| AC-016, AC-017, AC-018, AC-019, AC-020, AC-021, AC-022, AC-023 | existing `AuthenticatedHomeJourneyTest` suite | existing `AuthenticatedHomeJourneyTests` suite | device |
| Structure | `HomeNotesHeadingStructureTest` design-bounds tests; `HomeFolderFilterJourneyTest` | `AuthenticatedHomeJourneyTests.testHomeFolderFilterSelectedStatesMatchTheDesignBounds` | UI |

- Runtime evidence: ui-verification for UI-01 to UI-03 on both apps (the border is judged there; it is not exposed to UI tests).
- Triggered gates: localization checkers; coverage if a ViewModel or use case is added (none planned).
- Independent review: no — no trigger.

## Open Questions

None.

## Result

Pre-approval checks (2026-12-06): design_check.py PASS (5 reviewed hunks, no new lint findings; 157 pre-existing in these frames).

Implementation run (2026-12-06). Logs are in `evidence/`.

- RED: `red-android.log` (no `home_notes_heading`), `red-ios.log` (heading stayed "Notes"), `red-android-unit.log` and `red-ios-unit.log` (`selectedFolderName` unresolved).
- Android: full-source rules exit 0; L10N checker; `assembleDebug`, `lintDebug` pass; unit tests 152, 0 failed; coverage 83.72% PASS. `detekt` (28 weighted) and `ktlintCheck` (193 findings) fail identically on the unchanged code.
- Android device (`emulator-5554`): `HomeFolderFilterJourneyTest` 6/6 pass. `AuthenticatedHomeJourneyTest` 12 run, 3 fail, the same 3 on the unchanged code: `testNoteManagementDisplayAnEmptyList` (no `notes_empty_message` tag in the app), `testNoteManagementShowARecoverableLoadError` (stale expected copy), `tabReturnPreservesContent` ("2 notes" now matches two cards).
- iOS: full-source rules exit 0; L10N checker; SwiftLint 104 violations (1 serious), the same count as the unchanged code; full suite on the 390 pt simulator 135/135 pass (`ios-test-16e.log`); after two line wraps, `HomeViewModelTests` and `AuthenticatedHomeJourneyTests` 41/41 pass. On the 393 pt iPhone 16 the full suite had 25 UI failures (16 are the 390 pt viewport requirement).
- Install: Android `installDebug` on `emulator-5554`; iOS `simctl install` on iPhone 16 `A0CE9DA0-9E30-4299-8002-48390788FA06`.
- UI review: all three states approved on both apps (user, 2026-12-06); recorded in `ui_verification.json`.
- Review pass (2026-12-06, platform code and test review skills). Found and closed: no test for long-name truncation (AC-027) and no bounds check for the selected card and heading. Added tests; the truncation tests fail with the line limit removed (`android-truncation-mutation.log`, `ios-truncation-mutation.log`).
- After the added tests: Android unit 156/0 failed, coverage 83.72% PASS, `assembleDebug`, `lintDebug`, full-source rules pass, `detekt` 28 and `ktlintCheck` 193 as on unchanged code. iOS `AuthenticatedHomeJourneyTests` 21/21 and `HomeViewModelTests` 22/22 on the 390 pt simulator, full-source rules exit 0, SwiftLint 104 as on unchanged code (exit 2).
- Repair of the three failing Android tests (approved by user, 2026-12-06): added the `notes_empty_message` identifier to the Android empty message (iOS already has it); the load-error expectation now matches the approved copy "Couldn't load your previews."; the tab-return test checks "2 notes" on the All Notes and Projects cards separately. `AuthenticatedHomeJourneyTest` and `HomeFolderFilterJourneyTest` 18/18 pass on `emulator-5554` (`android-device-after-fix.log`). `assembleDebug`, `lintDebug`, unit tests 156/0, full-source rules pass; `detekt` 28 and `ktlintCheck` 193 unchanged; reinstalled with `installDebug`.
- Full Android device suite: in a clean copy without local configuration, 52/56 pass with this change and the 4 failures (`AccountJourneyTest.testAuthenticationRestoreASavedSession`, `.testAppTabsRemoveIllustrativeHomeNotes`, `AppTabsJourneyTest.secondaryContentIsNotInteractive`, `.sampleContentIsVisible`) also occur on unchanged code (`android-device-all-isolated-*.log`). In the working folder the suite aborts: the app process crashes in `AccountJourneyTest` with "Renewal requested without an active Notes fixture" (3 of 3 runs). The same changed code does not crash in the clean copy, so the cause is something only the working folder has, likely local configuration (not read).
- Review (first pass, superseded below): 1 blocking, the failing lint gates; 3 non-blocking: border colour and width judged visually only; the two previously unused outline color tokens were set to `#14906A`; the older full-device-suite failures and working-folder crash above.
- Not closed at that time: waiting on the lint gates.

- Committed (user, 2026-12-06), not pushed: android `b036a1d`, ios `1a12cd0` on `harness/adaptive-execution-modes`. The change is still not closed; root-repo edits (`UX/NotesApp.fig`, `docs/product/product.md`) are uncommitted.
- Closing run (2026-12-06), on the Home commits plus the lint fixes from `.scratch/2026-12-06-lint-gates-green/` (uncommitted): Android `detekt`, `ktlintCheck`, `assembleDebug`, `lintDebug`, full-source rules pass, unit tests 156/0; `AuthenticatedHomeJourneyTest`, `HomeFolderFilterJourneyTest`, `HomePreviewBoundaryTest` 19/19 on `emulator-5554`. iOS `swiftlint` 0 violations, full-source rules pass, full suite on the 390 pt simulator 53 Swift Testing and 84 UI tests, 0 failed. The folder-filter UI tests now live in `AuthenticatedHomeJourneyTests+FolderFilter.swift`.
- Appearance after the lint refactor: all three review captures on both apps are pixel-identical to the approved ones (`evidence/closing/`), so the approval stands.
- Reinstalled: Android `installDebug` on `emulator-5554`; iOS `simctl install` on iPhone 16 `A0CE9DA0-9E30-4299-8002-48390788FA06`.
- Side effect of the closing run: recording captures also rewrote older evidence images; the 7 that changed (3 `home-recent-previews`, 1 `onboarding-authentication`, 3 `fix-home-folder-filter`) were restored from renders of commit `c420cf3`, and the rewritten versions are kept in `evidence/closing/overwritten-by-rerun/`.
- Review: self-review — 0 blocking, 2 non-blocking: border colour and width are judged visually only; the full Android device suite has 4 older failures and a working-folder crash (separate task).
- Self-check: pass
