# Settings Tab

**Capability ID**: `settings-tab`
**Updated**: 2026-12-06

> Reconstructed from the current Android implementation. Runtime verification has not been rerun for this specification.

## User goal

View account information, sign out, and manage voice recording preferences.

## Requirements

### Requirement: FR-001 Display account information
The Android and iOS apps SHALL show the active Auth0 account’s available name and email in the Settings Account row.

#### Scenario: AC-001 Show name and email
- **GIVEN** the signed-in profile contains a usable name and a distinct usable email
- **WHEN** the user opens Settings
- **THEN** the Account row displays the name as its primary value and the email as its secondary value.

#### Scenario: AC-002 Profile unavailable
- **GIVEN** the active session has neither a usable name nor a usable email
- **WHEN** the user opens Settings
- **THEN** the Account row displays “Signed in”.

#### Scenario: AC-010 Name available alone
- **GIVEN** the signed-in profile has a usable name and no usable email
- **WHEN** the user opens Settings
- **THEN** the name is the Account row’s only identity value.

#### Scenario: AC-011 Email available alone
- **GIVEN** the signed-in profile has a usable email and no usable name
- **WHEN** the user opens Settings
- **THEN** the email is the Account row’s only identity value.

#### Scenario: AC-012 Name and email have the same text
- **GIVEN** the signed-in profile’s name and email have the same text after trimming whitespace
- **WHEN** the user opens Settings
- **THEN** the Account row displays that value once.

### Requirement: FR-002 Sign out
The Android and iOS apps SHALL provide Sign out in the Account section of the signed-in Settings tab.

#### Scenario: AC-003 Successful sign-out
- **WHEN** the user selects Sign out and the operation succeeds
- **THEN** the app returns to onboarding as described in [Authentication FR-004](authentication.md#fr-004-sign-out).

#### Scenario: AC-013 Sign-out is pending
- **WHEN** the user starts sign-out and the operation is pending
- **THEN** Settings shows “Signing out…” and retains the active account row.
- **AND** Sign out cannot be triggered again while the operation is pending.

### Requirement: FR-003 Show voice storage
The app SHALL display the total storage used by saved voice recordings and their count.

#### Scenario: AC-004 No recordings
- **WHEN** there are no saved recordings
- **THEN** the Voice Notes section shows zero storage and zero recordings.

#### Scenario: AC-005 Saved recordings
- **WHEN** recordings have been saved
- **THEN** the Voice Notes section displays the total size and recording count.

### Requirement: FR-004 Select a voice recording format
The app SHALL offer AAC and OPUS as voice recording formats.

#### Scenario: AC-006 Choose a format
- **WHEN** the user selects AAC or OPUS
- **THEN** the selection is saved and applied to future recordings, as described in [Voice Notes FR-009](voice-notes.md).
- **AND** the selected format and its quality information are displayed.

### Requirement: FR-005 Display general and other entries
The app SHALL display App Languages and Restore Purchase under General, and Rate Us, Feedback, Share, Privacy Policy and Terms of Use under Other.

#### Scenario: AC-007 View entries
- **WHEN** the user opens Settings
- **THEN** these labeled rows are visible.

These rows currently have no implemented click action in the Android screen. The displayed upgrade banner likewise has no implemented upgrade action. No language, purchase, feedback, sharing, legal-page or upgrade flow is established by these rows.

### Requirement: FR-006 Access debug API routing
The app SHALL provide the debug-only developer API routing entry described in [Developer Runtime API Routing](developer-runtime-api-routing.md).

#### Scenario: AC-008 Open debug routing
- **GIVEN** a debug build
- **WHEN** the user taps the AI Notes title seven times within three seconds
- **THEN** the developer API routing dialog opens.

#### Scenario: AC-009 Release build
- **WHEN** the app runs as a release build
- **THEN** the developer routing entry is unavailable.
