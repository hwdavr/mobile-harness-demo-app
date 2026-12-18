# lint-gates-green — Make the lint gates pass in both apps

**Mode**: standard
**Status**: Archived — 2026-12-06
**Platforms**: android, ios
**Input**: "Make the lint gates pass in both apps. [...] fix root causes with no suppressions or baseline files unless the user approves them. [...] Done: the three commands exit 0, and both apps still build and their unit tests pass."

## Intent

`./gradlew detekt`, `./gradlew ktlintCheck --continue` and `swiftlint` fail on code that is already
there, so no change in either app can be marked complete (including
`home-selected-folder-border-title`). Make all three exit 0 without changing what users see or do.

## Mode Reason

Fast `refactor` fails its entry check: UI view files are edited, iOS needs more than 5 production
files, and test files change. No Rigorous trigger: no auth behavior, storage, transport, navigation,
migration, or contract change.

## Scope

- In: fixes for the measured findings (2026-12-06): Android detekt 28 weighted issues and ktlint 193
  findings; iOS SwiftLint 104 violations (1 serious).
- In: findings in the files of the Home change, now committed (android `b036a1d`, ios `1a12cd0`,
  not pushed); this change edits on top of those commits.
- Non-goals: behavior or appearance changes; lint configuration, thresholds, suppressions or baseline
  files; closing the Home change; `ios/screenshots/` and the uncommitted root-repo files.

## Acceptance Criteria

- With no behavior change, `home-tab.md#AC-004` and every other scenario covered by the existing unit
  and UI tests must keep passing.
- `./gradlew detekt`, `./gradlew ktlintCheck --continue` and `swiftlint` exit 0.

## Rule Applicability

Vocabulary and triggers: `harness/templates/rule-applicability-template.md`.

| Rule ID | Decision | Trigger / reason and planned evidence |
|---|---|---|
| ARCH | Required | Types and files are split within their current layers; full-source rules. |
| IMPL | Required | Refactors keep every branch real; existing tests. |
| TEST | Required | Existing unit tests with unchanged assertions, same or higher executed count; iOS full suite. |
| SUI | Not applicable — view files get line wraps, an unused import removal and a helper-signature refactor; no view output, state, accessibility, color or input change | Existing structural UI tests; user decision (2026-12-06). |
| L10N | Not applicable — no copy, format or label change | |
| NAV | Not applicable — `MainTabsScreen` lines are wrapped only; no route or back-stack change | |
| API | Not applicable — no endpoint, DTO or schema change | |
| OBS | Not applicable — no new async, persistence, error or logging behavior | |
| ANL | Not applicable — analytics: none | |
| SEC | Not applicable — `UITestAuthComposition` and auth tests are reformatted only; no auth, storage or transport change | |

## Decisions

- Formatting: auto-format (`ktlintFormat`, `swiftlint --fix`), then wrap the rest by hand.
- Android structural findings: `HomePreviewContentMapper.toPreviewText` is split to meet `ReturnCount`;
  the three swallowed exceptions in `AppTabsStructureTest` keep the original failure message.
- iOS structural findings (16): split the long test classes and files (keeping journey-registry
  selectors where they are, adding new files to the Xcode project); replace the large tuples with named
  types; group the `folderCard` parameters; fix the optional, `static` and `Data`-to-`String` findings.

## Verification

| AC / Rule | Android | iOS | Level |
|---|---|---|---|
| AC-004 | existing `HomeViewModelTest`; `HomeFolderFilterJourneyTest` | existing `HomeViewModelTests`; `AuthenticatedHomeJourneyTests` | unit / device |
| Lint | `detekt`, `ktlintCheck --continue` exit 0 | `swiftlint` exit 0 | gate |
| ARCH, IMPL, TEST | `assembleDebug testDebugUnitTest lintDebug`, full-source rules, coverage | `xcodebuild … test`, full-source rules, coverage | build / unit / UI |

- Runtime evidence: none — no runtime change. Existing structural UI tests run.
- Triggered gates: coverage on both apps.
- Independent review: no — no trigger.

## Open Questions

None.

## Result

Baseline (2026-12-06, before edits): `detekt` 28 weighted issues; `ktlintCheck --continue` exit 1;
`swiftlint` exit 2, 104 violations (1 serious), re-run after the Home commits with the same count.

Android (`JAVA_HOME` = Android Studio JDK, 2026-12-06):

- `./gradlew detekt ktlintCheck assembleDebug testDebugUnitTest lintDebug :app:koverXmlReportDebug --continue`
  exit 0; `./gradlew ktlintCheck --continue` exit 0; unit tests 156 run, 0 failed.
- `bash harness/scripts/check-full-source-rules.sh` exit 0; coverage 83.90% (547/652) PASS.
- `connectedDebugAndroidTest` (`HomeFolderFilterJourneyTest`, `HomePreviewBoundaryTest`) on
  `emulator-5554`: 7 run, exit 0. The other instrumented classes were not run.
- `ANDROID_SERIAL=emulator-5554 ./gradlew installDebug` exit 0.

iOS (2026-12-06):

- `swiftlint` exit 0, 0 violations in 94 files; `bash harness/scripts/check-full-source-rules.sh` exit 0.
- `xcodebuild ... test -enableCodeCoverage YES` on "Sample Tabs Review 16e"
  (`D3D6FFF4-004C-4541-BB09-1391776102CB`) exit 0: 53 Swift Testing + 84 XCUITest, 0 failed. A first
  run failed to compile on two stale names in `HomeScreen.swift`; fixed, then re-run in full.
- `check-coverage.sh <xcresult> --exclude-target Auth0` (third-party target): 88.21% (756/857) PASS.
- `xcrun simctl install A0CE9DA0-9E30-4299-8002-48390788FA06` (iPhone 16) exit 0.

Diff checks: no suppression, baseline or lint-config change. Test declarations 137 before and after on
iOS; no iOS assertion removed (two `XCTUnwrap` added). Android's three display assertions in
`AppTabsStructureTest` now run through one helper that keeps the failure cause.

Review: self-review — 0 blocking (resolved), 2 non-blocking. (1) No visual conformance review (SUI Not
applicable, user decision); existing structural UI tests pass. (2) Android instrumented classes outside
the two above were not re-run; their shared `NotesFixtureSupport.kt` has line wraps only.

Nothing is committed.

Archive: this change has no `specs/` delta, and `archive-change.py` refuses a workspace without one
(exit 1), so the Archived status was set by hand after approval (user, 2026-12-06).

Self-check: pass
