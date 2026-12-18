# UI Contract — Home All Notes Card and Folder Note Filter

**Project design system**: `docs/product/design_system.md`
**Related spec**: `docs/product/requirements/home-tab.md` FR-002 / AC-004 (restored by this bug fix); `note-management.md` FR-002 (folder filter semantics). This bug-fixing workspace has no `design.md`.
**Reference status**: Approved — user, 2026-12-05 (design and Fix Plan decisions 1–6 approved together; the candidate was promoted to `UX/NotesApp.fig`)

## Research Decisions

- Existing runtime screens, controls, and transitions inspected: Android `HomeScreen.kt` folder strip (lines 204–238) picks icons by position (notebook, lightbulb, star, heart) and has no All Notes entry or click handling; iOS `HomeScreen.swift` folder strip (lines 109–151) has the same gap. `HomeViewModel` (both platforms) exposes folders only, with no selection state; both repositories drop the note-to-folder relationship (`parentId`).
- Approved visual base: `UX/NotesApp.fig` node `0:5178` ("Home previews — populated", 390×844) and node `0:5338` ("Home previews — empty-notes", 390×844), both from `.scratch/2026-12-04-home-recent-previews/`. The folder strip and the empty-notes message are reused from these frames. These frames stay unchanged in the promoted source.
- Product questions resolved before design: All Notes is the first folder card and is selected when Home opens (user, 2026-12-05). Selecting a folder shows the notes that belong to it, including notes in its subfolders (user, 2026-12-05). Folder cards keep the approved newest-updated-first order. This supersedes the approved "folder selection is outside scope" decision in `.scratch/2026-12-04-home-recent-previews/` (Fix Plan decision 2).
- Fixture-aligned content: the approved frames show illustrative folders (Ideas, Work, Travel, Personal) and notes. These states use the shared fixture `sharedContracts/test-scenarios/home-preview-items.json`: folders All Notes (2 notes), Empty (0 notes), Projects (2 notes, including its subfolder), Plans (1 note); notes Direct (in Projects, body "Direct body") and Nested (in Plans, body "Nested body").
- Editable input inventory: none. Home has no editable input; the search row is a read-only visual preview, as approved in `home-recent-previews`. The IME Coverage section is therefore omitted.
- Design-system exceptions: None. The Android and iOS Component Registries have no rows.
- Reused registered components: None — both Component Registries are empty; the folder strip, folder cards, and note cards are screen-specific elements.
- Lint: the design check reports 157 lint findings in the three frames. Each matches a finding already present in the approved Home frames (same rule, node path, and message). Accepted as source-matching by Fix Plan decision 4.

## Screen States

Create and validate this inventory after requirements clarification and before Pen generation.
UI_contract.md is the UI state contract for both ad-hoc and complex workflows. The actual visual
design lives in the design source; no separate design.md is produced.

| Screen | State ID | Design source | Design node ID | Design node role | Design image | Viewport | Required regions | State controls | Reused components | Runtime fixture | Plan stage |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Home | folder-filter-populated | UX/NotesApp.fig | 0:5561 | screen-frame | design/mockup_folder-filter-populated.png | 390x844 | primary-content; state-controls; persistent-controls; system-status-bar; recent-folders; notes; tab-navigation | All Notes selected (first card, mint); Empty, Projects and Plans unselected; notes Direct and Nested; Home selected; Home, Folders and Settings enabled | None — no registered common components | home_folder_filter_populated | UI-01 |
| Home | folder-filter-plans-selected | UX/NotesApp.fig | 0:5647 | screen-frame | design/mockup_folder-filter-plans-selected.png | 390x844 | primary-content; state-controls; persistent-controls; system-status-bar; recent-folders; notes; tab-navigation | Plans selected (mint); All Notes unselected; one note Nested; Home selected; Home, Folders and Settings enabled | None — no registered common components | home_folder_filter_plans_selected | UI-02 |
| Home | folder-filter-empty-selected | UX/NotesApp.fig | 0:5608 | screen-frame | design/mockup_folder-filter-empty-selected.png | 390x844 | primary-content; state-controls; persistent-controls; system-status-bar; recent-folders; notes; tab-navigation | Empty selected (mint); All Notes unselected; note empty message "No notes yet."; Home selected; Home, Folders and Settings enabled | None — no registered common components | home_folder_filter_empty_selected | UI-03 |

