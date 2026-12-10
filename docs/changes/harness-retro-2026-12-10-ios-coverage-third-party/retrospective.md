# Harness retrospective — iOS coverage counted third-party packages

## Incident
- Trigger: coverage verification of `sheet-actions`, running the documented command
  `bash harness/scripts/check-coverage.sh <xcresult>` from `ios/`.
- Evidence: `Overall project-owned non-UI line coverage: 20.12% (1770/8799)` and FAIL; 6,895 of those lines were
  the `Auth0` Swift package. Project code was 92.96% (1770/1904).

## Classification and root cause
`HARNESS_ENVIRONMENT`. The script excluded third-party targets only when a caller named them. The workflow gate
passed `Auth0` from `harness/platform_adapter.py`, but the documented command did not, so the two gave different
results.

## Invariant
The coverage figure counts only this repository's sources, with no per-run option.

## Harness change
- `ios/harness/scripts/check-coverage.sh`: files under `SourcePackages/checkouts` are excluded by default and their
  targets are listed in the output. Packages kept inside the repository stay measured.
- `ios/harness/scripts/tests/coverage-contract-test.sh`: package excluded without options (also from a `Views/`
  folder), `--exclude-target-if-present` still accepted, an in-repository package still counted.

## Verification
- Contract test: fails before the fix (exit 1), passes after (exit 0).
- Real result bundle, no options: 92.96% (1770/1904), `Auth0` listed as excluded, PASS.
- `bash -n` and `git diff --check`: clean. No app source changed.

## Routed items and remaining risk
- `harness/platform_adapter.py` still names `Auth0`; it is now redundant but harmless.
- A third-party library added by other means than Swift Package Manager (copied sources, CocoaPods) would be counted.
- Android needs no change: Kover reports only the project's own classes.
