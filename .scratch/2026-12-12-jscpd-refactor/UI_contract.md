# UI Contract — jscpd refactor (draft preservation inventory)

**Project design system**: `docs/product/design_system.md`  
**Related spec**: `intent.md` and existing capability requirements  
**Reference status**: Approved — user, 2026-12-12

## Research Decisions

- User approved the current designs in `evidence/design-reference-comparison.html` on 2026-12-12. Approval does not resolve font substitution, shared node IDs, incomplete coverage or the full UX gates.

- Approved intent declares UI scope Yes: preserve existing states, interactions and appearance. This remains an incomplete preservation inventory, not a proposal for changed behavior.
- Sources: supplied `.scratch/jscpd/android/jscpd-report.json` and `.scratch/jscpd/ios/jscpd-report.json`; prior approved feature contracts cited per state; corresponding Android screen files and iOS review previews. The visual sample maps to Android sheet, folder tree, Home rename, and Settings code and iOS sheet and preview fixture changes. Import-only matches are not treated as visual findings.
- Selected design mappings use current `UX/NotesApp.fig` frame exports and fresh layout extraction. Existing runtime screenshots remain regression evidence, not design references.
- Editable inputs shown in the selected sample retain their historical keyboard policies in the IME table.
- Design-system exceptions: no new exception approved. Component registries are empty.
- Skill interface unavailable; read `ux-design` and `ui-design-tool` in full. Design-tool execution is gated on a passing inventory.

## Screen States

The contract samples nine states that exercise the actionable UI clone families: a selected Home filter, the Folders tree, add sheet entry and failure, enabled folder actions, rename failure, Home rename, Folders search idle, and signed-in Settings. Existing automated regression tests continue to cover the remaining journeys and outcomes. This visual sample limits comparison work while retaining functional coverage. It is the complete scope of visual review for this refactor.

| Screen | State ID | Design source | Design node ID | Design node role | Design image | Viewport | Required regions | State controls | Reused components | Runtime fixture | Plan stage |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Home | folder-border-populated | UX/NotesApp.fig | 0:5556 | screen-frame | design/mockup_folder-border-populated.png | 390x844 | primary-content; state-controls; persistent-controls; system-status-bar; recent-folders; notes; tab-navigation | All Notes selected (mint, green border); Empty, Projects and Plans unselected; heading "Notes"; Home selected; Home, Folders and Settings enabled | None — platform registries empty | home_folder_filter_populated | UI-007 |
| Folders | folders-tree-ready | UX/NotesApp.fig | 0:6694 | screen-frame | design/mockup_folders-tree-ready.png | 390x844 | primary-content; state-controls; persistent-controls | tiles enabled; folder rows with chevron, more and add; note rows with more only; Shared stays sample | None — platform registries empty | folders-tree-ready-fixture | UI-017 |
| Folders | folders-add-name-folder | UX/NotesApp.fig | 0:7585 | screen-frame | design/mockup_folders-add-name-folder.png | 390x844 | primary-content; state-controls; persistent-controls; scrim; sheet | name field; Cancel; Create | None — platform registries empty | folders-add-name-folder-fixture | UI-022 |
| Folders | folders-add-name-failed | UX/NotesApp.fig | 0:7957 | screen-frame | design/mockup_folders-add-name-failed.png | 390x844 | primary-content; state-controls; persistent-controls; scrim; sheet | name field with entered name; inline error; Cancel; Retry | None — platform registries empty | folders-add-name-failed-fixture | UI-024 |
| Folders | folders-folder-actions-enabled | UX/NotesApp.fig | 0:8547 | screen-frame | design/mockup_folders-folder-actions-enabled.png | 390x844 | primary-content; state-controls; persistent-controls; scrim; sheet | folder heading; Add to favorites, Move to, Description, Rename, Archive all enabled | None — platform registries empty | folders-folder-actions-enabled-fixture | UI-027 |
| Folders | folders-rename-failed | UX/NotesApp.fig | 0:9339 | screen-frame | design/mockup_folders-rename-failed.png | 390x844 | primary-content; state-controls; persistent-controls; scrim; sheet | name field with entered name; inline error; Cancel; Retry | None — platform registries empty | folders-rename-failed-fixture | UI-031 |
| Home | home-rename-sheet | UX/NotesApp.fig | 0:10152 | screen-frame | design/mockup_home-rename-sheet.png | 390x844 | primary-content; state-controls; persistent-controls; scrim; sheet | name field filled with current title; Cancel; Save | None — platform registries empty | home-rename-sheet-fixture | UI-040 |
| Folders | folders-search-idle | UX/NotesApp.fig | 0:11382 | screen-frame | design/mockup_folders-search-idle.png | 390x844 | primary-content; state-controls; persistent-controls | search field empty with placeholder, no clear button; tiles, tree and Shared as delivered | None — platform registries empty | folders-search-idle-fixture | UI-048 |
| Settings | signed-in-account | UX/NotesApp.fig | 0:4756 | screen-frame | design/mockup_signed-in-account.png | 390x844 | primary-content; state-controls; persistent-controls; system-status-bar; settings-header; account-card; account-identity; session-action; tab-navigation | Settings selected. The Account row shows distinct name and email. Sign out and all tabs enabled. | None — platform registries empty | auth_settings_signed_in | UI-058 |

## Equivalent preview names

The following iOS review previews use pairwise identical view, fixture, selected folder, controls and viewport. Preserve all six named previews and verify each alias against its canonical state; these are three visual states, not six.

| Preview alias | Canonical state |
|---|---|
| folder-filter-populated | folder-border-populated |
| folder-filter-plans-selected | folder-border-plans-selected |
| folder-filter-empty-selected | folder-border-empty-selected |

## System Chrome

- Status bar height: Pending measurement against current design.
- Dim scrim states: rows specifying scrim above.

