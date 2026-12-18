# Harness Retrospective — Journey registry test fakes a complete Android build

## Incident

- **Trigger**: `harness/scripts/tests/platform/android/journey-registry-contract-test.sh` failed on
  `main` (2026-12-18), and `run-platform-gate-tests.sh` failed with it.
- **Observed evidence**: case 11 (`--run-one J-DUMMY-JOURNEY`) stopped with `FAIL: cannot determine
  built APK instrumentation identities: [Errno 2] No such file or directory:
  …/app/build/outputs/apk/debug/output-metadata.json`.
- **Initial misreading**: the failure was first reported as "needs a built APK". It does not. The test
  fakes `gradlew` and `adb`; no build or device runs.

## Classification

`HARNESS_ENVIRONMENT`. The Android runner (`android/harness/scripts/run-android-instrumented-tests.sh`)
reads the app ID, test app ID and instrumentation runner from the build's own output, so it never
trusts config or an installed instrumentation. The Android repo's
`android-instrumented-runner-contract-test.sh` fakes those files. This common-repo test's fake
`gradlew` created only empty APKs.

## Invariant

A fake Android build in a contract test leaves behind everything the real runner reads: both APKs,
both `output-metadata.json` files, and the packaged androidTest manifest with its instrumentation
targeting the app.

## Change

`harness/scripts/tests/platform/android/journey-registry-contract-test.sh`, case 11: the fake `gradlew`
also writes the two `output-metadata.json` files (`$APP_PACKAGE`, `$APP_PACKAGE.test`) and the
packaged manifest (`$APP_PACKAGE.HiltTestRunner` targeting `$APP_PACKAGE`). These are the same
identities the fake `adb` already reports.

## Verification

- `bash harness/scripts/tests/platform/android/journey-registry-contract-test.sh`: PASS, all 13
  cases. Case 11 still rejects a run whose instrumentation executed an unrelated method
  (`did not execute registered journey method(s)`).
- `bash harness/scripts/tests/run-platform-gate-tests.sh`: exit 0, 38 passed, 0 failed. It failed before
  the change on this test.

No app source changed.
