# onboarding-authentication — Onboarding and Authentication

**Author**: Requesting user
**Status**: Archived — 2026-12-06
**Input**: "Use [$harness-router](/Users/hwdavr/Projects/2026_NotesTakingApp/mobile-harness-engineering/.agents/skills/harness-router/SKILL.md) to implement the onboarding and authentication features for both android and ios app"

## Problem

Both apps open directly to the temporary Home, Folders, and Settings tabs. Signed-out users have no onboarding or account entry, and returning users cannot securely resume an existing session.

## Proposed Outcome

- Welcome signed-out users and open the existing three-tab experience with Home selected after account creation or sign-in.
- Restore a saved session on reopen or replacement install, and let signed-in users return to onboarding by signing out from the Account section of the Settings tab.
- Show the current account’s name and email in Settings when available. Keep the identity row visible during sign-out.
- Load a read-only list of note titles in Home from the existing Notes service. Recover that request when the session can be renewed and require sign-in when the session can no longer be recovered.
- Keep the existing Home, Folders, and Settings navigation. The Folders tab and unrelated Settings controls remain illustrative.

**Success criteria**

- **SC-001** Both platforms show onboarding on a signed-out launch. Either account action opens the same hosted flow. Success opens Home in the existing tab shell, cancellation returns to the ready state, and failure lets the user retry.
- **SC-002** Closing, reopening, or updating either app preserves a recoverable session. Completed sign-out clears the session and later launches return to onboarding.
- **SC-003** An unauthorized request retries at most once after renewal. Concurrent requests share renewal, temporary errors preserve the current session, and definitive rejection requires sign-in without affecting a newer session.
- **SC-004** Signed-in users on either platform can see their note titles on Home, an empty state when no notes exist, or a retry action when a temporary error prevents loading.
- **SC-005** Signed-in users can select Home, Folders, and Settings and return to Home without changing the session. Completed sign-out removes all three tabs from the active navigation.
- **SC-006** Settings shows the current Auth0 profile’s available name and email, uses a generic signed-in status when both are unavailable, and keeps that profile visible while sign-out is pending. An earlier account’s details never appear under a later session.

## Affected Users and Systems

- **Users** People opening Notes for the first time, returning signed-in users, and users signing out or reauthenticating.
- **Systems** Android and iOS onboarding, the Home/Folders/Settings tab shell, the protected Home list, Settings sign-out, hosted Auth0 sign-in, and authenticated sessions.

| Capability | Delta file | Change |
|---|---|---|
| Onboarding | [onboarding.md](specs/onboarding.md) | Modified FR-001 through FR-004 |
| Authentication | [authentication.md](specs/authentication.md) | Modified FR-001 through FR-007 and added FR-008 |
| App navigation and settings | [app-navigation-and-settings.md](specs/app-navigation-and-settings.md) | Modified FR-002 and FR-003 |
| Note management | [note-management.md](specs/note-management.md) | Added FR-008 |
| Sample tabs | [sample-tabs.md](specs/sample-tabs.md) | Modified FR-001 and FR-002 |
| Settings tab | [settings-tab.md](specs/settings-tab.md) | Modified FR-001 and FR-002 |

## Constraints

- Apply the shared design system and stable accessibility identifiers across both platforms.
- Keep session credentials private and out of user-facing errors and diagnostics.
- Keep account name and email private to the current signed-in Settings account row and out of diagnostics. Clear the display data when its session ends.
- Verify the shipped app entry, browser handoff and return, secure storage, and authenticated request recovery on both platforms. Live tenant and replacement-install claims require corresponding evidence.
- Establish the release Notes API base URL and valid Android and iOS Auth0 configuration and test accounts during planning and live verification.

**Out of scope**

- Notes creation, editing, opening note bodies, search, offline caching, and synchronization.
- Real folder data and operations, editing the account profile, and other Settings operations.
- New product API endpoints, identity-provider migration, guest mode, and a custom registration screen.

**Assumptions**

| # | Assumption | Risk if wrong |
|---|---|---|
| A1 | The documented Auth0 tenant supports the same account flow for both onboarding actions. | Live verification depends on valid tenant settings and a test account. |
| A2 | The first slice gates the tabs and removes the illustrative Home note content. The second slice supplies the read-only Home list. | The first slice is usable for account entry, tab navigation, and sign-out before the live list ships. |
| A3 | Compatibility covers replacement installs supported by the session identity and credential store on each platform. | Recovery from an older credential format requires source evidence of a matching predecessor. |
| A4 | If Auth0 provides just one usable identity field, it is the row’s only value. When both fields are missing or blank, the row says “Signed in”. | Users with incomplete provider profiles still see a truthful account state. |

## Open Questions

None.

## Clarifications

### Session 2026-11-30

- Q: Should this release load note titles on the existing Notes screen so the app exercises authenticated request recovery, or keep the current Notes surface and defer request recovery until the first protected product feature? → A: “Include a read-only Notes load (Recommended). Use the existing Notes API so both apps can exercise session recovery through normal use.” Updated `note-management.md#FR-008` and the recovery story.

### Session 2026-12-01

- Q: The apps now open a sample Home, Folders, and Settings tab experience. How should onboarding and authentication connect to it? → A: “Keep the tabs (Recommended).” Updated the signed-in entry and tab behavior in `sample-tabs.md#FR-001`, `sample-tabs.md#FR-002`, `onboarding.md#FR-003`, `authentication.md#FR-001`, `authentication.md#FR-002`, `app-navigation-and-settings.md#FR-003`, `settings-tab.md#FR-002`, and `note-management.md#FR-008`.
- During design review, the user requested revisions to Authentication / Settings — Signing out and asked for the signed-in name and email in the Account row. Updated `authentication.md#FR-008`, `app-navigation-and-settings.md#FR-002`, `settings-tab.md#FR-001` and FR-002, and `sample-tabs.md#FR-002`.

## Review Checklist

- [x] No open questions remain in the intent, design, or deltas.
- [x] The capability table matches the delta files.
- [x] Both platforms have observable success criteria.
- [x] Scope and assumptions are explicit.
