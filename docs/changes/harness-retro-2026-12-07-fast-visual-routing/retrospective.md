# Fast routing for visible behavior

The Home note-options change entered Fast as a bounded behavior change. Its [intent](../../../.scratch/2026-12-07-home-note-options/intent.md) cited the design system, and the scope gate passed against the app starting commits. The existing reference showed enabled actions and “Remove from Favorites,” while the agreed state showed disabled actions and “Add to Favorites.” That difference left visual conformance open after implementation.

**Classification**: `WORKFLOW_GAP`. The Fast intent template already said behavior needed no new frame, but the router and entry checklist did not explicitly connect that limit to coverage of each visible state.

Before approving Fast `behavior`, record a reference for every affected visible state and check it against the agreed behavior. Route to Standard when a new or revised frame is needed. The [router](../../../.agents/skills/harness-router/SKILL.md#choose-the-mode) owns the decision and the [Fast workflow](../../../.agents/workflows/quick-change.md#entry-check) checks that it is recorded before approval.

For the note-options case, the existing enabled state cannot serve as the approved reference for the agreed disabled state. An otherwise equivalent change with an existing approved reference can still enter Fast if the other entry conditions hold.

The Android and iOS quick-change contract suites and the agent routing contract check passed. The gate validates the declared design source. Checking whether the reference actually covers the agreed state remains a review step. This retrospective changes harness instructions only. The feature's outstanding visual review remains in its own workspace.