## System Chrome

- Status bar height: 62 dp, as measured in the existing Home contract.
- Dim scrim states: None.

## State Details

### UI-01 — folder-filter-populated

- Requirements: `home-tab.md` FR-002 / AC-004 (restored); `note-management.md` FR-002 (folder filter).
- Entry/exit and selected controls: Home opens with All Notes selected. Tapping a folder card selects that folder (UI-02 or UI-03). Tapping All Notes returns to this state. Tab switching is unchanged.
- Primary content and deterministic values: Recent Folders strip, in order: All Notes (2 notes, selected), Empty (0 notes), Projects (2 notes), Plans (1 note). Notes section: card "Direct" with body "Direct body" (left column) and card "Nested" with body "Nested body" (right column).
- State controls: All Notes uses the approved Selected style (mint `#DDF5EC` card fill). The other folder cards use the unselected style (`#E6EAF2`). Folder cards are selectable; note cards are read-only.
- Persistent controls: read-only search row; Home, Folders and Settings tab navigation enabled; FAB row unchanged.
- Exact copy and interactions: "Recent Folders", "Notes"; "All Notes", "Empty", "Projects", "Plans"; "2 notes", "0 notes", "2 notes", "1 note"; "Direct", "Direct body", "Nested", "Nested body".
- Accessibility/responsive behavior: folder cards are 96×103 dp (48 dp minimum targets); the selected card is announced as selected; the folder strip scrolls horizontally; text wraps and scrolls with font scaling.
- Visual anchors and icon identities: slot icons by position, matching the approved strip: notebook (All Notes), lightbulb (Empty), star (Projects), heart (Plans). Note card fills follow the approved frame: Direct `#E6E3FF`, Nested `#FFFFFF`.
- Design-system exception: None.
- Pen export check: Rendered and inspected (`design/mockup_folder-filter-populated.png`); lint findings match the approved source (Fix Plan decision 4).

### UI-02 — folder-filter-plans-selected

- Requirements: `home-tab.md` FR-002 / AC-004; `note-management.md` FR-002 (a folder shows its own notes and its subfolders' notes; Plans has no subfolders, so only Nested).
- Entry/exit and selected controls: entered by tapping Plans in UI-01. Tapping All Notes returns to UI-01. Tapping Plans again keeps Plans selected.
- Primary content and deterministic values: Plans selected (mint, fourth card, "1 note"). The notes section shows only "Nested" with body "Nested body" in the left column. "Direct" is not shown.
- State controls: Plans uses the Selected style; All Notes and the other folders use the unselected style.
- Persistent controls: same as UI-01.
- Exact copy and interactions: same copy as UI-01, with the notes section limited to "Nested" and "Nested body".
- Accessibility/responsive behavior: same as UI-01.
- Visual anchors and icon identities: Plans keeps the heart icon; the note card keeps the left-column lavender fill.
- Design-system exception: None.
- Pen export check: Rendered and inspected (`design/mockup_folder-filter-plans-selected.png`); lint findings match the approved source (Fix Plan decision 4).

### UI-03 — folder-filter-empty-selected

- Requirements: `home-tab.md` FR-002 / AC-004; `home-tab.md` AC-018 (No notes) and the approved empty-notes copy.
- Entry/exit and selected controls: entered by tapping Empty in UI-01. Tapping All Notes returns to UI-01.
- Primary content and deterministic values: Empty selected (mint, second card, "0 notes"). The notes section shows no note cards and the message "No notes yet.".
- State controls: Empty uses the Selected style; All Notes and the other folders use the unselected style.
- Persistent controls: same as UI-01; the FAB row sits at y=611, as in the approved empty-notes frame.
- Exact copy and interactions: same strip copy as UI-01; "No notes yet.".
- Accessibility/responsive behavior: the empty message is announced; same touch and scroll rules as UI-01.
- Visual anchors and icon identities: Empty keeps the lightbulb icon.
- Design-system exception: None.
- Pen export check: Rendered and inspected (`design/mockup_folder-filter-empty-selected.png`); lint findings match the approved source (Fix Plan decision 4).

## Planning Handoff

Copy every Plan stage ID into `### UI State Stages` in `implementation-plan.md` (with the same reused components) and into `## UI State Verification` in `test-plan.md` (one review-capture method and one structural-check method per state).
