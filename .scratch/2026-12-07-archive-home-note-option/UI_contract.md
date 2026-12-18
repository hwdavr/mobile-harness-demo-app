# UI Contract — Archive from Home note options

**Project design system**: `docs/product/design_system.md`
**Related spec**: `specs/home-tab.md` (FR-009 AC-029/AC-032, FR-010 AC-030, FR-011 AC-031) and `specs/note-sharing.md` (FR-005 AC-023)
**Reference status**: Approved — user, 2026-12-07 (UI-03 and UI-04 candidates approved; design lint exceptions accepted per recommendation)

## Research Decisions

- Existing runtime screens inspected: `android/app/src/main/java/com/example/notesapp/ui/tabs/screen/HomeScreen.kt` (`HomeNoteOptions`, `HomeNoteCard` options button); `ios/NotesTakingAppiOS/Views/Tabs/HomeScreen.swift` (`option(...)`, sheet presentation).
- Product questions resolved before design: Archive is a real archive (user, 2026-12-07); no confirmation; read-only notes keep all four options disabled (user, 2026-12-07); on failure the sheet closes and an error dialog appears over Home (user, 2026-12-07); the user reopens the options to retry.
- Editable input inventory: none — no IME coverage required.
- Design-system exceptions: design lint findings inherited from `UX/NotesApp.fig` are accepted as documented exceptions, approved by user, 2026-12-07 (per recommendation): hardcoded colors not bound to variables (38), spacing/radius/shadow values not on the scale (61), auto-layout and nesting (26), pixel subpixel widths and heights (33), shared bottom-navigation contrast (2) and the shared Home card options-button target (2). These are not false positives; the design lint gate stays failed. Enabled Archive uses the approved `error` tint at full opacity (the approved disabled row uses the same tint at 50%). The dialog reuses the approved `ConfirmDialog` layout from `UX/NotesApp.fig` (`settings_notion_disconnect_dialog`, 0:2083): white surface, 12 px radius, title, body, single action. The OK action uses the `neutralFill` background and `textPrimary` label (a `primary` fill with white label is 3.54:1, below WCAG AA for 14 px text). No new token or component.
- Reused registered components: none. Both platform Component Registries are empty; the sheet is screen-specific and needs no registry entry.
- Read-only state (AC-032) is covered by the approved `home-note-options-open` row in `.scratch/2026-12-07-home-note-options/UI_contract.md` (Archive disabled). It is not redesigned here.

## Screen States
| Screen | State ID | Design source | Design node ID | Design node role | Design image | Viewport | Required regions | State controls | Reused components | Runtime fixture | Plan stage |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Home | home-note-options-archive-enabled | `UX/NotesApp.fig` | 0:5813 | screen-frame | `design/mockup_home-note-options-archive-enabled.png` | 390x844 | primary-content; state-controls; persistent-controls; scrim; sheet | note title; Add to Favorites disabled; Move to disabled; Rename disabled; Archive enabled; native dismissal | None — platform registries empty | home-note-options-archive-enabled-fixture | UI-03 |
| Home | home-note-options-archive-failed | `UX/NotesApp.fig` | 0:5892 | screen-frame | `design/mockup_home-note-options-archive-failed.png` | 390x844 | primary-content; state-controls; persistent-controls; scrim; dialog | error dialog with title, message and OK over Home; sheet closed | None — platform registries empty | home-note-options-archive-failed-fixture | UI-04 |
| Home | home-note-options-archive-pending | `UX/NotesApp.fig` | 0:5946 | screen-frame | `design/mockup_home-note-options-archive-pending.png` | 390x844 | primary-content; state-controls; persistent-controls; scrim; sheet | note title; Add to Favorites, Move to, Rename disabled; Archive in progress and disabled | None — platform registries empty | home-note-options-archive-pending-fixture | UI-05 |

## System Chrome

- Status bar height: 24 dp (measured on `home-note-options-open`, approved 2026-12-07).
- Dim scrim states: home-note-options-archive-enabled; home-note-options-archive-failed.

## State Details

### UI-03 — home-note-options-archive-enabled

