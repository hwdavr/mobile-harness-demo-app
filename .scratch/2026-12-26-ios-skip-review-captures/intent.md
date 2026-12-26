# ios-skip-review-captures — Leave the review capture tests out of a UI run

**Mode**: fast
**Kind**: test-only
**Platforms**: ios
**Status**: Requested by user — 2026-12-26
**Input**: "yes, make the three changes and commit them. For Android the screenshots test are excluded also. I put one parameter in the command to skip them, can do the same for ios?"

## Intent

`TEST_RUNNER_SKIP_REVIEW_CAPTURES=1` before `xcodebuild` leaves out every `*ReviewCaptureTests` class. Without it they
run. A skipped capture is not evidence for its state.

`testAddOpensThePanelAndATileChangesTheLine` checks behavior and takes no picture, so it moves unchanged from
`EditorBlocksReviewCaptureTests` to `EditorBlocksJourneyTests` and is never left out.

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
| Skip on | The four capture classes and `EditorBlocksJourneyTests` with the setting | UI |
| Skip off | The same classes without the setting | UI |
| Keyboard evidence | The IME boundary check on the tagged keyboard tests, before and after | Source |

## Result

2026-12-26, iPhone 16e simulators.

- With the setting: 25 tests, 7 passed, 18 skipped, 0 failed, in 57 s.
- Without it: 25 tests, 25 passed, on two newly created simulators.
- An earlier run on clones of the existing simulator failed 10 keyboard tests (9 captures and
  `testTypedLinesAndTheToolbarStayInViewWithTheKeyboard`) because the software keyboard did not appear. The cause was
  not established; the same tests pass on the new simulators.
- The IME boundary check passes for all 17 test and transition pairs, before and after.
- SwiftLint has no warning in the changed files; `check-full-source-rules.sh` and `check-test-assertions-quality.sh` exit 0.
- Not run: the full UI suite and the unit suite; no app source changed.
