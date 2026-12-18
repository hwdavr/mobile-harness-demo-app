# UI Contract — Onboarding and Authentication

**Project design system**: `docs/product/design_system.md`
**Related spec**: [Screen States](design.md#screen-states) and the [approved requirement deltas](specs/)
**Reference status**: Approved — requesting user, 2026-12-01

## Research Decisions

- Android MainActivity and iOS ContentView now open the Home, Folders, and Settings tab shell. The approved scope puts that shell behind onboarding and uses the Home content and Settings Account section for real account behavior.
- The user directed both apps to follow the existing Onboarding Screen in `UX/NotesApp.fig`. OpenPencil identifies top-level frame `0:5` on Notes Mobile App with a 390 × 844 viewport. Keep its copy, illustration, and layout.
- Reference the approved sample Home bottom navigation and the existing Folders and Settings frames in the canonical source. Folders keeps the same illustrative content and inactive secondary controls. The Android and iOS Component Registries have no entries.
- The app-owned screens have no editable inputs. Folders search in the sample surface is visual only. Auth0 and the system browser own the hosted inputs and their keyboard.
- Proposed onboarding appearance follows the original geometry and art. Use the design-system primary color for active account actions to meet contrast while preserving label placement and touch targets.
- The user directed the loaded Home state to retain the existing design, including the illustrative folder strip and exact headings “Recent Folders” and “Notes in Ideas” from “Tab 1 - Home Notes - options closed” (`0:4100`). The note grid shows the signed-in account’s note titles only.
- The user approved the [account profile](design/profile-exploration/account-profile.png) and [inline sign-out](design/profile-exploration/signing-out-inline.png) directions on 2026-12-01. The account row displays the current profile values or a truthful fallback. The pending row occupies the same area as Sign out.

## Screen States

| Screen | State ID | Design source | Design node ID | Design node role | Design image | Viewport | Required regions | State controls | Reused components | Runtime fixture | Plan stage |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Launch | restoring-session | UX/NotesApp.fig | 0:4356 | screen-frame | design/approved/mockup_launch_restoring_session.png | 390x844 | primary-content; state-controls; persistent-controls; system-status-bar; session-progress | Session progress indicator and status text | None — no registered component applies | auth_launch_restoring | UI-01 |
| Onboarding | ready | UX/NotesApp.fig | 0:4370 | screen-frame | design/approved/mockup_onboarding_ready.png | 390x844 | primary-content; state-controls; persistent-controls; system-status-bar; introduction; illustration; account-actions | Create account and Log in enabled | None — no registered component applies | auth_onboarding_ready | UI-02 |
| Onboarding | authentication-pending | UX/NotesApp.fig | 0:4401 | screen-frame | design/approved/mockup_onboarding_authentication_pending.png | 390x844 | primary-content; state-controls; persistent-controls; system-status-bar; introduction; illustration; account-actions; authentication-progress | Create account and Log in disabled, sign-in progress visible | None — no registered component applies | auth_onboarding_pending | UI-03 |
| Onboarding | authentication-error | UX/NotesApp.fig | 0:4435 | screen-frame | design/approved/mockup_onboarding_authentication_error.png | 390x844 | primary-content; state-controls; persistent-controls; system-status-bar; introduction; illustration; account-actions; sign-in-error | Create account and Log in enabled, sign-in error visible | None — no registered component applies | auth_onboarding_error | UI-04 |
| Onboarding | session-expired | UX/NotesApp.fig | 0:4468 | screen-frame | design/approved/mockup_onboarding_session_expired.png | 390x844 | primary-content; state-controls; persistent-controls; system-status-bar; introduction; illustration; account-actions; session-expired-message | Create account and Log in enabled, sign-in-again message visible | None — no registered component applies | auth_onboarding_expired | UI-05 |
| Home | signed-in | UX/NotesApp.fig | 0:4501 | screen-frame | design/approved/mockup_home_signed_in.png | 390x844 | primary-content; state-controls; persistent-controls; system-status-bar; notes-header; notes-body; tab-navigation | Home selected. Home, Folders, and Settings tabs enabled. | None — no registered component applies | auth_home_signed_in | UI-06 |
| Home | loading-titles | UX/NotesApp.fig | 0:4531 | screen-frame | design/approved/mockup_home_loading_titles.png | 390x844 | primary-content; state-controls; persistent-controls; system-status-bar; notes-header; notes-list-progress; tab-navigation | Home selected and list progress visible. All tabs enabled. | None — no registered component applies | auth_home_loading | UI-07 |
| Home | loaded-titles | UX/NotesApp.fig | 0:4564 | screen-frame | design/approved/mockup_home_loaded_titles.png | 390x844 | primary-content; state-controls; persistent-controls; system-status-bar; recent-folders-preview; notes-header; note-titles; tab-navigation | Home selected. All tabs enabled. The Recent Folders strip is illustrative and the title cards are read-only. | None — no registered component applies | auth_home_loaded | UI-08 |
| Home | empty-titles | UX/NotesApp.fig | 0:4605 | screen-frame | design/approved/mockup_home_empty_titles.png | 390x844 | primary-content; state-controls; persistent-controls; system-status-bar; notes-header; notes-empty-message; tab-navigation | Home selected and empty message visible. All tabs enabled. | None — no registered component applies | auth_home_empty | UI-09 |
| Home | title-load-error | UX/NotesApp.fig | 0:4636 | screen-frame | design/approved/mockup_home_title_load_error.png | 390x844 | primary-content; state-controls; persistent-controls; system-status-bar; notes-header; notes-error; notes-retry-action; tab-navigation | Home selected, error message visible, Retry and all tabs enabled. | None — no registered component applies | auth_home_error | UI-10 |
| Folders | signed-in-preview | UX/NotesApp.fig | 0:4183 | screen-frame | design/approved/mockup_folders_signed_in_preview.png | 390x844 | primary-content; state-controls; persistent-controls; system-status-bar; illustrative-folder-content; tab-navigation | Folders selected. All tabs enabled. Read-only search preview and inactive secondary sample controls. | None — no registered component applies | auth_folders_preview | UI-11 |
| Settings | signed-in-account | UX/NotesApp.fig | 0:4761 | screen-frame | design/approved/mockup_settings_signed_in.png | 390x844 | primary-content; state-controls; persistent-controls; system-status-bar; settings-header; account-card; account-identity; session-action; tab-navigation | Settings selected. The Account row shows distinct name and email. Sign out and all tabs enabled. | None — no registered component applies | auth_settings_signed_in | UI-12 |
| Settings | signed-in-single-identity | UX/NotesApp.fig | 0:4941 | screen-frame | design/approved/mockup_settings_single_identity.png | 390x844 | primary-content; state-controls; persistent-controls; system-status-bar; settings-header; account-card; account-identity; session-action; tab-navigation | Settings selected. The Account row shows a single profile value. Sign out and all tabs enabled. | None — no registered component applies | auth_settings_single_identity | UI-13 |
| Settings | signed-in-profile-unavailable | UX/NotesApp.fig | 0:5031 | screen-frame | design/approved/mockup_settings_profile_unavailable.png | 390x844 | primary-content; state-controls; persistent-controls; system-status-bar; settings-header; account-card; account-identity; session-action; tab-navigation | Settings selected. The Account row shows the generic Signed in label. Sign out and all tabs enabled. | None — no registered component applies | auth_settings_profile_unavailable | UI-14 |
| Settings | signing-out | UX/NotesApp.fig | 0:4852 | screen-frame | design/approved/mockup_settings_signing_out.png | 390x844 | primary-content; state-controls; persistent-controls; system-status-bar; settings-header; account-card; account-identity; sign-out-progress; tab-navigation | Settings selected. Account remains visible. In-place progress replaces the Sign out action, and the tabs remain available. | None — no registered component applies | auth_settings_signing_out | UI-15 |
| Settings | sign-out-error | UX/NotesApp.fig | 0:4669 | screen-frame | design/approved/mockup_settings_sign_out_error.png | 390x844 | primary-content; state-controls; persistent-controls; system-status-bar; settings-header; account-card; account-identity; session-action; sign-out-error; tab-navigation | Settings selected. Account remains visible. Sign out and all tabs enabled with recovery message. | None — no registered component applies | auth_settings_error | UI-16 |

## System Chrome

- The 390 × 844 reference viewport includes native status bar space. The existing onboarding, Home, and Settings references reserve 62 dp. The existing Folders reference reserves approximately 57 dp. Captures represent the chrome for review. The native screens use their own safe-area insets.
- Dim scrim states: None for app-owned UI. Auth0's browser handoff is a separate production boundary.

## State Details

On both platforms use the same stable identifier names for corresponding elements. Interactive targets have a minimum 48 × 48 logical size. Localize user-facing copy and accessibility labels. Use a scrollable layout with safe-area insets when larger text or smaller screens require it. Announce progress and errors through native accessibility semantics. Decorative artwork and icons do not create independent accessibility stops.

### UI-01 — restoring-session

- Requirements: authentication.md#FR-002, AC-002.
- Entry and exit: initial app launch resolves the credential store once. The result replaces launch with Onboarding or Notes.
- Content and controls: a centered active progress indicator, `session_restore_progress`, above “Loading session…”. No actionable controls.
- Visual anchors: group indicator and label in the safe-area center. Keep the status bar clear.

### UI-02 — ready

- Requirements: onboarding.md#FR-001 through FR-004.
- Fixture: no active session. This layout also appears after canceling the hosted flow or completing sign-out.
- Content and controls: “Write your ideas”, the original illustration, “Save and share notes”, Create account (`onboarding_create_account`), and “Have an account?” with Log in (`onboarding_log_in`).
- Entry and exit: either enabled action opens the same hosted flow. Leave the intro, illustration, and choice order as shown in the master frame.
- Visual anchors: preserve the existing hero and the bottom account-action grouping. Keep the illustration decorative and allow text to wrap when needed.

### UI-03 — authentication-pending

- Requirement: onboarding.md#FR-003, AC-008.
- Fixture: one hosted attempt waiting for completion. Preserve the intro and account actions in their normal order.
- Content and controls: show “Opening sign-in…” with an active `onboarding_auth_progress` indicator. Disable both account actions until the attempt finishes.
- Entry and exit: success opens Home, cancel returns to ready, and failure displays the recoverable error.
- Visual anchors: the status sits adjacent to the account controls and leaves both labels legible.

### UI-04 — authentication-error

- Requirement: onboarding.md#FR-003, AC-005.
- Fixture: the hosted attempt or secure save fails. Keep the intro and both actions.
- Content and controls: “Couldn't sign in. Try again.” (`onboarding_auth_error`). Either enabled account action starts another attempt.
- Visual anchors: place the error next to the action group and distinguish it with text and color. Error text wraps with larger type and never displays provider details.

### UI-05 — session-expired

- Requirements: authentication.md#FR-003, AC-008 and AC-009, and FR-007, AC-012.
- Fixture: current session is definitively rejected. Replace signed-in navigation with onboarding.
- Content and controls: “Your session has expired. Please log in again.” (`onboarding_session_expired`). Both account actions are available.
- Visual anchors: use the same message position as authentication-error. Preserve the original introduction and illustration.

### UI-06 — Home signed-in

- Requirements: onboarding.md#FR-003, authentication.md#FR-002, and sample-tabs.md#FR-001 and FR-002.
- Fixture: initial signed-in Home tab before the second slice adds the live note list.
- Content and controls: “Notes” heading and the existing Home, Folders, and Settings tabs. Home is selected. The initial note area has no illustrative account titles.
- Entry and exit: Home is selected after sign-in or launch with a saved session. The tab controls switch tabs with the existing selector IDs. System back cannot reveal onboarding.
- Visual anchors: left-align Notes in the header and preserve the existing bottom navigation. Keep the three tab controls visible and independently selectable.

### UI-07 — loading-titles

- Requirement: note-management.md#FR-008, AC-008.
- Fixture: first signed-in request pending. The same layout covers retry or renewal when no result is displayed.
- Content and controls: Notes heading, existing tabs with Home selected, and “Loading notes…” with `notes_load_progress`.
- Visual anchors: center the progress group in the usable Notes area between the header and tab bar.

### UI-08 — loaded-titles

- Requirements: note-management.md#FR-008, AC-009, AC-013, and AC-014, and authentication.md#FR-003, AC-003.
- Fixture: current account has “Weekend ideas”, “Project outline”, and “Untitled note”.
- Content and controls: “Recent Folders”, the existing illustrative folder strip, “Notes in Ideas”, and three read-only note-title cards in `notes_title_list`. Home is selected and tabs still navigate. Folder labels, counts, and the pictured Ideas highlight are static preview content. They do not filter or navigate. A return to Home within the same session retains its titles.
- Visual anchors: retain the canonical folder strip and section heading styles above the two-column note grid with 10-unit gaps, 18-unit card corners, and original title typography. Three 174 × 64 title cards form the fixture. Cards grow for text wrapping and adapt on narrower or larger-text layouts. Only the title inside each note card comes from the Notes service. Keep content clear of the tab bar and clear titles when the session changes.

### UI-09 — empty-titles

- Requirement: note-management.md#FR-008, AC-010.
- Fixture: successful response with zero notes.
- Content and controls: Notes heading, Home selected, and “No notes yet” (`notes_empty_message`). All tabs remain available.
- Visual anchors: center the message in the usable Notes area.

### UI-10 — title-load-error

- Requirements: note-management.md#FR-008, AC-011 and AC-012, and authentication.md#FR-007, AC-011.
- Fixture: temporary Notes or renewal failure while the current session remains signed in.
- Content and controls: Notes heading, Home selected, “Couldn't load notes.” (`notes_load_error`), and Retry (`notes_retry`). All tabs remain available.
- Entry and exit: Retry starts a fresh load and leads to the loading view. The user can still select another tab.
- Visual anchors: group the message and Retry in the usable Notes area with the action directly below the message.

### UI-11 — Folders signed-in preview

- Requirements: sample-tabs.md#FR-001 and FR-002.
- Fixture: signed-in user selects Folders.
- Content and controls: retain the current illustrative collections, tree, and shared labels. The search and secondary visuals remain inactive. Folders is selected and re-selection retains it.
- Entry and exit: the Home and Settings tabs select their existing destinations in the same session.
- Visual anchors: use the existing Folders comparison frame, retaining scroll behavior and its tab layout.

### UI-12 — Settings with name and email

- Requirements: authentication.md#FR-008, app-navigation-and-settings.md#FR-002 and FR-003, sample-tabs.md#FR-001 and FR-002, and settings-tab.md#FR-001 and FR-002.
- Fixture: Auth0 profile name “Alex Morgan” and email “alex.morgan@example.com”. The preview values are fictional.
- Content and controls: the Signed-in Account card shows the profile name (`settings_account_name`) and email (`settings_account_email`). Sign out (`settings_sign_out`) is enabled. All tabs remain available.
- Entry and exit: Settings is selected from the signed-in tabs. The account row uses the current session’s values, including after session restore. Sign out begins the pending state.
- Visual anchors: name above email beside the existing account icon. Allow long values and larger type to wrap and expand the row in native layouts. Keep Sign out below the account identity. Treat the icon as decorative.

### UI-13 — Settings with one identity value

- Requirements: settings-tab.md#FR-001, AC-010, AC-011, and AC-012.
- Fixture: email “alex.morgan@example.com” and no usable name. Name-only and duplicate-name-and-email fixtures have the same one-line arrangement.
- Content and controls: display the available value once in the Account row. Sign out and all tabs are enabled.
- Visual anchors: place a single readable identity value in the primary position without a second placeholder. Use `settings_account_name` or `settings_account_email` corresponding to the shown identity.

### UI-14 — Settings without profile values

- Requirement: settings-tab.md#FR-001, AC-002.
- Fixture: active session with neither usable name nor usable email.
- Content and controls: “Signed in” (`settings_account_status`) is the sole account-row value. Sign out and all tabs are enabled.
- Visual anchors: place the generic status in the single-value alignment. Use the same account icon and card structure.

### UI-15 — Signing out

- Requirements: settings-tab.md#FR-002, AC-013, and authentication.md#FR-004.
- Fixture: sign-out pending for the account shown in UI-12. A partial or unavailable profile retains its corresponding account-row values as well.
- Content and controls: the same name and email remain visible. A progress indicator and “Signing out…” (`settings_sign_out_progress`) replace Sign out in its own row. The progress row has no tap action. All tabs remain selectable.
- Entry and exit: sign-out success replaces the signed-in root with onboarding. Failure restores the action and shows a recoverable error.
- Visual anchors: the Sign out row and progress row share the same 342 × 48 logical area. Keep the account card, later sections, and tab bar positions stable when switching to pending. Expose busy status to accessibility services.

### UI-16 — Sign-out error

- Requirement: app-navigation-and-settings.md#FR-003, AC-006.
- Fixture: a recoverable sign-out failure for the current account shown in UI-12. A partial or unavailable profile retains its corresponding account-row values as well.
- Content and controls: the Account row still identifies the current session. Sign out is enabled, with “Couldn't sign out. Try again.” (`settings_sign_out_error`) below it. All tabs remain available.
- Entry and exit: Sign out retries. Choosing Home or Folders switches tabs within the same session.
- Visual anchors: keep the identity and action row positions stable. Let the Account card extend for the error message. Announce the error without exposing technical details.

## Approved Design Verification

- [Canonical design](../../UX/NotesApp.fig), SHA-256 `e4121fb684a7fbc3f5dced8e0aded8847f525a3c6fe43a704033ce9124ecf3c1`. Verified promotion retains 4,473 original saved identities and adds 15 frames. Folders uses the existing frame.
- All 16 frames reopened at 390 × 844, exported with strict fonts, and have extracted layouts. All sixteen strict exports from the promoted canonical source match the approved reference set byte for byte. The [updated loaded Home frame](design/approved/mockup_home_loaded_titles.png) reinstates the [canonical Home folder strip and headings](design/replan/before_home.png) above title-only cards. The reopened render was visually inspected and its layout verified for both exact headings, the original folder component, and exactly three note title layers. [Candidate diff](design/home-sections-review/prior-candidate-diff.json) confirms the changes stay inside the loaded Home frame.
- Extracted layouts confirm identical identity, Account card, later-section, and tab-bar positions in the ready and pending states. The action and pending status occupy the same 342 × 48 area. Email and pending copy meet 5.70:1 on white, and the indicator meets 5.06:1.
- [Lint comparison](design/home-sections-review/lint-comparison.json) found no new errors or warnings. Existing sample tab label and Settings promotional contrast messages recur in inherited layers. Standard lint also reports informational layout and style suggestions.
- Onboarding appearance exception approved on 2026-12-01: the app references retain the original background, hero typography, imagery, and rounded button silhouette. Active Create account and Log in use the design-system primary `#6A5AE0`, with measured contrast of 5.06:1 and 4.72:1 respectively. Allow a 48 × 48 Log in hit area while preserving text placement. Keep the previously approved visual patterns for sample tab navigation, Folders preview, and unrelated Settings sections.

### Review images

- [Restoring session](design/approved/mockup_launch_restoring_session.png), [onboarding ready](design/approved/mockup_onboarding_ready.png), [sign-in pending](design/approved/mockup_onboarding_authentication_pending.png), [sign-in error](design/approved/mockup_onboarding_authentication_error.png), [session expired](design/approved/mockup_onboarding_session_expired.png).
- [Home after sign-in](design/approved/mockup_home_signed_in.png), [loading](design/approved/mockup_home_loading_titles.png), [loaded titles](design/approved/mockup_home_loaded_titles.png), [empty list](design/approved/mockup_home_empty_titles.png), [retry](design/approved/mockup_home_title_load_error.png), [Folders preview](design/approved/mockup_folders_signed_in_preview.png).
- [Settings with name and email](design/approved/mockup_settings_signed_in.png), [one available value](design/approved/mockup_settings_single_identity.png), [no profile values](design/approved/mockup_settings_profile_unavailable.png), [signing out](design/approved/mockup_settings_signing_out.png), [sign-out error](design/approved/mockup_settings_sign_out_error.png).

## Planning Handoff

Copy UI-01 through UI-16 into the implementation plan's UI State Stages and the test plan's UI State Verification. Each state needs a review capture and structural check. Browser return and account actions also require production-entry runtime evidence.
