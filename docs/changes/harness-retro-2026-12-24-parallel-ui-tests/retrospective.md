# Harness retrospective — full UI runs were serial

- **Incident**: closing `note-editor-links`, the agent ran both full UI suites one after the other, each on one
  device. The user asked why, then asked for the harness to say it explicitly.
- **Classification**: `WORKFLOW_GAP`. iOS parallel clones existed only as an opt-in variable for journey runs
  (`ios/harness/platform_adapter.py`), and no index mentioned it or running the two platforms together.
- **Invariant**: a full UI run uses 3 iOS simulator clones, and both platforms run at the same time; a serial run is
  stated as such in the evidence.
- **Change**: "Full UI test runs" sections in `ios/AGENTS.md` and `android/AGENTS.md`.
- **Enforcement**: instruction only. No gate checks it, because serial runs are still valid evidence.
- **Verification**: `git diff --check`. The 3-clone full-suite command has not been run yet.
- **Remaining risk**: parallel clones may make keyboard or timing tests flaky; failures are rerun alone.

## Follow-up: full suites need approval

The user decided the same day that a full UI suite runs only when needed and after they approve it; otherwise the
affected journeys and the changed screens' test classes run. Changed: the three `ci-checks.md` gates and both
platform `AGENTS.md` sections. No CI/CD pipeline exists, so nothing else runs the full suites.

## Follow-up: what running it showed

- Animations off (iOS launch flag, Android runner): the same 51 iOS tests took 570 s instead of 601 s, one run each.
- A 3-clone run had nine keyboard failures on one clone. The `iPhone 16e` simulator later stopped showing its software
  keyboard in serial runs too; a newly created simulator passed the same 60 tests. Cause not established, so parallel
  is no longer stated as the default.
