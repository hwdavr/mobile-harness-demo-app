# Harness Retrospective — report-bound jscpd exceptions (2026-12-12)

## Incident

- **Trigger**: the iOS rename-tolerant gate found four repeated windows in required named `#Preview`
  declarations after shared scene, factory, and fixture setup had been extracted.
- **Observed evidence**: the gate reported four new clone pairs in
  `ios/NotesTakingAppiOS/ReviewPreviews/`; its documentation allowed a user-approved exception,
  but the executable gate always returned failure and had no exception artifact format.
- **Affected stage**: Code Quality Fix, iOS, slice US-2.

## Classification

`WORKFLOW_GAP` — approval was described as valid but had no mechanically enforceable representation.

## Invariant

An approved jscpd exception passes only when a versioned manifest binds the complete current clone
report and exact new-clone set to the platform, resolved base commit, user, date, and per-clone reasons.

## Harness change

- `harness/scripts/lib/duplication.py` computes a canonical report-content SHA-256 (excluding only
  jscpd's volatile `statistics.detectionDate`), fingerprints each clone's matched fragment and both
  source windows, and rejects stale, missing, extra, malformed, or mismatched exceptions.
- `harness/scripts/run-stage-gate.py` accepts `--jscpd-exceptions` only with `--jscpd-gate`; default
  behavior remains failure on new clones.
- `harness/scripts/tests/optional-tools-contract-test.py` covers default failure, exact approved
  matching, report changes, and base-commit mismatch.
- `harness/tools/harness-tools.md#jscpd` documents the manifest contract.
- The user approved the four exact iOS preview windows and this gate support on 2026-12-12. The
  approval is recorded at `.scratch/2026-12-12-jscpd-refactor/evidence/jscpd-exceptions-ios.json`.

## Verification

- `python3 -m unittest harness/scripts/tests/optional-tools-contract-test.py` — 8 tests passed.
- `python3 harness/scripts/lib/duplication.py --platform ios --new-since 80f4982 --exceptions .scratch/2026-12-12-jscpd-refactor/evidence/jscpd-exceptions-ios.json`
  — exit 0; exactly four report-bound clone fingerprints matched.
- The report-content SHA-256 is `1149ede2fa2f96fad970497d1dccacb11bf15113ff6280ec2a62c3fc52145a06`.

## Remaining risk

The exception is intentionally tied to a complete report snapshot. Any source-window, clone, base
commit, or other report-content change requires a new explicit approval and manifest.
