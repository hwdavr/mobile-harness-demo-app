# Harness Retrospective — Lighter rigorous evaluation (2026-12-12)

## Incident

- **Trigger**: user request to make the sliced-lane review lighter once implementation quality was
  consistently good.
- **Observed evidence**: `harness-evaluation` routed by an 8-category 0–5 score with no scoring
  anchors; any overall below `5.0 / 5` forced `To be fixed` and a full `harness-fix` pass, so a
  single naming nit cost a fix pass. In `.scratch/2026-12-05-fix-home-preview-rendering/evaluator-rubric.md`
  one mapper defect was counted in four categories (Correctness 3, Reliability 3,
  Maintainability 4, Code & Test Review 2), producing `3.5 / 5`. Stage 4 also re-ran on-device,
  boundary, and conformance evidence the generator had already recorded for the same commit.
- **Affected stage**: `harness-evaluation` Stages 4–5 and the `harness-fix` entry condition.

## Classification

`WORKFLOW_GAP` — the routing rule depended on an unanchored judgment score instead of the
blocking findings and hard gates the reviews already record, and Stage 4 had no reuse path for
receipt-backed evidence.

## Invariant

An evaluation may route to `To be human reviewed` (Accept) only when no review records a blocking
finding (numbered Required Finding, `REVISION REQUIRED` or `FAIL` row, `REVISION REQUIRED`
verdict) and every hard-gate item is `Yes` or `N/A`; `Revise`/`Block` must cite at least one such
item and route to `To be fixed`. Optional Findings never block.

## Harness change

- `harness/scripts/check-evaluation-fix-contract.sh`: `validate_review_score` replaced by
  `validate_review_verdict` + `blocking_findings`.
- `harness/templates/review-template.md`: score table and `### Overall` removed; verdict rule
  stated once; `## Optional Findings` added to the Code Review and Test Review parts; platform
  hard-gate items accept `N/A` and the fake-only item is phrased so `Yes` passes.
- `.agents/workflows/harness-evaluation.md`: Stage 4 always runs unit/integration tests itself and
  reuses on-device, real-boundary, and conformance evidence whose receipt passes
  `check-evidence-receipt.sh` (recorded as `Up-to-date`), rerunning only stale or missing
  evidence; Stage 5 routes by verdict.
- `.agents/workflows/harness-fix.md`, `.agents/prompts/harness-evaluation.md`,
  `.agents/prompts/harness-fix.md`, `docs/product/product.md`, generator script comments: routing
  wording only.
- Regression fixtures: `harness/scripts/tests/platform/{android,ios}/review-lifecycle-contract-test.sh`
  now assert Accept passes with optional findings only, and is rejected with a Required Finding,
  a `REVISION REQUIRED` row, a `FAIL` row, or a failed hard-gate item; Revise without a blocking
  item is rejected; Revise must route to `To be fixed`; a score line is not a verdict.

## Follow-up in the same session: harness-fix as a definition of done

- `.agents/workflows/harness-fix.md` rewritten in the `standard-change` style: scope (blocking
  findings only), a seven-item definition of done met by evidence under `summary.md` `## Fix Pass`,
  a close step, and failure/escalation rules. The five Fix-Stages, their receipts, and per-stage
  delegation are gone; one `implementer` may use a `tester` subagent.
- `check-evaluation-fix-contract.sh --fix` no longer requires `record-stage.py --fix` receipts; it
  requires non-empty `## Fix Pass` evidence instead (report-status, verdict, acceptance-evidence,
  and tracker checks are unchanged).
- `harness/templates/summary-profiles/harness-fix.md` marked legacy; `record-stage.py --fix` stays
  because `.scratch/2026-12-05-fix-home-folder-filter` already has fix receipts its summary renders.
- Contract tests: `review-lifecycle` (both platforms) rejects a fix pass without `## Fix Pass`;
  `gate-failure-stop` checks "A failing required gate keeps the fix pass incomplete." and the
  `Unresolved ⚠️` escalation; `agent-routing` requires only `implementer` for `harness-fix` and
  rejects a per-stage delegation link there.
- `.claude/agents/evaluator.md`: "run the tests and gates yourself" now matches Stage 4 — the
  evaluator runs source-rule, build, unit, and integration checks itself and reuses device,
  boundary, or conformance evidence only when its receipt validates for the current commit.
- `harness/scripts/tests/instruction-budget-contract-test.sh`: L1 limit raised from 24,000 to 25,000
  bytes at the user's request (Android L1 was 24,054).

## Verification

- `bash harness/scripts/tests/platform/android/review-lifecycle-contract-test.sh` — PASS
- `bash harness/scripts/tests/platform/ios/review-lifecycle-contract-test.sh` — PASS
- `harness/scripts/tests/*.sh` (run outside the sandbox, which blocks their temp folders and git
  worktrees) — 36/37 PASS. `run-platform-gate-tests.sh` fails 1 of its 38 checks: the journey-registry
  fixture needs a real Android build output (`output-metadata.json`); unrelated to this change.
- `check-feature-lifecycle.sh` — valid; `git diff --check` — clean.
- No app source changed; app build, unit, lint, and device gates are not affected.

## Routed / out of scope

- Existing `review.md` / `evaluator-rubric.md` files in completed workspaces keep their scores;
  they are not re-validated.
- The independent evaluator stays mandatory (`AGENTS.md`).

## Remaining risk

Reusing receipt-backed device evidence means the evaluator no longer re-observes a device run on
an unchanged commit; staleness is still caught by the receipt hashes.
