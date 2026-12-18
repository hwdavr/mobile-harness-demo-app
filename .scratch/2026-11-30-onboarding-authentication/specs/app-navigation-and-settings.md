# App Navigation and Settings — delta

## MODIFIED Requirements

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
