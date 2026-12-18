# Harness Retrospective — Track each workspace's review record, not its raw output

## Incident

- **Trigger**: user question (2026-12-18) on which `.scratch/` files to commit for review.
- **Observed evidence**:
  - `.gitignore` ignored all of `.scratch/`.
  - `standard-change.md` called the workspace "(not versioned)".
  - Rule `PRODUCT-DOCS` said "Keep `.scratch/` version controlled".
  - Agents therefore force-added files inconsistently. 245 files were tracked across five
    workspaces, including 40 raw logs and 38 JUnit XML files in `jscpd-refactor`. Other workspaces
    tracked only part of their record: `note-editor` had `tasks.md` and `summary.md` but no
    `implementation-plan.md`.
- **Effect**: `run-evals-contract-test.sh` failed with "tracker row 'note-editor' has no
  implementation-plan.md '## Slices'". The workspace folder existed in the eval worktree, so
  `run-evals.py` skipped copying the local files into it.

## Classification

`WORKFLOW_GAP`. Two instruction files contradicted each other about versioning, and no mechanical
rule said which workspace files belong in git.

## Invariant

Git tracks each dated workspace's review record and nothing else: contracts, plans, summaries,
reviews, approvals, stage receipts, slice commits and design layouts are committable without
force-adding, and raw output, captures, tool caches and loose `.scratch/` files stay ignored.

## Harness change

| Area | Change |
|---|---|
| `.gitignore` | Allowlist for `.scratch/<YYYY-MM-DD>-*/`. It tracks root `*.md`, `ui_verification*.json`, legacy `feature_list.json` and `acceptance-evidence-*.json`, `specs/*.md`, `design/*.md`, `design/*.layout.json`, `evidence/*.md`, `evidence/jscpd-exceptions*.json`, `evidence/stage-receipts.jsonl` and `evidence/commits/*.json`. Everything else stays ignored. |
| Rule `PRODUCT-DOCS` | `.agents/rules/product-documentation.md`: commit the review record only, never force-add, and record anything else a reviewer needs in `summary.md` or an `evidence/*.md` note. |
| Workflow | `.agents/workflows/standard-change.md`: the workspace's review record is committed (was "not versioned"). |
| `run-evals.py` | Copies each tracked workspace over the partial checkout (`dirs_exist_ok`) instead of skipping existing folders. |
| Regression | New `harness/scripts/tests/scratch-record-allowlist-contract-test.sh`. Run against the old `.gitignore`, it fails on `evidence/jscpd-exceptions-ios.json` and `.scratch/.gitkeep`. |
| Repository | 348 record files added across the dated workspaces (about 11 MB, 8.5 MB of it design layouts, which `check-ui-contract.py` reads). 78 raw files untracked (`jscpd-refactor`: 40 `*.log`, 38 JUnit `*.xml`); they remain on disk. Already-tracked PNG captures and `.txt` hash records stay tracked. |

## Verification

All exited 0 on 2026-12-18:

- `bash harness/scripts/tests/scratch-record-allowlist-contract-test.sh`. Against the old
  `.gitignore` it fails with two `review record is ignored` lines.
- `bash harness/scripts/tests/run-evals-contract-test.sh`. This failed before the change, on the
  `note-editor` row.
- `instruction-budget`, `instruction-change-approval`, `description-routing` and
  `feature-lifecycle` contract tests; `product-docs`, `optional-tools` and `slice-commit` (Python).
- `bash harness/scripts/check-feature-lifecycle.sh`: tracker valid, 15 features.

`git diff --check` reports trailing whitespace only inside pre-existing workspace records, for
example Markdown hard breaks in `code_review.md` and `UI_contract.md`. They were committed unchanged
so that recorded hashes stay valid.

## Routed items (outside this change)

- `claude-hooks-contract-test.sh` fails because `.claude/settings.json` no longer denies `git push`
  (user commits `a8a6871`, `9275a57`). This is a user decision, so it was left unchanged.
- `api-contract-contract-test.py` fixtures expect 9 client calls; the apps now make 10 (note-editor
  US-2). Fixture update belongs to the next app-contract change.
- `journey-registry-contract-test.sh` (Android) needs a built APK in this environment.

## Remaining risk

- A reviewer's checkout lacks raw logs and captures. `summary.md` must carry the command, exit code
  and counts (rule `RETENTION`), and a visual review needs the local captures or a PNG committed on
  purpose (`git add -f` only with that reason recorded).
