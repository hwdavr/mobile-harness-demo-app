# Harness Retrospective — jscpd receipt ordering (2026-12-12)

## Incident

- **Trigger**: The iOS US-2 Code Quality Fix gate was required to include the rename-tolerant jscpd check.
- **Observed evidence**: `run-stage-gate.py` recorded Code Quality Fix as complete inside `stage_gates.run_gate()` before running the optional jscpd check. A later jscpd failure returned a failing process status while leaving a green stage receipt behind.
- **Affected stage**: Sliced-lane US-2 Code Quality Fix, iOS.

## Classification

`HARNESS_BUG` — a compound stage gate could report failure while persisting a success receipt for the same stage.

## Invariant

A Code Quality Fix receipt is written only after every requested check, including jscpd report and new-clone checks, exits successfully.

## Harness change

- `harness/scripts/lib/stage_gates.py`: `run_gate` can defer recording a passing Code Quality Fix result; `record_gate_success` appends the receipt only after the caller's remaining checks pass.
- `harness/scripts/run-stage-gate.py`: when jscpd options are requested, it runs the platform checks without recording, then runs jscpd, and records the passing stage only if both groups pass.
- Regression: `harness/scripts/tests/optional-tools-contract-test.py` verifies a jscpd failure returns nonzero and leaves the success-recorder untouched, while a passing jscpd check records the stage.

## Verification

- `python3 harness/scripts/tests/optional-tools-contract-test.py` — PASS, 7 tests.
- `python3 harness/scripts/tests/stage-gate-hook-contract-test.py` — PASS, 13 tests.
- `python3 -m py_compile harness/scripts/lib/stage_gates.py harness/scripts/run-stage-gate.py harness/scripts/tests/optional-tools-contract-test.py` — PASS.
- The iOS Code Quality Fix gate with the approved baseline is rerun after final regression evidence; its jscpd outcome is recorded separately below if required preview declarations remain.

## Routed items

No lint or clone rule is suppressed, and the jscpd threshold and report configuration are unchanged. A failing requested jscpd check now leaves Code Quality Fix open.

## Remaining risk

This change covers jscpd options passed to `run-stage-gate.py`; the automatic hook continues to run the ordinary fixed stage gate when callers record a stage without invoking the explicit jscpd-enabled command.
