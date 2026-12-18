# UI Contract — Home selected folder border and heading

**Project design system**: `docs/product/design_system.md`
**Related spec**: `intent.md` and `specs/home-tab.md` in this workspace (no `design.md` in standard mode)
**Reference status**: Approved — user, 2026-12-06 (candidate promoted to `UX/NotesApp.fig`)

## Research Decisions

- Existing runtime screens, controls, and transitions inspected: Android `HomeScreen.kt` and iOS `HomeScreen.swift` select a card with a mint fill only and show a fixed "Notes" heading.
- Product questions resolved before design: All Notes keeps the heading "Notes"; every selected card gets the border (user, 2026-12-06).
- Editable input inventory: none. The Home search row is a read-only visual preview, so IME Coverage is omitted.
- Design-system exceptions: None.
- Reused registered components: None — both Component Registries are empty.

## Screen States

| Screen | State ID | Design source | Design node ID | Design node role | Design image | Viewport | Required regions | State controls | Reused components | Runtime fixture | Plan stage |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Home | folder-border-populated | UX/NotesApp.fig | 0:5561 | screen-frame | design/mockup_folder-border-populated.png | 390x844 | primary-content; state-controls; persistent-controls; system-status-bar; recent-folders; notes; tab-navigation | All Notes selected (mint, green border); Empty, Projects and Plans unselected; heading "Notes"; Home selected; Home, Folders and Settings enabled | None — no registered common components | home_folder_filter_populated | UI-01 |
| Home | folder-border-plans-selected | UX/NotesApp.fig | 0:5647 | screen-frame | design/mockup_folder-border-plans-selected.png | 390x844 | primary-content; state-controls; persistent-controls; system-status-bar; recent-folders; notes; tab-navigation | Plans selected (mint, green border); others unselected; heading "Notes in Plans"; Home selected; Home, Folders and Settings enabled | None — no registered common components | home_folder_filter_plans_selected | UI-02 |
| Home | folder-border-empty-selected | UX/NotesApp.fig | 0:5608 | screen-frame | design/mockup_folder-border-empty-selected.png | 390x844 | primary-content; state-controls; persistent-controls; system-status-bar; recent-folders; notes; tab-navigation | Empty selected (mint, green border); others unselected; heading "Notes in Empty"; empty message; Home selected; Home, Folders and Settings enabled | None — no registered common components | home_folder_filter_empty_selected | UI-03 |

## System Chrome

- Status bar height: 62 dp, as in the existing Home contract.
- Dim scrim states: None.

## State Details

### UI-01 — folder-border-populated

- Requirements: `home-tab.md` FR-002 / AC-026, AC-028; FR-008 / AC-017.
- Entry/exit and selected controls: Home opens in this state; tapping All Notes returns to it.
- Primary content and deterministic values: All Notes (2 notes), Empty (0 notes), Projects (2 notes), Plans (1 note); notes "Direct" and "Nested".
- State controls: All Notes has the mint fill and a 2 dp inside border `#14906A`; other cards have no border.
- Persistent controls: read-only search row, FAB, and tab navigation, unchanged.
- Exact copy and interactions: "Recent Folders", "Notes".
- Accessibility/responsive behavior: the selected card stays announced as selected; card size stays 96×103 dp.
- Visual anchors and icon identities: unchanged slot icons (notebook, lightbulb, star, heart).
- Design-system exception: None.
- Pen export check: Rendered and inspected; no new lint findings; diff limited to the border strokes and heading texts.

### UI-02 — folder-border-plans-selected

- Requirements: `home-tab.md` FR-002 / AC-004, AC-026, AC-027.
- Entry/exit and selected controls: tap Plans in UI-01; tap All Notes to return.
- Primary content and deterministic values: Plans selected; only note "Nested".
- State controls: Plans has the mint fill and the border; All Notes has neither.
- Persistent controls: same as UI-01.
- Exact copy and interactions: "Recent Folders", "Notes in Plans".
- Accessibility/responsive behavior: the heading stays one line and truncates a long folder name.
- Visual anchors and icon identities: Plans keeps the heart icon.
- Design-system exception: None.
- Pen export check: Rendered and inspected; no new lint findings; diff limited to the border strokes and heading texts.

### UI-03 — folder-border-empty-selected

- Requirements: `home-tab.md` FR-002 / AC-026, AC-027; FR-008 / AC-018.
- Entry/exit and selected controls: tap Empty in UI-01; tap All Notes to return.
- Primary content and deterministic values: Empty selected; no note cards; message "No notes yet.".
- State controls: Empty has the mint fill and the border.
- Persistent controls: same as UI-01; FAB row as in the approved empty frame.
- Exact copy and interactions: "Recent Folders", "Notes in Empty", "No notes yet.".
- Accessibility/responsive behavior: same as UI-02.
- Visual anchors and icon identities: Empty keeps the lightbulb icon.
- Design-system exception: None.
- Pen export check: Rendered and inspected; no new lint findings; diff limited to the border strokes and heading texts.

## Planning Handoff

Standard mode: no implementation or test plan. `intent.md` `## Verification` names the tests per state.