- Requirements: home-tab FR-009 AC-029 (modified), note-sharing FR-005 AC-023 (amended: read-only stays disabled, covered by the approved read-only state).
- Entry/exit and selected controls: the note card's options button opens the sheet for an editable note. Tapping Archive archives the note and closes the sheet (FR-010 AC-030); scrim, back, or swipe dismisses it without change.
- Primary content and deterministic values: Home populated with an editable note titled “Nested”.
- State controls: Add to Favorites, Move to and Rename are disabled (50% opacity, as approved); Archive is enabled, at full opacity in the `error` tint, with a 56 dp row and 48 dp target.
- Persistent controls: Home content and bottom navigation under a dim scrim.
- Exact copy and interactions: labels “Add to Favorites”, “Move to”, “Rename”, `home_note_archive_label` (“Archive”). Only Archive acts. No confirmation.
- Accessibility/responsive behavior: Archive announced as a button (enabled); the three disabled rows keep disabled semantics; native dismissal; 48 dp targets; text readable at the approved sizes.
- Visual anchors and icon identities: the approved sheet layout (`UX/NotesApp.fig` 0:5739): surface sheet, title row with folder icon, divider, star, folder-move, pencil and archive icons, 56 dp rows, existing 187 dp card height.
- Design-system exception: None.
- Pen export check: Approved — user, 2026-12-07. Final export and layout extracted from `UX/NotesApp.fig` (structural diff and archive preservation pass; inherited lint exceptions as in Research Decisions).

### UI-04 — home-note-options-archive-failed

- Requirements: home-tab FR-011 AC-031.
- Entry/exit and selected controls: when Archive is tapped and the request fails or is rejected, the options sheet closes and an error dialog appears over Home. OK, back, or scrim dismissal closes the dialog and returns to Home; the note is unchanged. Retry means reopening the note's options and tapping Archive again.
- Primary content and deterministic values: populated Home with a note titled “Nested”; the fixture forces the archive request to fail.
- State controls: no options sheet. A dialog centered horizontally and vertically over the dimmed Home (top at y 333 dp, 178 dp tall, 331 dp wide, x 30 dp). Dialog: white surface, 12 dp radius, title `home_note_archive_failed_title`, message `home_note_archive_failed_message`, one OK action.
- Persistent controls: Home content, search, folder previews, and bottom navigation under the dim scrim.
- Exact copy and interactions: `home_note_archive_failed_title` = “Couldn't archive note”; `home_note_archive_failed_message` = “Your note wasn't changed. Try again.”; `home_note_archive_failed_ok` = “OK”.
- Accessibility/responsive behavior: the dialog is announced when shown and focus moves to OK; OK is a labeled button with a 48 dp target; the message wraps within the dialog's 24 dp padding and never truncates.
- Visual anchors and icon identities: the approved ConfirmDialog layout (title 20 px, body 14 px in `textSecondary`, one 40 dp high button right-aligned with a 24 dp margin, `neutralFill` background with `textPrimary` label).
- Design-system exception: None.
- Pen export check: Approved — user, 2026-12-07. Final export and layout extracted from `UX/NotesApp.fig` (structural diff and archive preservation pass; inherited lint exceptions as in Research Decisions).

### UI-05 — home-note-options-archive-pending (approved — user, 2026-12-08)

- Requirements: home-tab FR-010 AC-030.
- Entry/exit: entered when Archive is tapped on an editable note's sheet. Exit on a `merged` answer: the sheet closes and Home shows without the note (no separate state). Exit on a failure or `conflict`: the sheet closes and the UI-04 dialog shows.
- Primary content and deterministic values: Home populated with an editable note titled “Nested”, as UI-03.
- State controls: the Archive row keeps its label, its icon slot shows a progress indicator, and the row is disabled so a second tap sends nothing. Add to Favorites, Move to and Rename stay disabled as in UI-03.
- Persistent controls: Home content and bottom navigation under the dim scrim, as UI-03.
- Dismissal: scrim and back are ignored while the request is in flight (assumed, low-impact).
- Exact copy and interactions: `home_note_archive_label` (“Archive”) is unchanged. New `home_note_archive_in_progress` (“Archiving…”) is the progress label and accessibility text.
- Accessibility/responsive behavior: the Archive row is announced as busy and disabled, with the progress label; focus does not move; the other three rows keep their disabled semantics; 48 dp target kept.
- Visual anchors and icon identities: the sheet layout of UI-03 (`UX/NotesApp.fig` 0:5813 with the sheet at 0:5862). In the Archive row, the 18 dp icon is replaced by a 270° progress arc in the row's `error` tint (1.5 px stroke, round caps); the label is unchanged. No new token or component.
- Design-system exception: None.
- Frame status: drawn 2026-12-08 as `UX/NotesApp.fig` 0:5946 (a copy of 0:5813 with the Archive icon swapped for the progress arc); reviewed export `design/mockup_home-note-options-archive-pending.png`. Approved — user, 2026-12-08.

## Planning Handoff

Copy every Plan stage ID (`UI-03`, `UI-04`) into `### UI State Stages` in `implementation-plan.md` (reused components: none) and into `## UI State Verification` in `test-plan.md`.

## Verification Quickstart

1. Before Pen: run the `ui-contract` inventory gate.
2. Generate frames from these rows in `UX/NotesApp.fig`, render, inspect, then fill the design-reference fields.
3. Run the `ux-design` gate and obtain user approval per state.
