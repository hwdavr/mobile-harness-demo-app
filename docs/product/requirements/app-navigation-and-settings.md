# App Navigation and Settings

**Capability ID**: `app-navigation-and-settings`
**Updated**: 2026-12-12

> Approved by the user on 2026-11-30. Reconstructed from Android source; consult the product tracker for feature review status and verification limits.

## User goal

Navigate primary destinations and configure the app.

## Requirements

### Requirement: FR-001 Navigate primary destinations
The Android and iOS apps SHALL make Home, Folders, and Settings available to signed-in users.

#### Scenario: AC-001 Navigate primary destinations
- **WHEN** a signed-in user selects Home, Folders or Settings
- **THEN** the corresponding screen is visible and its tab is identified as selected.

#### Scenario: AC-007 Reselect the current tab
- **WHEN** a signed-in user selects the already selected tab
- **THEN** that tab remains selected and its current screen remains visible.

### Requirement: FR-002 Identify the signed-in profile
The Android and iOS apps SHALL identify the current signed-in account in the Settings Account section.

#### Scenario: AC-002 Identify the signed-in profile
- **WHEN** the user opens Settings while signed in
- **THEN** the Account row shows the available profile values or the generic signed-in status as defined in [Settings Tab FR-001](settings-tab.md#fr-001-display-account-information).

### Requirement: FR-003 Sign out from Settings
The Android and iOS apps SHALL provide a sign-out action in the Account section of the signed-in Settings tab.

#### Scenario: AC-003 Sign out from Settings
- **WHEN** sign-out succeeds from Settings
- **THEN** the app returns to onboarding.

#### Scenario: AC-005 Select the Settings tab
- **GIVEN** the user is signed in on Home
- **WHEN** the user selects the Settings tab
- **THEN** Settings is selected and displays the Sign out action in the Account section.
- **AND** selecting Home returns to the Home tab without changing the session.

#### Scenario: AC-006 Sign-out fails
- **WHEN** sign-out does not complete
- **THEN** Settings retains the active account row, shows a recoverable error, and offers another sign-out attempt.

### Requirement: FR-004 Show voice storage usage
The app SHALL show voice storage usage as described below.

#### Scenario: AC-004 Show voice storage usage
- **WHEN** the user opens voice settings
- **THEN** the app displays storage usage for saved voice recordings.
