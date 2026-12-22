# Current workflow verification

Updated: 2026-12-22

## Passing checks

| Platform | Check | Result |
|---|---|---|
| Android | `./gradlew assembleDebug testDebugUnitTest ktlintCheck detekt --rerun-tasks` | PASS; 581 unit tests, 0 failures |
| Android | `bash harness/scripts/check-full-source-rules.sh` | PASS |
| Android | `bash harness/scripts/check-localization-rules.sh` | PASS; no hardcoded UI strings or missing interactive descriptions |
| Android | `bash harness/scripts/check-test-assertions-quality.sh` | PASS; 79 files scanned |
| Android | `bash harness/scripts/check-coverage.sh app/build/reports/kover/reportDebug.xml` | PASS; 85.83% (2660/3099) |
| Android | API 34 formula boundary tests: `NoteEditorFormatRowTest` + `NoteEditorFormattingPlatformTest` | PASS; 23/23 on `Harness_API_34` / emulator-5556 |
| Android | Formula draft recovery through the production editor and real Keystore | PASS; 1/1, original `x^2` source restored |
| Android | Formula save/reopen through production Notes transport and Keystore-backed app | PASS; PATCH payload retained formula and marks, refetched note rendered and reopened for editing |
| Android | Affected journey registry | PASS; all 14 selected journeys on API 34. JUnit XML/log: `test-results/android/affected-registry-20261222/` |
| Android | Formula capture and structure refresh | PASS; 41 review captures and 39 structure checks, 0 failures. UI-02–UI-05 refreshed after registered heading reuse |
| iOS | Full unit target `Formula-Unit-Final-20261222.xcresult` | PASS; 281 tests, 0 failures |
| iOS | Project-owned non-UI coverage gate | PASS; 94.51% (4422/4679) |
| iOS | Formula UI run `Formula-UI-PostFallbackFix-20261221.xcresult` | PASS; 19 selected tests, 0 failures on iPhone 16e / iOS 26.5 |
| iOS | Formula draft recovery and production save/reopen | PASS; each 1/1 on iPhone 16e / iOS 26.5; source and marks survived restart/save/refetch and remain editable |
| iOS | Reduced-motion boundary | PASS; 3 static Reduce Motion tests and 2 animation-allowed tests on iPhone 16e. Summaries are in `test-results/ios/Formula-Motion-*-20261222-summary.json` |
| iOS | `bash harness/scripts/check-full-source-rules.sh` | PASS; SwiftPM AST-checker access was required |
| iOS | `bash harness/scripts/check-localization-rules.sh` | PASS; SwiftPM AST rule checker |
| iOS | `swiftlint lint --no-cache` | PASS; 0 serious violations, 25 non-serious warnings |
| iOS | `bash harness/scripts/check-test-assertions-quality.sh` | PASS |
| iOS | Formula state captures and structure checks | PASS; 11 states; comparisons are in `ui/ios/compare/` |
| Both | UI contract checks | PASS; all 11 state mappings on Android and iOS |

The production formula tests cover bounded native rendering, invalid input, excluded `\\ll` / `\\gg`, editable unavailable-source fallback, selection, undo, persistence and horizontal scrolling. No formula API change was introduced.

## Checks that still block completion

- iOS affected journey registry selected 14 methods and passed 13. The failing method is `EditorFormatJourneyTests.testHistoryToolsAndHardwareShortcutsAndReopen`; the failure is at the immediate undo-enabled/history assertion. The pre-formula baseline commit `57ce448c7bb411c05399a5cad20a50a6720bdc09` reproduced it. Current summary: `test-results/ios/Formula-Affected-Journey-20261222-summary.json`. Two focused diagnostic runs did not establish a safe fix; their temporary test and production edits were reverted. The existing registry test failure remains open and is not marked PASS.
- Android jscpd reports two import/`@Composable` declaration-context matches. Exact report hash and fingerprints are in `jscpd-exception-request.md`; no exception is approved or recorded.
- User conformance approval remains pending for all 11 Android and 11 iOS states. The comparison indexes are `ui/android/compare/index.md` and `ui/ios/compare/index.md`; state findings are beside each index. No `ui_verification.json` exists until approval is recorded per state.
- A broad Android formula instrumented invocation once tried both connected emulators and failed API 29 at fixture entry (`home_floating_add` missing); the direct API 34 formula run and the API 34 affected registry run both passed. The earlier Android API 29 affected registry evidence passed before the final screen-heading reuse.

No screenshot golden is used. The capture and structure evidence is source-fed; appearance approval remains a user decision per state.

## 2026-12-22 update

- iOS affected journey registry rerun: 14/14 PASS on iPhone 16e after removing the simulator's `zh_Hans-Pinyin` keyboard. This supersedes the earlier 13/14: the history test failed because its typed letter stayed an unfinished Pinyin composition. No app or test code changed for that run. Evidence: `test-results/ios/Formula-Affected-Journey-20261222-english-keyboard-summary.json` and `.log`.
- Correction: removing `zh_Hans-Pinyin` is not a valid fix, because `testPinyinMarkedTextCommitsWithoutLossAndKeepsMarks` (AC-049) requires it and fails without it. The likely cause is that test leaving Pinyin active for later tests. Open: restore the keyboard and make the test switch back.
- User feedback: the formula sheet now leaves 12 dp/pt (was 42) between Cancel/Insert and the open keyboard on both platforms; this supersedes the UI-03/UI-04 frame spacing. Closed-keyboard spacing is unchanged. Real-keyboard gap checks failed before and pass after. Design frames and review captures are not refreshed. `testSavedEditPersistsAcrossBackAndReopen` fails with two PATCHes, also without this change.
- Exception — approved by user, 2026-12-22: the iOS real-keyboard Pinyin UI test (note-editor#AC-049, SC-010) is replaced by the unit test `markedTextFromAnInputMethodCommitsWithoutLossAndKeepsTheChosenMark`, which drives marked text on the real `PlainTextView` and its delegate. No Pinyin keyboard is needed on the simulator; picking a candidate on the actual keyboard is no longer covered. 282 unit and 10 formatting UI tests passed. This closes the open keyboard item above.
- 2026-12-23: `testSavedEditPersistsAcrossBackAndReopen` investigated: not a duplicate send. The first PATCH (title edited, body not yet, expectedVersion 1) left when the pause before the body edit passed the 800 ms autosave delay; the second (both edits, expectedVersion 2) followed. The test's exactly-one-PATCH assertion depends on timing. No code changed.
- 2026-12-23: `testSavedEditPersistsAcrossBackAndReopen` fixed (test only, user-approved): it no longer requires exactly one PATCH; it checks the last save's title and body, the base version of each save, and that no edit was sent twice. 5/5 iterations PASS on iPhone 16e.
