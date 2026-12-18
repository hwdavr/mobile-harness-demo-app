# dialog-sheet-button-radius — Dialog and sheet button corners

**Mode**: standard
**Status**: Draft
**Platforms**: android, ios
**Input**: “Specify it, and update all the buttons to follow it” — clarified as dialog and sheet buttons only.
**Design source**: Pending — revised dialog and sheet references.

## Intent

Specify an 8 dp / 8 pt corner radius for filled and outlined action buttons in dialogs and bottom sheets, and apply it consistently on Android and iOS. Preserve button behavior, touch targets, colors and state handling.

## Mode Reason

Standard: this introduces a shared design-system token and changes existing visible components on both platforms. It is reversible and introduces no data or security changes.

## Scope

- In: design-system button-radius specification, filled and outlined dialog and sheet action buttons, their reusable platform styles, and affected design references.
- Non-goals: screen-level buttons including Move, onboarding, text fields, cards, sheet containers, icon-only controls, navigation controls and floating action buttons.

## Impact

- **Anchors**: dialog actions, sheet Cancel, Save, Create and Retry actions; design-system radius and component registry.
- **Code**: Android and iOS item-action and folder sheets, error dialogs and reusable button styles; Home and Folders share these controls.
- **Reuse**: existing sheet cancel and primary button styles; extend where applicable, including accessible disabled and pending states.
- **Related requirements (must not regress)**: home-tab.md#AC-029, home-tab.md#AC-032, folders-tab.md#AC-009 and note-editor.md#AC-020, AC-037–039 (proposed editor delta); visual shape does not change actions.
- **Contracts**: design system and configured OpenPencil source; API, navigation, analytics and string contracts unchanged.
- **Existing tests**: existing sheet-action journeys cover controls and behavior; radius conformance evidence must be added per affected surface and platform.
- **Platform differences**: Android uses Compose shapes; iOS uses SwiftUI styles and rounded rectangles.
- **Knowledge**: none — no matching knowledge directory found.

## Acceptance Criteria

- AC-001: Every in-scope filled or outlined dialog and sheet action button has an 8 dp radius on Android and 8 pt on iOS, across enabled, disabled and in-flight states.
- AC-002: Existing behavior, semantic labels, accessibility identifiers, touch targets and keyboard handling remain unchanged.
- AC-003: The design system specifies the token and its scope, and affected design references match.

## Rule Applicability

| Rule ID | Decision | Trigger / reason and planned evidence |
|---|---|---|
| ARCH | Required | Preserve UI component boundaries. |
| IMPL | Required | Implement existing action states fully. |
| TEST | Required | Visual and interaction regression evidence. |
| SUI | Required | Changed shared visual tokens and surfaces. |
| L10N | Not applicable — no copy changes | Preserve existing labels. |
| NAV | Not applicable — no route changes | Existing flows unchanged. |
| API | Not applicable — no API changes | Existing calls unchanged. |
| OBS | Not applicable — no observability changes | Existing events unchanged. |
| ANL | Not applicable — no analytics changes | No new events. |
| SEC | Not applicable — no security boundary changes | Appearance only. |

## Decisions

- Use 8 points, matching the user-selected conflict-dialog reference.
- User chose dialog and sheet buttons only. Preserve Move screen and onboarding button shapes.

## Verification

| AC / Rule | What is checked | Level |
|---|---|---|
| AC-001 | Radius and state consistency in every affected dialog and sheet. | UI / both platforms |
| AC-002 | Existing sheet and dialog interactions, touch targets and keyboard handling. | UI / both platforms |
| AC-003 | Token definition and reviewed design references match. | Design / both platforms |
| Related requirements | Existing Home and Folders sheet actions remain functional; proposed editor screens are verified in their own delivery. | Regression |

- Runtime evidence: conformance captures and user review for affected states on both platforms.
- Triggered gates: platform build, tests, lint and source rules; SUI verification.
- Independent review: no — no triggered independent review condition.

## Open Questions

- The complete inventory of affected design references and screens is being assembled.

## Result

Pending.
