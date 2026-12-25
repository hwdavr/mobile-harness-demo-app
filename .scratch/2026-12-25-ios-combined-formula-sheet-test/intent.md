# ios-combined-formula-sheet-test — Check the formula sheet in one app launch

**Mode**: fast
**Kind**: test-only
**Platforms**: ios
**Status**: Requested by user — 2026-12-25
**Input**: "yes, try combining the six formula sheet tests"

## Intent

Six tests in `EditorFormulaReviewStructureTests` launched the app with the same note to open the same sheet. Replace them
with `testFormulaInsertionSheet`, which runs their checks as six named steps in one launch. The branch starts from
`test/faster-ui-waits`.

## Entry Check

- [x] Layers: test sources only; no production code
- [x] No new screen or route, no deep link, start-destination, auth-gating, or back-stack change, DTO/API, permission, platform service, new dependency or SDK, major version bump, or new analytics event; the change is undone by reverting its commit
- [x] UI: not applicable
- [x] The kind's scenario rule holds
- [x] Bug fixes: not applicable

## Acceptance Criteria

None — test-only

## Verification

| AC / Rule | What is checked | Level |
|---|---|---|
| Speed | Old tests and the combined test, alternating on two simulators, four runs each | UI |
| Failures | One step broken on purpose in a throwaway copy | UI |
| Traceability | Tags before and after | Static |

## Result

2026-12-25, two iPhone 16e simulators.

- Median 76.9 s for the six tests, 48.3 s combined: 28.6 s saved, 5.7 s per launch removed. All 4 runs of each passed.
- The broken step failed the test at its own line, under its step name. The three steps after it did not run.
- The file has the same 26 distinct tags as before.
- `check-full-source-rules.sh`, `check-test-assertions-quality.sh` and SwiftLint on the file exit 0.
- Not run: the other tests of the class, and the full UI suite.
