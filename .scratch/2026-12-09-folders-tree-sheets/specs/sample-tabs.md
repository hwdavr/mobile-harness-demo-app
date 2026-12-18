# Sample Tabs — delta

## MODIFIED Requirements

### Requirement: FR-002 Retain illustrative content where real actions are outside scope
The Android and iOS apps SHALL retain the existing illustrative Folders content other than the Collections tiles and the My Notes tree, and unrelated Settings content, while using Home, the Folders Collections tiles, the My Notes tree and the Settings Account section for the signed-in experience.

#### Scenario: AC-004 View retained illustrative content
- **WHEN** a signed-in user views the Folders search, Shared section or unrelated Settings sections
- **THEN** the existing illustrative content remains visible in the corresponding tab.

#### Scenario: AC-005 Unrelated secondary actions remain inactive
- **WHEN** the signed-in user views an illustrative Folders or unrelated Settings control
- **THEN** that control remains inactive.

#### Scenario: AC-007 Remove signed-out account placeholders
- **WHEN** a signed-in user selects Settings
- **THEN** the Account section shows the current session’s available identity or generic signed-in status and the Sign out action.

#### Scenario: AC-008 Remove illustrative Home notes
- **WHEN** a signed-in user selects Home
- **THEN** it displays the account-aware Home surface without illustrative sample note titles.
