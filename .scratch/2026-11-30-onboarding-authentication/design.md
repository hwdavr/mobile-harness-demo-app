# onboarding-authentication — Design

**Lane**: sliced

## User Scenarios

### US-1 — Enter the existing tabs and manage a saved session (Priority: P1)

A signed-out user sees the onboarding introduction, then creates an account or logs in through the hosted flow. The app selects Home in the existing tab shell. The user can reopen the app without signing in again, select Folders or Settings, see their available name and email, and sign out from Settings.

**Why this priority**: This gives users a complete account entry, return, and exit journey on both platforms.

**Independent Test**: Launch signed out, exercise both entry points and cancellation or error, then complete sign-in. Select Folders and Settings and return to Home. Verify complete and incomplete account profiles and restoration after reopening. Sign out from Settings and open a different account to verify the previous account details are gone.

**Requirements**: onboarding.md#FR-001, onboarding.md#FR-002, onboarding.md#FR-003, onboarding.md#FR-004, authentication.md#FR-001, authentication.md#FR-002, authentication.md#FR-004, authentication.md#FR-005, authentication.md#FR-008, app-navigation-and-settings.md#FR-002, app-navigation-and-settings.md#FR-003, sample-tabs.md#FR-001, sample-tabs.md#FR-002, settings-tab.md#FR-001, settings-tab.md#FR-002.

### US-2 — Load note titles and recover a rejected request (Priority: P2)

A signed-in user can read note titles from the existing Notes service on Home. Titles for the current session remain available when returning from another tab. If the load is rejected and the session can be renewed, the app continues loading the list. If the session is definitively rejected, the user can sign in again. Temporary failures preserve the session and give the user a retry action.

**Why this priority**: Once the account journey ships, users with expiring sessions can recover during normal authenticated use.

**Independent Test**: Open the signed-in Home tab with controlled list responses for titles, empty results, and temporary errors, and return to Home from another tab. Exercise rejection, renewal, retry, and concurrent sign-out or account-change cases through the same protected service boundary. Assert the displayed state, request outcome, and session that remains active.

**Requirements**: authentication.md#FR-003, authentication.md#FR-006, authentication.md#FR-007, note-management.md#FR-008.

## Key Entities

- **Signed-in session** records the current identity and the credentials required to authorize and renew it.
- **Account profile** contains the active session’s available name and email for display in Settings.
- **Authentication attempt** is the pending hosted account journey that can succeed, fail, or be canceled.
- **Authenticated request** is an operation made on behalf of one signed-in session.
- **Note title** is the display name of an available note in the current account.

## User Flow and Navigation

- **Entry**: App launch resolves the saved session before showing the signed-in tabs or onboarding. A saved session opens the tabs with Home selected. Otherwise the onboarding introduction and account actions appear.
- **Account action**: Create account and Log in open the same Auth0 page. The hosted page owns account creation and entry of sign-in details.
- **Back or cancel**: Leaving the hosted page returns to onboarding with both actions available. App back cannot cross the sign-in boundary in either direction.
- **Success**: A saved new session opens Home in the signed-in tab shell. Completed sign-out from Settings replaces the signed-in root with onboarding.
- **Tab navigation**: Selecting Home, Folders, or Settings updates the selected screen. Selecting Home from Settings or Folders returns to Home in the same session. The Folders preview and unrelated Settings content retain their existing illustrative behavior.
- **Settings Account**: The row displays available current profile values. When the user starts sign-out, Settings shows pending progress while keeping that account information visible and blocking duplicate attempts.
- **Home loading**: Home loads note titles for the session and shows loading, titles, an empty list, or recoverable failure. Tab navigation preserves loaded titles for the current session.
- **Error recovery**: A failed sign-in stays on onboarding. A failed sign-out leaves Settings available with a retry action. A definitive session rejection hides all tabs and returns to onboarding with a sign-in prompt. A temporary Notes or renewal failure keeps Home available with a retry action.

## Screen States

