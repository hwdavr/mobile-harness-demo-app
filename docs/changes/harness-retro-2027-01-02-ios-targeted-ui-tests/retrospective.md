# Harness retro: a targeted iOS UI run became the whole scheme

**Date**: 2027-01-02. **Stage**: web-bookmarks US-2, Build (visual conformance). **Classification**: `WORKFLOW_GAP`.

## Incident

A builder meant to run 8 keyboard tests and built the filter list with `$(=cat file)`, which zsh rejects
(`(eval):5: command not found: =cat`). The list came out empty, so `xcodebuild test` ran the whole scheme on a
temporary simulator without the approval `ios/AGENTS.md` requires. `2>/dev/null` hid the error, and the ad-hoc
wrapper exited 0, so the `||` retry never ran. Result bundle:
`.scratch/2027-01-01-web-bookmarks/evidence/test-results/ios/us-2-ime.xcresult` (404 UI tests, 11 failed).

## Root cause

The approval rule was prose only, and no script existed for a targeted run, so agents assembled their own
`xcodebuild` commands.

## Invariant

A targeted UI test run that names no test never starts, and one whose selector ran nothing does not pass.

## Change

- `harness-core` branch `fix/ios-targeted-ui-tests`: `platforms/ios/harness/scripts/run-ios-ui-tests.sh` and
  `tests/run-ios-ui-tests-contract-test.sh`.
- `ios/AGENTS.md`: selected UI tests run through that script.
- Android: `run-android-instrumented-tests.sh` already refused an empty class list; it now also fails when a
  `--class` selector ran nothing (contract test extended). `android/AGENTS.md` requires it, and its command
  example no longer passes `--all`.

## Verification

| Command | Result |
|---|---|
| `bash -n run-ios-ui-tests.sh` | exit 0 |
| `bash tests/run-ios-ui-tests-contract-test.sh` | PASS (fake `xcodebuild`) |
| `bash harness/scripts/run-ios-ui-tests.sh --udid FCD67129-… --test BookmarkJourneyTests/testATapOpensSafariAtTheSavedAddressAndTheNoteIsStillThere` | PASS, 1 test ran |
| `bash tests/android-instrumented-runner-contract-test.sh` | PASS (fake `adb` and Gradle; not run on an emulator) |

No app source changed by this repair, so app build, unit, lint and coverage gates were not run.

## Remaining risk and out of scope

- Nothing blocks a hand-built `xcodebuild test`; the script is required by instruction, not enforced.
- Journey selection is unchanged.

## Follow-up the same day: blocked captures and other blockers

Approved by the user in chat ("make all four changes").

| Problem | Change |
|---|---|
| iOS captures blocked: nobody was told to build review previews, and the tester cannot edit app source | Visual step of `sliced-lane-generator.md` gives tags, previews and capture tests to the implementer |
| `check-ui-contract.py` searched code for a display name such as "Sheet cancel button" | It also accepts the PascalCase symbol, and a call through a function or view whose body calls it (one level). This loosens the gate: the declaration scan is textual |
| Auto mode refused each subagent launch because `pre-agent` rewrote the call | `pre-agent` replaced by a `SubagentStart` instruction plus `claude_hooks.py role-rules`. Rules are now read by the subagent, not guaranteed in its brief (hook context is capped at 10,000 characters) |
| Tester on Haiku ran out of context on 15 states | `.claude/agents/tester.md` uses Sonnet for every tester run |

Contract tests for the Claude and Codex hooks, the component check and both platforms' UI contract pass. The new
`SubagentStart` hook has not been observed in a live launch.

## Further fixes from the US-2 exit gates

- `check-platform-evidence.sh` searched only the test file for the real-platform signal, so a UI test that gets `XCUIApplication` from its base class failed. It now also reads superclasses declared in the same folder. An unrelated file beside the test still does not count (`platform-evidence-contract-test.sh`, both platforms pass).
- The iOS evidence matcher accepted only `xcodebuild ... -only-testing`, not the targeted runner this change added. It now accepts `run-ios-ui-tests.sh --test <Class[/method]>` for UI test files only (`evidence-command-contract-test.py`, 5 tests pass).
- Not fixed: on the last slice, `update-slice-state.py` sets `To be reviewed` before the `Update State` receipt exists, and the lifecycle check that records the receipt rejects that status. Worked around by setting the row back to `In Progress` while recording.
