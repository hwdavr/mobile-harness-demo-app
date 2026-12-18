# sample-tabs — Sample tab experience

**Author**: User
**Status**: Archived — 2026-11-30
**Input**: "Use [$harness-router](/Users/hwdavr/Projects/2026_NotesTakingApp/mobile-harness-engineering/.agents/skills/harness-router/SKILL.md) to create a dummy UI for the home tab, folder tab and setting tab first."

## Problem

Both app entry points currently show only a Notes placeholder, so the three primary destinations cannot be explored.

## Proposed Outcome

- Open a temporary sample experience on launch on Android and iOS, with Home, Folders and Settings tabs.
- Each tab displays static sample content; selecting a tab shows its corresponding screen. Other actions are inactive.

**Success criteria**

- **SC-001**: On each platform, launch opens the sample Home screen and all three tabs can be selected.
- **SC-002**: Each selection shows distinct sample content and the selected tab is identifiable.
- **SC-003**: Sample content matches the existing design; secondary actions do not perform operations.

## Affected Users and Systems

- **Users**: People previewing the initial app experience.
- **Systems**: Android and iOS launch, primary navigation and the three tab screens.

| Capability | Delta file | Change |
|---|---|---|
| `sample-tabs` | `specs/sample-tabs.md` | ADDED FR-001, FR-002 |

## Constraints

- Follow the shared design system and accessibility requirements.
- This temporary experience does not assert that documented note, folder, account or settings functions work. It must coexist with planned onboarding and be replaced as real functionality is delivered.

**Out of scope**

- Authentication, live data, persistence, network, note and folder operations, settings changes, and secondary actions.

**Assumptions**

| # | Assumption | Risk if wrong |
|---|---|---|
| A1 | The named existing tab frames are the visual references. | Any unresolved differences require design clarification. |

- Visual design follows the existing three tab frames in `UX/NotesApp.fig`; no invented redesign.

## Open Questions

None.

## Clarifications

### Session 2026-11-30

- Q: Which platform? → A: Android and iOS (sample-tabs.md#FR-001).
- Q: What should dummy UI include? → A: Tab navigation with static sample content; other actions inactive (sample-tabs.md#FR-001, FR-002).
- Q: Where should the sample tabs appear while onboarding and sign-in are still being built? → A: Open them directly when the app launches for now (sample-tabs.md#FR-001).

## Review Checklist

- [x] No open questions remain here, in `design.md`, or in `specs/`.
- [x] The capability table matches the files in `specs/`.
- [x] Success criteria are measurable and technology-agnostic.
- [x] Scope and assumptions are explicit; no implementation details.
