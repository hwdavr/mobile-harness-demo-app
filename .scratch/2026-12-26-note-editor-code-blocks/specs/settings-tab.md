# Settings Tab — delta

## ADDED Requirements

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
