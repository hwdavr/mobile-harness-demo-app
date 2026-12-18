# Android Release Robolectric Compose Host

## Cause and fix

The merged debug app manifest contains `androidx.activity.ComponentActivity` from
`debugImplementation("androidx.compose.ui:ui-test-manifest")`; the merged release app manifest
does not. Release Robolectric tests still use the app's release manifest and Compose's
`createComposeRule()` launches `ComponentActivity`, so the host could not be resolved.

Added the test-only `ComposeTestHostRule.kt` helper. It registers the Compose host's
`ActivityInfo` in Robolectric's in-memory `ShadowPackageManager` before the Compose rule runs.
All Compose/Robolectric test classes use the helper. This avoids a production/test dependency
scope change and adds no activity to the shipped release manifest.

## Verification

| Check | Command | Result |
|---|---|---|
| Release unit suite | Existing Gradle 8.7 distribution: `gradle :app:testReleaseUnitTest --offline --rerun-tasks` from `android/` | Exit 0; 103 tests across 13 classes, 0 failures, 0 errors, 0 skipped. JUnit XML: `android/app/build/test-results/testReleaseUnitTest/`. |
| Release manifest boundary | `rg 'androidx.activity.ComponentActivity' android/app/build/intermediates/merged_manifests/release/processReleaseManifest/AndroidManifest.xml` | No match; Compose host remains absent from the merged release manifest. The debug merged manifest still supplies it to debug packaging. |
| Android Code Quality Fix gate | `python3 harness/scripts/run-stage-gate.py .scratch/2026-12-04-home-recent-previews --stage 'Code Quality Fix' --platform android --slice US-1` | Gate not recorded: KtLint, Detekt, lintDebug, and full-source rules pass; coverage check fails at 65.83% (393/597), below 80%. Full log: `evidence/stage-gates/us-1-code-quality-fix-android.log`. |

## Remaining coverage evidence

The largest uncovered areas are outside this change: `AndroidSessionStore` (53 lines),
`Auth0WebAuthGateway` (37), `createNotesService` (18), and `MainActivityKt` (13). Feature-code
misses include 11 lines in `DefaultNoteTitleRepository` (mostly preview renewal failure paths),
3 in `HomeViewModel`, and the `HomePreviewResult.SessionEnded` constructor. The quality stage
remains open because project-owned coverage does not meet its required threshold.
