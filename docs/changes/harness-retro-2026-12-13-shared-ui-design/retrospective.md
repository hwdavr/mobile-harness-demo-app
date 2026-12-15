# Shared cross-platform UI design retrospective

## Incident and classification

WORKFLOW_GAP: the note editor inventory duplicated the ready frame for iOS because its keyboard
coverage used a separate screen and viewport. The prior contract had no way to scope state and
keyboard rows by platform while sharing a single state. `check-ui-contract.py` also requires
distinct design nodes for distinct states, which is appropriate when the states differ.

## Invariant and repair

Equivalent states are recorded once and checked on every applicable platform; only visible
platform differences need separate states. Both platforms retain their own runtime evidence.
The UX and design-tool skills state this default. The UI contract template and validator accept
an optional `Platform` column (`both`, `android`, `ios`) on state and IME tables, and select the
relevant rows for each platform. Legacy contracts remain supported. The focused regression is
`harness/scripts/tests/shared-ui-contract-test.py`.

## Verification

- Shared UI contract regression: `python3 harness/scripts/tests/shared-ui-contract-test.py` — pass.
- Android and iOS `ui-contract-contract-test.sh` — pass.
- Android and iOS `ime-state-boundary-contract-test.py` — 37 tests each, pass.
- Android and iOS `ux-design-stage-contract-test.py` — pass.
- `python3 harness/scripts/tests/design-variants-contract-test.py` — 5 tests, pass.
- Note editor `harness-planning ui-contract` gate on Android and iOS — pass.
- `bash harness/scripts/check-feature-lifecycle.sh` and `git diff --check` — pass.

No app source or build gate changed. Runtime verification remains required per platform. OpenPencil
font substitution remains a separate design-tool environment blocker; no design is approved here.
