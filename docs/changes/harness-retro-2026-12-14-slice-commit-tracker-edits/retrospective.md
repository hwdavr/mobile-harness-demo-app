# Harness Retrospective — Shared Tracker Edits and Slice Commits

**Date**: 2026-12-14

## Incident

The completion hook reported that completed `home-folders-search` and `jscpd-refactor` slices had changes after their recorded common-repository commits. The worktree change in `docs/product/product.md` only added and advanced the `note-editor` row inside `HARNESS_TRACKER_START` / `HARNESS_TRACKER_END`.

After that false positive was fixed, the hook still reported:

> `common/harness/scripts/check-ui-contract.py has changes after its recorded commit`

That path has a separate pre-existing worktree edit in the `jscpd-refactor` manifest. It was preserved and is routed outside this repair.

## Classification and Root Cause

**Classification**: `HARNESS_ENVIRONMENT`

`harness/scripts/lib/slice_commits.py` checked only whether any committed path was dirty. Because the shared product index is in older slice manifests, a legitimate uncommitted lifecycle tracker update made those completed slices appear modified.

## Invariant

A tracker-only edit inside the unique `HARNESS_TRACKER_START` / `HARNESS_TRACKER_END` block of `docs/product/product.md` does not invalidate a common slice commit; any edit outside that block, a missing or duplicated marker, or a dirty path elsewhere still fails validation.

## Harness Change

- `harness/scripts/lib/slice_commits.py` now compares the current product index with `HEAD` and allows the dirty path only when the text before and after the unique tracker block is identical.
- `harness/scripts/tests/slice-commit-contract-test.py` covers both accepted tracker edits and rejected changes outside the tracker block.
- No application source or product requirements changed.

## Verification

- `python3 harness/scripts/tests/slice-commit-contract-test.py` — exit 0; one contract test passed.
- `python3 -m py_compile harness/scripts/lib/slice_commits.py harness/scripts/tests/slice-commit-contract-test.py` — exit 0.
- `git diff --check` — exit 0.
- `python3 harness/scripts/claude_hooks.py stop --agent codex` — the original `product.md` failures cleared; the hook still reports the pre-existing `check-ui-contract.py` edit in `jscpd-refactor`.

## Routed Item and Remaining Risk

The `jscpd-refactor` commit manifest includes `harness/scripts/check-ui-contract.py`, which has an unrelated uncommitted edit. The completion hook correctly blocks while that recorded path is dirty. Resolve that work through its own approved change and recorded commit; this retrospective does not rewrite its manifest or alter the file.

App builds and device tests were not relevant because this repair changes only common harness validation and its contract test.
