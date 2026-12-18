# android-tab-spacing — Reduce bottom tab spacing

**Lane**: quick-change
**Kind**: appearance
**Status**: Approved — user, 2026-12-02
**Input**: "reduce the gap between the navigation tabs and the navigation bar gap"; "Only reduce for android, compare with the iOS gap, ios looks ok"
**Design source**: Existing sample tabs UI contract `.scratch/2026-11-30-sample-tabs/UI_contract.md` states sample-home-selected, sample-folders-selected, sample-settings-selected; iOS `SampleTabsScreen.swift` bottom placement is the comparison reference.

## Intent

Reduce Android's space below the tab bar toward the iOS appearance while retaining the system navigation inset so tabs remain usable. Keep iOS and all tab behavior unchanged. Approved approach: use 18 dp total from the screen bottom, including the navigation bar, or the system inset if larger. Compare on a device with iOS before visual approval.

User clarification, 2026-12-02: target 18 dp total from the screen bottom, including the system navigation bar; use the system inset when it exceeds 18 dp to avoid overlap.

## Entry Check

- [x] Appearance edits only an existing Android UI view, with no state, interaction, callback, or navigation change.
- [x] No new screen, route, data, API, permission, platform service, dependency, or analytics event.
- [x] Existing sample tab design and approved visual-pattern exception apply; 18 dp bottom placement was clarified and approved by the user.
- [x] Scenario is appearance only.
- [x] Logic-only bug reproduction is not applicable.
- [x] One existing production UI file in one app.

## Scenario Affected

None — appearance

## Differences

| State | Element | Reference value | Current code value | File |
|---|---|---|---|---|
| Home, Folders, Settings | Tab bar bottom position | iOS 18 pt from screen bottom; compare visually, preserving Android system inset | Android 16 dp plus navigation bar inset | `android/app/src/main/java/com/example/notesapp/ui/sample/screen/SampleTabsScreen.kt` |

## Files

- `android/app/src/main/java/com/example/notesapp/ui/sample/screen/SampleTabsScreen.kt` — apply total bottom clearance of 18 dp or the larger system navigation inset.

## Tests

- `SampleTabsStructureTest.home`, `.folders`, `.settings` — preserve tab identifiers and structure in all three states.
- Capture Android and compare with iOS; check navigation-bar clearance on a connected Android device.

## Result

Skill invocation interface unavailable; applicable skills are read from their repository files.

### Verification progress — 2026-12-02

- `check-quick-change.sh --platform android ... --base HEAD`: exit 0, one changed production file; default base fails because it includes prior authentication branch changes.
- Android `check-full-source-rules.sh`: exit 0.
- `./gradlew testDebugUnitTest ktlintCheck detekt assembleDebug`: exit 1; build, formatting and detekt tasks passed, but 14 of 104 unit tests failed, including all three sample tab structure checks and 11 onboarding structure checks. Their existing approved-frame geometry assertions require investigation; visual conformance is not established.
- `./gradlew lintDebug installDebug`: exit 0; installed on emulator-5554.
- `SampleTabsReviewCaptureTest` with record flag: exit 0, three captures in `/private/tmp/sample-{home,folders,settings}-review.png`; review chrome is simulated. These captures do not establish the system navigation inset comparison.
- Self-check and UI conformance: pending; no user visual approval. No completion claimed.

### Verification after clarification

- `./gradlew testDebugUnitTest ktlintCheck detekt assembleDebug lintDebug installDebug`: exit 0; 104 tests, 0 failures; installed on emulator-5554.
- `check-full-source-rules.sh`: exit 0. Scope gate against HEAD: exit 0.
- Visual comparison and per-state user approval remain pending; no conformance completion claimed.
