# Deriving required checks from the diff (phase 1, report only)

**Incident.** The Rule Applicability gates check that ten rows exist and use the allowed wording. They do not compare a decision with the diff. `.scratch/2026-12-07-archive-home-note-option/intent.md` recorded `API | Not applicable — contract unchanged.` and `OBS | Not applicable — no telemetry requested.`, while the change added a client call, DTOs, a stored device identifier, and failure logging. Its own review noted the logging ("OBS: the row says no logging changes; both data layers log archive failures") as non-blocking.

**Classification.** `HARNESS_ENVIRONMENT`: the validators accept a decision the diff contradicts.

**Invariant.** A rule whose trigger appears in the diff is Required unless the user approved an exception. A rule without a trigger is undecided, never Not applicable.

## Change

- `.agents/project-rules.yml`: `triggers` and `enforcement` on the seven conditional matrix rules, and a `checks` section. `contract-validation` is declared `status: missing`, because no script compares app code with `sharedContracts/openapi.yaml`.
- `harness/scripts/resolve-rules.py`: one-line lists and policy validation. `--check` fails when a trigger has no detector on a platform, or a check's script or skill does not exist.
- `harness/scripts/lib/rule_triggers.py`: compares normalized matches before and after a change, so reformatting and moved code do not fire.
- `harness/scripts/required-checks.py`: the report. Findings never change its exit status.
- `RULE_TRIGGERS` in `android/harness/platform_adapter.py` and `ios/harness/platform_adapter.py`, required by `harness/scripts/lib/harness_platform.py`.
- Tests: `required-checks-contract-test.py` (new) and `rule-registry-contract-test.sh` (extended).

No workflow, rule, or skill changed, and no gate calls the report.

## Replay

Eleven delivered changes on both apps, seven conditional rules each: 154 decisions. The detectors were refined once against these same changes (iOS DTO wire shape, `;` in normalization, placed `…Screen` views as routes), so this is not an independent measurement.

| Result | Count | Where |
|---|---|---|
| Agrees with the recorded decision | 136 | |
| Triggered, recorded Not applicable | 8 | archive: `API`, `OBS` (real misses, both apps) · lint-gates: `SUI` (view code rewritten with no intended visual change, both apps) · jscpd: `L10N` (existing strings moved or de-duplicated, both apps) |
| Recorded Required, not triggered | 10 | home-recent-previews and home-folders-search: `SEC` · jscpd: `API`, `OBS`, `SEC` (both apps each) |

The last row is why untriggered rules stay a judgement: no detector sees how account data is used, or a refactor of shared request and session-recovery handling under `data/notes`. `openapi_change` was not evaluated in the replay. New SDK dependencies have no trigger yet.

## Verification

- `python3 harness/scripts/resolve-rules.py --check`: exit 0.
- `python3 harness/scripts/tests/required-checks-contract-test.py`: 8 tests, OK.
- `rule-registry`, `rule-applicability`, `context-index`, `instruction-change-approval`, `plan-template-fragments`, `agent-routing`, `standard-change`, `spec-plan-consistency`, and `claude-hooks` contract tests: PASS.
- `run-platform-gate-tests.sh`: 37 passed, 1 failed (`android journey-registry-contract-test.sh`). `instruction-budget-contract-test.sh`: FAIL, `android L1 instruction budget exceeded: 24054 bytes (limit 24000)`. Both fail the same way on a clean clone of `main`.
- No app source changed, so app builds, unit, and device tests were not run.

## Remaining

- Phase 2, enforcement in the gates and the matching workflow and skill text, needs user approval of the exact files.
- The two failures on `main` are outside this change.
