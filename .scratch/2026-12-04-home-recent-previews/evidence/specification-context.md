# Specify context and rule triggers

Feature Delivery is selected because both Android and iOS change, and the UI changes to real account data. The user excludes additional Home actions. Existing signed-in Home shows a static folder strip and title-only account notes; `.scratch/2026-11-30-onboarding-authentication/UI_contract.md` records the approved baseline. The existing onboarding change is still `To be reviewed`, so its unarchived `specs/note-management.md#FR-008` is a dependency, not delivered living behavior. Its title-only restriction will need reconciliation before this change is archived.

The stage reads both platform indexes and resolved ARCH, TEST, SUI, PRODUCT-DOCS and RUNTIME-EVIDENCE rules, the rule applicability template and the affected Home, note management, folder and sample tab requirements. No Skill tool is exposed; the complete `feature-specification/SKILL.md` was read directly. Ten triggers are reconciled provisionally below; the implementation plan is canonical and must confirm them against the approved scope.

| Rule | Preliminary decision | Basis |
|---|---|---|
| ARCH | Required | Account data crosses application layers on both platforms. |
| IMPL | Required | Real account data and state handling replace illustrative data. |
| TEST | Required | Both platforms need coverage of behavior and failures. |
| SUI | Required | Home presentation and state inventory change. |
| L10N | Required | New or modified visible state and accessibility copy. |
| NAV | Not applicable — no route, destination, tab or back-stack changes specified. | Existing tab selection remains. |
| API | Pending — inspect the approved data contract during planning. | Existing item contract exposes fields, but any endpoint/schema changes are not decided. |
| OBS | Required | Authenticated asynchronous data loads and errors. |
| ANL | Not applicable — analytics: none. | No requested analytics event. |
| SEC | Required | Account-scoped authenticated data and session boundaries. |

Runtime UI evidence and conformance review are required for both platforms; no runtime evidence has been collected at this planning stage.