## IME State Coverage
| Screen | Input tag | Window viewport | Keyboard closed state | Keyboard open state | Dismissed state | Layout policy | Keyboard behavior | Required visible tags |
|---|---|---|---|---|---|---|---|---|
| Folders | folders_add_name_field | 390x844 | folders-add-name-folder | instrumented-only | folders-add-name-folder | resize | sheet-stays-open | folders_add_name_field; folders_add_create; folders_add_cancel |
| Folders | sheet_rename_field | 390x844 | folders-rename-failed | instrumented-only | folders-rename-failed | resize | sheet-stays-open | sheet_rename_field; sheet_save; sheet_cancel |
## State Details

### UI-007 — folder-border-populated

- Prior approved contract: `.scratch/2026-12-06-home-selected-folder-border-title/UI_contract.md` (state `folder-border-populated`; details, interactions, copy and accessibility there).
- Historical reference to verify: `UX/NotesApp.fig`, node `0:5561`, image `.scratch/2026-12-06-home-selected-folder-border-title/design/mockup_folder-border-populated.png`. Pending inspection and current-source/layout validation.
- Design-system exception: See prior approved contract.
- Pen export check: Pending.

### UI-017 — folders-tree-ready

- Prior approved contract: `.scratch/2026-12-09-folders-tree-sheets/UI_contract.md` (state `folders-tree-ready`; details, interactions, copy and accessibility there).
- Historical reference to verify: `UX/NotesApp.fig`, node `0:6694`, image `.scratch/2026-12-09-folders-tree-sheets/design/mockup_folders-tree-ready.png`. Pending inspection and current-source/layout validation.
- Design-system exception: See prior approved contract.
- Pen export check: Pending.

### UI-022 — folders-add-name-folder

- Prior approved contract: `.scratch/2026-12-09-folders-tree-sheets/UI_contract.md` (state `folders-add-name-folder`; details, interactions, copy and accessibility there).
- Historical reference to verify: `UX/NotesApp.fig`, node `0:7585`, image `.scratch/2026-12-09-folders-tree-sheets/design/mockup_folders-add-name-folder.png`. Pending inspection and current-source/layout validation.
- Design-system exception: See prior approved contract.
- Pen export check: Pending.

### UI-024 — folders-add-name-failed

- Prior approved contract: `.scratch/2026-12-09-folders-tree-sheets/UI_contract.md` (state `folders-add-name-failed`; details, interactions, copy and accessibility there).
- Historical reference to verify: `UX/NotesApp.fig`, node `0:7957`, image `.scratch/2026-12-09-folders-tree-sheets/design/mockup_folders-add-name-failed.png`. Pending inspection and current-source/layout validation.
- Design-system exception: See prior approved contract.
- Pen export check: Pending.

### UI-027 — folders-folder-actions-enabled

- Prior approved contract: `.scratch/2026-12-09-sheet-actions/UI_contract.md` (state `folders-folder-actions-enabled`; details, interactions, copy and accessibility there).
- Historical reference to verify: `UX/NotesApp.fig`, node `0:8547`, image `.scratch/2026-12-09-sheet-actions/design/mockup_folders-folder-actions-enabled.png`. Pending inspection and current-source/layout validation.
- Design-system exception: See prior approved contract.
- Pen export check: Pending.

### UI-031 — folders-rename-failed

- Prior approved contract: `.scratch/2026-12-09-sheet-actions/UI_contract.md` (state `folders-rename-failed`; details, interactions, copy and accessibility there).
- Historical reference to verify: `UX/NotesApp.fig`, node `0:9339`, image `.scratch/2026-12-09-sheet-actions/design/mockup_folders-rename-failed.png`. Pending inspection and current-source/layout validation.
- Design-system exception: See prior approved contract.
- Pen export check: Pending.

### UI-040 — home-rename-sheet

- Prior approved contract: `.scratch/2026-12-09-sheet-actions/UI_contract.md` (state `home-rename-sheet`; details, interactions, copy and accessibility there).
- Historical reference to verify: `UX/NotesApp.fig`, node `0:10152`, image `.scratch/2026-12-09-sheet-actions/design/mockup_home-rename-sheet.png`. Pending inspection and current-source/layout validation.
- Design-system exception: See prior approved contract.
- Pen export check: Pending.

### UI-048 — folders-search-idle

- New complete frame based on the approved Folders tree design. User approved the candidate on 2026-12-12.
- Prior approved contract: `.scratch/2026-12-10-home-folders-search/UI_contract.md` (state `folders-search-idle`; details, interactions, copy and accessibility there).
- Historical reference to verify: `UX/NotesApp.fig`, node `0:6694`, image `.scratch/2026-12-10-home-folders-search/design/mockup_folders-search-idle.png`. Pending inspection and current-source/layout validation.
- Design-system exception: See prior approved contract.
- Pen export check: Pending.

### UI-058 — signed-in-account


- Prior approved reference: `.scratch/2026-11-30-onboarding-authentication/UI_contract.md` (2026-12-01); node `0:4761`, historical image `design/approved/mockup_settings_signed_in.png`. Current source, export and layout pending inspection.
- Pen export check: Pending.

## Unresolved inventory and reference gaps

- Report findings include import-only matches; disposition is not yet established. The selected contracts cover reported Home, Folders, collection, action-sheet, search and iOS named preview families; completeness against every actionable pair remains unverified.
- IME rows are inherited, not current runtime evidence; Home rename field tags match both current implementations; keyboard behavior and distinct platform runtime evidence need reconciliation. No keyboard frame or variant has been generated.
- Historical source node existence, exported images, current layout hashes and any state changes since prior approval have not been verified. Status bar size and exact per-state copy/interaction must be reconciled before the inventory gate can pass.
