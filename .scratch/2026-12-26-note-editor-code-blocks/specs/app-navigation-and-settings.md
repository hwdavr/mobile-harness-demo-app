# App Navigation and Settings — delta

## ADDED Requirements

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
