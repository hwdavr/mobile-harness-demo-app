# App Navigation and Settings

**Capability ID**: `app-navigation-and-settings`
**Updated**: 2026-12-27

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

### Requirement: FR-005 Show the app in light or dark theme
The Android and iOS apps SHALL show every screen in the theme in effect: Light or Dark as chosen in Settings (settings-tab.md#FR-007), or the device's setting when System is in effect, which is the default.

#### Scenario: AC-008 Dark theme in effect
- **GIVEN** Dark is chosen, or System is in effect and the device is set to dark
- **WHEN** the user uses the app
- **THEN** every screen, sheet, dialog, panel and banner is shown in the dark theme.

#### Scenario: AC-009 Light theme in effect
- **GIVEN** Light is chosen, or System is in effect and the device is set to light
- **WHEN** the user uses the app
- **THEN** every screen looks as it did before this change, apart from what this change adds.

#### Scenario: AC-010 Device setting changes while the app is open
- **GIVEN** System is in effect
- **WHEN** the device setting changes between light and dark while the app is open
- **THEN** the app takes the new theme without a restart, and the current screen, unsaved text and entered input are kept.

#### Scenario: AC-011 Readable in both themes
- **WHEN** any screen is shown in either theme
- **THEN** text, icons, controls, disabled, selected and error states are visible and meet the contrast ratios of the design system.

#### Scenario: AC-012 Note content in dark theme
- **WHEN** a note is shown in the dark theme
- **THEN** its text, links, inline code, formulas, ticked items, block decorations, cursor and selection are readable.
- **AND** a code block's card is readable as described in code-blocks.md#AC-057.
- **AND** the stored note is not changed by the theme.

#### Scenario: AC-013 System bars
- **WHEN** either theme is in effect, also one that differs from the device setting
- **THEN** the content of the system status and navigation bars is readable over the app.

#### Scenario: AC-014 Start in dark
- **GIVEN** the dark theme is in effect
- **WHEN** the app is started
- **THEN** the app draws no light screen before its first screen.
