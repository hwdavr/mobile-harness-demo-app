# Settings Tab

**Capability ID**: `settings-tab`
**Updated**: 2026-12-27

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

### Requirement: FR-007 Choose the app theme
The Android and iOS apps SHALL let the user choose Light, Dark or System as the app theme in Settings, and SHALL keep the choice on the device.

#### Scenario: AC-014 Theme row
- **WHEN** the user opens Settings
- **THEN** a Theme row under General shows the current choice.

#### Scenario: AC-015 Offer the choices
- **WHEN** the user opens the Theme row
- **THEN** Light, Dark and System are offered, and the current choice is identified, also to screen readers.

#### Scenario: AC-016 Choice takes effect at once
- **WHEN** the user picks Light, Dark or System
- **THEN** the whole app takes that theme at once, without a restart, System meaning the device's setting.
- **AND** the user stays in Settings and the row shows the choice.

#### Scenario: AC-017 Leave without choosing
- **WHEN** the choices are dismissed without picking one
- **THEN** the theme and the saved choice are unchanged.

#### Scenario: AC-018 Default
- **GIVEN** no choice is saved on the device, or the saved one cannot be read
- **WHEN** the app is opened
- **THEN** System is in effect.

#### Scenario: AC-019 Light or Dark overrides the device
- **GIVEN** Light or Dark is chosen
- **WHEN** the device setting differs from the choice, or changes
- **THEN** the app keeps the chosen theme.

#### Scenario: AC-020 Kept after restart
- **WHEN** the app is closed and opened again
- **THEN** the chosen theme is in effect from the first screen the app draws.

#### Scenario: AC-021 Kept after sign-out
- **WHEN** the user signs out, and when the same or another account signs in on the device
- **THEN** the choice stays in effect, also on onboarding.
