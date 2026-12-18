# Session Handoff

## Verified Now

- What is currently working: US-1 and US-2 on Android and iOS. Sign-in/restore/sign-out, the tab shell, Settings account display, and (US-2) authenticated Home note titles with loading, empty, error/Retry, same-session retention and single-flight renewal after a 401. Both slices are `passing`; the tracker row is `To be reviewed`.
- What verification actually ran:
  - Android: `assembleDebug testDebugUnitTest ktlintCheck detekt lintDebug` exit 0; `check-full-source-rules.sh` exit 0; direct-runner TC-US-1-13 and TC-US-2-01/15 (plus per-row runs TC-US-2-02/03/08–14); `check-platform-evidence.sh` PASS for US-1 and US-2; traceability PASS (US-1 34, US-2 15); `check-journey-registry.sh --run-all` exit 0; OnboardingStructureTest 16/16.
  - iOS: xcodebuild builds; AccountJourneyTests (only TC-US-1-15 fails, accepted), AuthenticatedHomeJourneyTests 11/11, SampleTabs UI 5/5 + structure 3/3, OnboardingStructureTests 16/16, unit suites; `check-ui-test-http-boundary.sh` exit 0; direct-runner TC-US-1-13 and TC-US-2-01/15; platform-evidence PASS; traceability PASS; swiftlint 0 errors; coverage 93.60% (US-2 run).
  - Visual review: user approved all 16 states on both platforms on 2026-12-02 (`ui_verification.android.json`, `ui_verification.ios.json`).

## Changed This Session

- Code or behavior added: US-1 auth stack (commits android 69792c7, ios e9313ae, root c3b25a5) and US-2 Notes transport/title mapping/renewal, Home states, design-exported icons and layout fixes (android 312a3c1, ios b541535, root 537eede). No push.
- Infrastructure or harness changes: none to `.agents/` or gate scripts. UI_contract.md Settings state `signed-in` renamed `signed-in-account` (user-approved).

## Broken Or Unverified

- Known defects: iOS `check-full-source-rules.sh` exits 1 on the approved NAV exception only (`MainTabView.swift:1:1`). `check-visual-evidence-contract.sh --evaluate` cannot run (expects one `ui_verification.json`; per-platform files are used, as in sample-tabs) — verified with `check-ui-contract.py --evidence-root` instead. `./gradlew koverLog` runs release unit tests where Compose `ComponentActivity` is missing, so Robolectric structure/capture tests fail there (debug passes).
- Unverified (user-approved): real hosted Auth0 login, Notes API and Auth0 token renewal (mock-verified; no real Notes host/test account); Auth0 renewer blank refresh/ID-token omission; TC-US-1-15 (no signed builds); Android coverage 65.38% vs 80%; Android API 24/34 not run; non-structural visual differences (SF Symbols, folder fills, shadows, row heights).
- Risk for the next session: `docs/product/requirements/` capability files are not yet reconciled; `archive-change.py` and the `## Product Requirement Reconciliation` section are pending (T026). `NOTES_API_HOST` real values must be in the untracked `android/local.properties` and `ios/Config/Secrets.xcconfig` for a real-backend run.

## Next Best Step

- Highest-priority unfinished feature: review of `onboarding-authentication` (`feature-review` / `harness-evaluation`), then archive and reconcile (T026).
- Why it is next: both slices pass; the tracker waits for review.
- What counts as passing: evaluator review without findings; `archive-change.py` merges specs; `check-product-docs.py` passes.
- What must not change during that step: the `-UITesting` gating, session/renewal contracts, approved exceptions.

## Commands

- Startup: `python3 harness/scripts/record-stage.py .scratch/2026-11-30-onboarding-authentication --status`
- Verification: `bash harness/scripts/check-platform-evidence.sh --platform <android|ios> .scratch/2026-11-30-onboarding-authentication --evaluate --slice US-2`
- Focused debug command: `ANDROID_SERIAL=emulator-5554 bash android/harness/scripts/run-android-instrumented-tests.sh --class com.example.notesapp.AuthenticatedHomeJourneyTest#<method>`; `xcodebuild … test -only-testing:NotesTakingAppiOSUITests/AuthenticatedHomeJourneyTests/<method>`
