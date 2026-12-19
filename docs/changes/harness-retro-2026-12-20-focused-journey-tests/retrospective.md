# Focused Android and iOS journey gates

## Incident

The sliced-lane Test gate ran all 13 registered journeys per platform even for a localized change.
Standard and Quick Change also used the iOS scheme's default test selection, which includes both
the unit and UI targets, for their unit-test gate.

## Classification

`WORKFLOW_GAP`. The platform runners already accepted individual test selectors. The sliced-lane
workflow required the full registry and the harness had no change-based selector. Standard and
Quick Change needed an explicit iOS unit target.

## Invariant

The journey gate narrows a run only when it can compare app and common Git baselines and map
every changed app path to registered journeys without a shared-input change.

## Change

- `check-journey-registry.sh --run-affected` uses a slice's Verify Baseline receipt or explicit app
  and common baseline commits. It checks committed, staged, unstaged, and nonignored untracked
  paths. It reports the selected IDs and associated paths, or the reason for running the full
  registry. Both modes use the existing platform runners and executed-method checks.
- The initial mappings cover feature-owned Editor and Folders files on both platforms. Shared
  inputs, unmapped app files, and missing or unusable baselines trigger the full registry.
- Standard uses the focused gate when Impact identifies a journey dependency. Sliced-lane uses it
  for the Test gate. Both workflows still require all applicable acceptance and runtime evidence.
- Quick and Standard explicitly select `NotesTakingAppiOSTests` for the iOS unit gate. Quick
  still runs the declared journey for a new screen via `--run-one`. The full registry remains
  available via `--run-all`.

## Verification

- `python3 harness/scripts/tests/journey-impact-contract-test.py` passed five cases covering both
  platform adapters. An editor-only change selected 6 of 13 journeys on each platform. The
  contracts also verified paired slice baselines, staged rename paths, and full-suite fallbacks.
- `bash harness/scripts/tests/standard-change-contract-test.sh` passed on both platforms.
- `bash harness/scripts/tests/run-platform-gate-tests.sh` passed all 38 Android and iOS contracts.
- `bash harness/scripts/check-feature-lifecycle.sh` and `git diff --check` passed.
- On Android API 34 (`emulator-5554`), `--run-one J-SAMPLE-TABS-ANDROID` exited 0 with one
  instrumented test passed. Runner evidence is in
  `android/.qa-artifacts/android-instrumented/20261219T234723Z-91427/`.
- On the iPhone 16e simulator (iOS 26.5), `--run-one J-SAMPLE-TABS-IOS` exited 0 with one test
  passed. Xcode produced `Test-NotesTakingAppiOS-2026.12.20_07-47-14-+0800.xcresult` in DerivedData.

The runtime smoke tests checked the platform runners with one selector each. The cross-platform
contract tests checked diff selection and command generation. This change touched the common
harness and its workflows.
