# Harness Retrospective — jscpd new-clone gate, report, and Android↔iOS compare (2026-12-12)

## Incident

- **Trigger**: user request to use more of jscpd than the advisory exact-clone scan, and to add
  `--compare android/ ios/` to the Android-to-iOS migration workflow.
- **Observed evidence**: `harness/scripts/lib/duplication.py` ran one exact-clone scan whose result
  never failed a stage, so a change could add copy-pasted (or copy-pasted-and-renamed) code without
  any gate noticing. A trial against HEAD on the current tree found 5 renamed copies in uncommitted
  Android edits that the exact scan's advisory output does not single out.
- **Affected stage**: Code Quality Fix (sliced lane, standard change) and Android Behavior Analysis
  (migration).

## Classification

`WORKFLOW_GAP` — duplication had no gate, and the migration workflow had no mechanical way to find
Android functions without an iOS counterpart.

## Invariant

A change may not add clones (renamed copies included, import-only blocks excluded) to an app's
production sources relative to the app commit it started from; when jscpd is unavailable the check
is recorded `missing (not run)`, never passed.

## Harness change

- `harness/scripts/lib/duplication.py`: `new_clones(platform, base_ref)` (gate, exit 1 on added
  clones; `--ignore-identifiers --ignore-literals --ignore-annotations --baseline-from-ref`, run in
  the app's own repository); `report()` adds Markdown, similar functions / near-miss clones
  (`--similarity --max-gap-lines 3 --kind ast,gap`) and complexity, keeping `jscpd-report.json`
  unchanged; `compare()` wraps `jscpd --compare` and fails loudly without the embedding model.
- `harness/scripts/run-stage-gate.py`: `--jscpd-gate` (base = app commit of the scope's Verify
  Baseline receipt, or `--jscpd-base REF`; neither → fail).
- Instructions (approved by the user, 2026-12-12): `.agents/skills/code-quality-fix/SKILL.md`
  (duplication gate bullet), `.agents/workflows/standard-change.md` (completion checklist item 2),
  `.agents/workflows/android-to-ios-migration.md` (Stage 1 function comparison).
- Docs: `harness/tools/harness-tools.md#jscpd`, `README.md`, `harness/tools/registry.yaml`.
- Regression tests: `harness/scripts/tests/optional-tools-contract-test.py` — the gate passes old
  clones and import-only blocks and fails on an added code clone; a missing base commit fails;
  `--jscpd-gate` without a Verify Baseline receipt fails and otherwise uses the newest receipt's
  app commit; the report runs its three scans; compare fails loudly and names
  `--semantic-download`.

## Verification

- `python3 harness/scripts/tests/optional-tools-contract-test.py` — 6 tests OK.
- Real runs: `duplication.py --platform android --new-since HEAD` → exit 1 with 5 renamed clones in
  uncommitted Android edits; `duplication.py --platform ios` → exit 0, three reports written;
  `duplication.py --compare` → exit 2, "model … is not downloaded yet".
- Full `harness/scripts/tests/` run: all pass except `instruction-budget` (the 25,000 limit lives
  on `harness/lighter-evaluation`) and the known Android-build fixture in `run-platform-gate-tests.sh`.
- `duplication.py --compare` with the CodeRankEmbed model: exit 0 in 15 s; wrote
  `.scratch/jscpd/compare/jscpd-compare.json` and `.md`. Android 75/173 functions and iOS 76/169
  have a counterpart; logic layers pair well (FoldersViewModel 14/15, TreeSearch 3/3), Compose and
  SwiftUI view functions pair poorly because the two UI frameworks split views differently.

## Remaining risk

- The gate is a workflow step: the hook's automatic Code Quality Fix receipt does not run jscpd.
