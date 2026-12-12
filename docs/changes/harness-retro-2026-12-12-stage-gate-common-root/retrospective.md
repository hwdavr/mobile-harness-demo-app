# Harness Retrospective — stage gate common root (2026-12-12)

## Incident

- **Trigger**: Android Code Quality Fix failed while running the disposition audit test from the app checkout.
- **Observed evidence**: The test launches common harness tooling through `HARNESS_COMMON_ROOT`; the stage runner changed its working directory to `android/` but did not populate that variable when absent from the caller's environment.
- **Affected stage**: Sliced-lane US-2 Code Quality Fix, Android.

## Classification

`HARNESS_ENVIRONMENT` — the gate subprocess did not receive the common workspace location required by app-side checks.

## Invariant

Every stage-gate subprocess receives `HARNESS_COMMON_ROOT` pointing at the active common harness checkout, unless the caller explicitly provides a value.

## Harness change

- `harness/scripts/lib/stage_gates.py`: `gate_env` now receives the active common root and supplies its resolved path when `HARNESS_COMMON_ROOT` is unset or empty. A caller-provided nonempty value remains intact.
- Regression: `harness/scripts/tests/stage-gate-hook-contract-test.py` checks that both Android and iOS gate environments receive the common root when the caller leaves it unset.

## Verification

- `python3 harness/scripts/tests/stage-gate-hook-contract-test.py` — PASS, 13 tests.
- The Android disposition audit is rerun as part of the US-2 Code Quality Fix gate after platform clone fixes are complete.

## Routed items

No app behavior or gate scope changed. The gate now invokes the same checks with the common harness path available.

## Remaining risk

An explicitly supplied but stale `HARNESS_COMMON_ROOT` is preserved by design; callers that override it are responsible for selecting the intended checkout.
