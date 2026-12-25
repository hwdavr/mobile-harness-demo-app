# ios-faster-waits-everywhere — Use the faster wait in the remaining UI tests

**Mode**: fast
**Kind**: test-only
**Platforms**: ios
**Status**: Requested by user — 2026-12-25
**Input**: "switch the rest of the UI tests to the faster wait"; "Disable Reduce Motion tests temporary"

## Intent

Replace `waitForExistence(timeout:)` with `appears(within:)` in the remaining UI tests. These keep the old wait: keyboard
waits (the IME evidence check needs a standard wait, and tests act on the keyboard as it moves), checks that something does
not appear, waits whose result is unused, the animation tests and the capture tests.

Temporarily, the three tests that need Reduce Motion skip when the simulator has it off. They still run when it is on. A
skipped test is not evidence for AC-085, AC-090, AC-091, AC-096 or AC-105 of note-editor.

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
| Stability | The full UI suite on three simulator clones | UI |
| Speed | Test times against the previous full run on the same setup | UI |
| Reduce Motion | The three tests with the setting off and on | UI |
| Keyboard evidence | The IME boundary check on the tagged keyboard tests, before and after | Source |

## Result

2026-12-25, iPhone 16e simulators.

- 438 waits changed in 49 files; 98 lines kept the old wait.
- Full UI suite: 317 tests, 314 passed, 0 failed, 3 skipped (the Reduce Motion tests), in 13 min 34 s.
- 288 tests could be matched by name with the previous full run: 2884 s before, 1858 s after. One run each.
- Reduce Motion tests: 3 skipped with the setting off, 3 passed with it on.
- The IME boundary check gives the same result for all 17 test and transition pairs before and after: 15 pass, 2 fail.
- `check-full-source-rules.sh` and `check-test-assertions-quality.sh` exit 0.
- Not run: the unit suite; no app or unit test source changed.
