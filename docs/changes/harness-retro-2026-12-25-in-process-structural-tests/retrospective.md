# Harness retrospective — layout tests without launching the app

- **Incident**: the iOS UI tests are slow and flaky, and the instructions required XCUITest for every runtime layout check.
- **Classification**: `WORKFLOW_GAP`. No instruction allowed an in-process layout test.
- **Invariant**: a state may use an in-process hosted structural test only when it needs no keyboard, typing, gesture or
  navigation and the test draws the same view the app shows in that state; otherwise it uses XCUITest.
- **Change** (approved by the user, 2026-12-25), in `harness-core`: `platforms/ios/.agents/skills/ui-verification/SKILL.md`
  section 3 and `platforms/ios/.agents/rules/testing-runtime-evidence.md`, Runtime Selection and Execution.
- **Evidence**: the pilot in `.scratch/2026-12-25-ios-in-process-layout-pilot/intent.md`.
- **Enforcement**: instruction only. No gate checks that a hosted test draws the view the app shows.
- **Verification**: 11 harness contract tests, run with and without the change, gave the same results: 9 pass. The other two
  fail either way: `description-routing` (`design-to-ui` description over 200 characters) and `instruction-budget` (iOS L1
  instructions 25471 bytes, limit 25000).
- **Remaining risk**: a hosted test or a preview can draw a different view from the app. The pilot found one: opening a saved
  note shows the loading view in `MainTabView`, while the skeleton previews and hosted tests draw the one in `EditorScreen`.
