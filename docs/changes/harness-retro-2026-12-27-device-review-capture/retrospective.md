# Harness retrospective — device review captures

## Incident
`check-visual-evidence-contract.sh --platform android` rejected six states of `note-editor-code-blocks` US-4
(`folders-search-keyboard`, `folders-add-name-keyboard`, `item-rename-keyboard`, `item-rename-sheet`,
`item-description-keyboard`, `item-description-sheet`): "review capture ... renders no production screen".
Each capture launches `MainActivity` on an emulator and screenshots the whole screen.

## Classification
`HARNESS_ENVIRONMENT`. The Android screen-frame rule only recognized a test that calls a `*Screen` function.

## Invariant
A screen-frame capture draws a shipped screen: either test code calls a production screen, or an on-device test
launches an activity from the main manifest, keeps its content, and screenshots the whole screen.

## Change
`harness-core` branch `fix/device-review-capture` (commit `a9b8e6e`): `platforms/android/harness/platform_adapter.py`,
with four cases in `ui-screen-frame-capture-contract-test.py` (launched app passes; test activity, replaced content and
a single-node capture are rejected). Approved by the user on 2026-12-27. The same hunks are also applied to the
checked-out `harness-core` working tree so this change's gates use them. Not pushed.

## Verification
`python3 harness/scripts/tests/platform/android/ui-screen-frame-capture-contract-test.py`: 15 tests, OK.

## Second change: a dimmed screenshot satisfies the scrim rule
The same rule still rejected `formula-insert-keyboard` and `formula-edit-existing`: it looked for the word "scrim" in
the capture source, while their approved captures already show the dimming the app draws itself.

Invariant: a state whose design dims the screen passes when its capture is dimmed the same way. Commit `b4b52fa` on the
same branch: the adapter compares the top-left corner of the capture with the design's (grey 64 to 204, within 12), and
`check-ui-contract.py` passes it both images. Four more cases; the contract test ran 19 tests, OK. Approved by the user
on 2026-12-27. Also applied to the checked-out `harness-core`. Not pushed.
