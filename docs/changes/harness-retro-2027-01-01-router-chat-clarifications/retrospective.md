# Harness retrospective · Clarification in chat

The request to implement the next feature reached feature selection with zero features in progress and no queued implementation. The router sent a pop-up with short choices for Web bookmarks, charts, and Mermaid review. The user asked to receive detailed questions directly in chat and approved the two-file harness repair.

**Classification** `WORKFLOW_GAP`. `.agents/skills/harness-router/SKILL.md` told the agent to ask which target the user meant, but that instruction did not reference the shared clarification protocol. The protocol also left the response channel unspecified and limited the explanation to one line.

**Invariant** Every feature-selection and requirements clarification round appears as numbered questions directly in chat. Each question explains the known facts, the decision, why it matters, the effect of the viable options, and the reason for the recommendation.

The `fix/router-chat-clarifications` branch of `harness-core` updates `.agents/skills/harness-router/SKILL.md` and extends `harness/scripts/tests/description-routing-contract-test.sh` in commit `dbfb82e`. Standard delivery, feature specification, and product exploration already reference the router protocol. The test checks the written instruction. Actual question presentation is observable in the conversation.

## Verification

- With the new assertions and original skill, `bash harness/scripts/tests/description-routing-contract-test.sh` exited 1 at `feature-selection question using the`.
- With the updated skill, `bash -n harness/scripts/tests/description-routing-contract-test.sh`, the routing contract test, and `git diff --check` exited 0. The contract test checked 42 descriptions. The isolated branch used the consumer Android checkout for the test's existing Android skill assertion.
- `bash harness/scripts/check-feature-lifecycle.sh` exited 0 with 24 tracked features and zero in progress. App build and runtime gates were outside scope because the patch changes clarification instructions and their text contract.

## Handoff

The GitHub integration returned HTTP 403 when creating the tree. The local push was rejected by the harness rule that reserves branch pushes for the user. The PR is pending publication of the local commit.

The user selected Web bookmarks for Android and iOS. That feature follows its product delivery workflow separately from this retrospective.