| Screen | State ID | Requirement | Acceptance Criteria |
|---|---|---|---|
| Launch | restoring-session | authentication.md#FR-002 | AC-002 |
| Onboarding | ready | onboarding.md#FR-001, onboarding.md#FR-002, onboarding.md#FR-003, onboarding.md#FR-004, authentication.md#FR-004 | onboarding.md#AC-001, AC-002, AC-004, AC-006, AC-007; authentication.md#AC-004 |
| Onboarding | authentication-pending | onboarding.md#FR-003 | AC-008 |
| Onboarding | authentication-error | onboarding.md#FR-003 | AC-005 |
| Onboarding | session-expired | authentication.md#FR-003, authentication.md#FR-007 | AC-008, AC-009, AC-012 |
| Home | signed-in | onboarding.md#FR-003, authentication.md#FR-002, sample-tabs.md#FR-001, sample-tabs.md#FR-002 | onboarding.md#AC-003; authentication.md#AC-002; sample-tabs.md#AC-001, AC-002, AC-003, AC-008 |
| Home | loading-titles | note-management.md#FR-008 | AC-008 |
| Home | loaded-titles | note-management.md#FR-008, authentication.md#FR-003 | note-management.md#AC-009, AC-013, AC-014; authentication.md#AC-003 |
| Home | empty-titles | note-management.md#FR-008 | AC-010 |
| Home | title-load-error | note-management.md#FR-008, authentication.md#FR-007 | note-management.md#AC-011, AC-012; authentication.md#AC-011 |
| Folders | signed-in-preview | sample-tabs.md#FR-001, sample-tabs.md#FR-002 | AC-002, AC-003, AC-004, AC-005 |
| Settings | signed-in | authentication.md#FR-008, app-navigation-and-settings.md#FR-002, app-navigation-and-settings.md#FR-003, sample-tabs.md#FR-001, sample-tabs.md#FR-002, settings-tab.md#FR-001 | authentication.md#AC-013, AC-014, AC-015; app-navigation-and-settings.md#AC-002, AC-005; sample-tabs.md#AC-002, AC-004, AC-005, AC-007; settings-tab.md#AC-001 |
| Settings | signed-in-single-identity | settings-tab.md#FR-001 | AC-010, AC-011, AC-012 |
| Settings | signed-in-profile-unavailable | settings-tab.md#FR-001 | AC-002 |
| Settings | signing-out | authentication.md#FR-004, app-navigation-and-settings.md#FR-003, settings-tab.md#FR-002 | authentication.md#AC-004; app-navigation-and-settings.md#AC-003; settings-tab.md#AC-003, AC-013 |
| Settings | sign-out-error | app-navigation-and-settings.md#FR-003 | AC-006 |

The hosted Auth0 page and any keyboard it opens are controlled by the identity provider and system browser. The app's native screens have no editable input. The browser transition, cancellation, and return are runtime verification boundaries.

## Product Decisions

| Decision | Chosen | Alternatives considered | Reason |
|---|---|---|---|
| Account entry | Both onboarding actions use the same hosted Auth0 flow. | Separate native sign-up or registration-specific redirect. | Preserves the documented onboarding behavior. |
| Signed-in navigation | Retain the existing Home, Folders, and Settings tabs behind authentication. | Replace the temporary tab shell with standalone Notes and Settings screens. | The user chose to keep the tabs. |
| Sign-out entry | Use the existing Settings Account section. | Add a separate signed-in Settings screen. | Preserves the established Settings destination and tab selection. |
| Account identity | Display available Auth0 name and email for the active session and use “Signed in” when both are unavailable. | Infer identity from an account ID or reuse a previously signed-in profile. | The user requested real account details, and a fallback keeps partial profiles usable. |
| Pending sign-out | Keep the active account visible while progress is pending. Allow one sign-out attempt at a time. | Hide the account as soon as the user taps Sign out. | Shows whose sign-out is pending while the current session still owns Settings. |
| Session continuity | Both platforms restore recoverable sessions and attempt renewal after a rejected request. | Force sign-in on every launch or every rejection. | Retains the documented session behavior and extends it to iOS. |
| Request coverage | Load read-only note titles on Home from the existing Notes service. | Keep the placeholder and defer request recovery until the first protected product feature. | The user chose a production Notes load so both apps exercise recovery during normal use. |
| Incremental delivery | Account entry immediately gates the tab shell and removes illustrative Home note titles and signed-out Settings account placeholders. The next story adds the real Home list. | Display fabricated home titles during the signed-in interim. | Lets the account journey ship independently without presenting sample titles as account data. |

## Review Checklist

- [x] The first story provides a usable account journey. The second independently adds recovery during authenticated use.
- [x] Every modified requirement belongs to a story.
- [x] The inventory covers the app-owned UI states.
- [x] The design specifies behavior and defers implementation choices to planning.
