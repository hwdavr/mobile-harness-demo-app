# Harness Retrospective — UI plan paths and SwiftUI preview wrappers (2026-12-12)

## Incident

- **Trigger**: The approved US-2 UI contract report could not pass runtime evaluation on iOS.
- **Observed evidence**: `implementation-plan.md` Project Structure lists `ios/NotesTakingAppiOS/ReviewPreviews/` as an affected directory. `check-ui-contract.py --runtime` rejected it because only files were resolved. After that was fixed, report evaluation rejected previews whose `#Preview` body called a fixture helper or a fixture type's computed `content` property before rendering `MainTabsScreen`. The check also missed a helper shared from a second file under `ReviewPreviews/`.
- **Related fixture mismatch**: The contract state is `signed-in-account`, but the existing equivalent iOS preview was named `settings-signed-in`. The exact state-named preview requirement correctly found no capture target.
- **Affected stage**: Sliced-lane US-2 Test, runtime UI contract and visual evidence evaluation.

## Classification

`HARNESS_ENVIRONMENT` — the UI validator and iOS screen-frame check produced misleading failures for valid approved paths and deterministic previews. The preview-name mismatch was fixed in the approved review-fixture scope.

## Invariant

A planned UI entry may resolve to an existing file or to a directory containing platform source files; a named screen-frame preview is valid when its fixture helper functions or types in `ReviewPreviews/` resolve to a production screen, and every state still has an exact named review target.

## Harness change

- `harness/scripts/check-ui-contract.py`: resolves a planned UI directory to its `.swift`, `.kt`, or `.java` source files and keeps a clear failure for empty directories. The approved plan entry is `.scratch/2026-12-12-jscpd-refactor/implementation-plan.md:59` (`ios/NotesTakingAppiOS/ReviewPreviews/`).
- `ios/harness/platform_adapter.py`: the iOS screen-frame validator follows preview helper functions, types, and extensions in the named file and sibling Swift files under `ReviewPreviews/` before deciding whether the preview renders a production screen.
- Regression fixtures: `harness/scripts/tests/ui-cross-platform-contract-test.py` covers an iOS planned directory and rejects one without Swift sources; `harness/scripts/tests/platform/ios/ui-screen-frame-capture-contract-test.sh` covers direct views, same-file and cross-file helper functions, helper types/extensions, and wrappers that resolve only to a component.
- Approved app fixture: `ios/NotesTakingAppiOS/ReviewPreviews/OnboardingReviewPreviews.swift` names the shared signed-in settings fixture as both `settings-signed-in` (legacy) and `signed-in-account` (current contract state). The render body is shared; the user-approved capture and its hash remain unchanged.
- Approval: the user approved all 18 current renders on 2026-12-12. Recorded in `.scratch/2026-12-12-jscpd-refactor/ui_verification.json` with per-capture SHA-256 values.

## Verification

- `python3 harness/scripts/tests/ui-cross-platform-contract-test.py` — PASS, 3 tests.
- `bash harness/scripts/tests/platform/ios/ui-contract-contract-test.sh` — PASS.
- `bash harness/scripts/tests/platform/android/ui-contract-contract-test.sh` — PASS.
- `bash harness/scripts/tests/platform/ios/ui-screen-frame-capture-contract-test.sh` — PASS, including same-file and cross-file helper function and type/extension cases.
- `python3 -m py_compile ios/harness/platform_adapter.py` — PASS.
- Android and iOS `check-ui-contract.py --runtime` — PASS, 9/9 selected states each; logs in `.scratch/2026-12-12-jscpd-refactor/evidence/logs/US-2/ui-contract.*-runtime-final.log`.
- Android and iOS `check-visual-evidence-contract.sh --evaluate` — PASS; logs in `.scratch/2026-12-12-jscpd-refactor/evidence/logs/US-2/visual-contract.*-final.log`.
- `bash harness/scripts/check-feature-lifecycle.sh` — PASS.
- `git diff --check` — PASS.

## Routed items

No production behavior changes were needed. The visual differences recorded for the 18 approved renders remain documented in each platform's `findings.md` and `ui_verification.json`.

## Remaining risk

The iOS preview relationship check is a lightweight Swift source scan rather than a full compiler AST. It follows helper functions and type/extension bodies in the review preview source directory; unusual macro-generated indirection may still need explicit contract support.
