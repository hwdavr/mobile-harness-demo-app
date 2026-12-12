# Sample Tabs

> Retired from the active product requirements on 2026-12-12. This is the historical
> specification for the first release. Current requirements are in
> [App Navigation and Settings](../../product/requirements/app-navigation-and-settings.md),
> [Home](../../product/requirements/home-tab.md), [Folders](../../product/requirements/folders-tab.md),
> and [Settings](../../product/requirements/settings-tab.md).

The completed [Folder Collections](../../../.scratch/2026-12-09-folder-collections/intent.md)
and [Folders Tree and Sheets](../../../.scratch/2026-12-09-folders-tree-sheets/intent.md)
records modified FR-002. This snapshot preserves the requirement and scenario IDs used to
validate those records after retirement.

**Capability ID**: `sample-tabs`
**Updated**: 2026-12-09

## User goal

Explore the appearance of the app's primary destinations using illustrative content.

## Requirements

### Requirement: FR-001 Navigate the existing tabs with an active session
The Android and iOS apps SHALL make the existing Home, Folders, and Settings tabs available to signed-in users.

#### Scenario: AC-001 Open the signed-in tabs
- **WHEN** the app securely stores a new session or restores an existing session
- **THEN** it displays the tabs with Home selected.

#### Scenario: AC-002 Select a tab
- **GIVEN** the tabs are available
- **WHEN** the user selects Home, Folders, or Settings
- **THEN** the corresponding screen is visible and its tab is identified as selected.

#### Scenario: AC-003 Reselect the current tab
- **GIVEN** the tabs are available
- **WHEN** the user selects the already selected tab
- **THEN** that tab and its current screen remain visible.

#### Scenario: AC-006 Keep the tabs behind onboarding
- **WHEN** the user opens the app without a session or completes sign-out
- **THEN** the app shows onboarding and the tabs are unavailable.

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
