# sample-tabs — Design

**Lane**: single

**Design system**: `docs/product/design_system.md`; existing tab frames in `UX/NotesApp.fig` are the user-directed visual reference. Resolve any design-system differences explicitly before implementation.

## User Flow and Navigation

- **Entry**: Launch opens Home in a temporary sample experience on both platforms.
- **Navigation**: Select Home, Folders or Settings to show that screen and its selected tab. Re-selecting the active tab leaves it visible.
- **Back/cancel**: System back follows platform behavior at the launch root; no deeper destinations are introduced.
- **Success**: The selected tab and its static sample content are visible.
- **Error recovery**: Not applicable; no loading, external services or editable input are in scope.

## Screen States

| Screen | State ID | Requirement | Acceptance Criteria |
|---|---|---|---|
| Home | sample-home-selected | sample-tabs.md#FR-001, sample-tabs.md#FR-002 | AC-001, AC-002, AC-003, AC-004, AC-005 |
| Folders | sample-folders-selected | sample-tabs.md#FR-001, sample-tabs.md#FR-002 | AC-002, AC-003, AC-004, AC-005 |
| Settings | sample-settings-selected | sample-tabs.md#FR-001, sample-tabs.md#FR-002 | AC-002, AC-003, AC-004, AC-005 |

## Product Decisions

| Decision | Chosen | Alternatives considered | Reason |
|---|---|---|---|
| Entry | Temporary launch root. | Design previews only; after sign-in. | User chose direct launch while account work is underway. |
| Behavior | Tab selection works; other actions inactive. | Visual screens only; simulated secondary actions. | User requested navigation and static sample content. |
| Visual source | Existing Home, Folders and Settings frames in `UX/NotesApp.fig`. | A newly invented visual design. | User explicitly requested the existing design. |
| Delivery lane | Single cohesive preview experience. | Separate independently shipped tabs. | The requested result is one navigable three-tab experience. |

## Review Checklist

- [x] The lane matches the single cohesive experience.
- [x] Every UI state the requirements imply is listed under Screen States.
- [x] No implementation details.
