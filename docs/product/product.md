# Product — Notes App (Android & iOS)

Capability index and lifecycle tracker for the notes app. The Android app lives in
`android/` and the iOS app in `ios/`; both share this tracker,
`docs/product/requirements/`, and `sharedContracts/`.

*Document last updated: 2026-12-26*

| Section | Purpose |
|---------|---------|
| [Harness Feature Tracker](#harness-feature-tracker) | **Lifecycle source of truth** for every feature and bug-fix workspace. |

## Harness Feature Tracker

This table is the single lifecycle source of truth for every tracked feature and bug fix, in every execution mode and on both platforms. Agents must run `bash harness/scripts/check-feature-lifecycle.sh` before selecting work and after every tracker transition.

Lifecycle rules:

- Every feature or bug fix uses one stable dated workspace, `.scratch/<YYYY-MM-DD>-<feature-id>/`, for its entire lifecycle. Its specification is the feature block in `docs/product/requirements/<capability>.md`.
- Use only: `Planning`, `Awaiting specification approval`, `Awaiting implementation approval`, `In Progress`, `Blocked`, `To be reviewed`, `To be fixed`, `To be human reviewed`, or `Complete`.
- **Standard mode** (`standard-change`; `intent.md` with `**Mode**: standard`): the row is added at `In Progress` when `intent.md` is approved. `Complete` requires that `intent.md` to be `Archived` (development verified; post-merge acceptance is separate). Fast-mode changes (`quick-change`) get no row.
- **Single-change workspace** (bug fix, API contract update, or a legacy single-lane feature; no `feature_list.json`): its workflow moves the row to `In Progress` on plan approval and finishes it in the same session. `Complete` requires the workspace `summary.md`.
- **Sliced lane** (rigorous mode: one or more user stories; `feature_list.json`): `harness-planning` leaves the row at `Awaiting implementation approval` on plan approval; `sliced-lane-generator` moves it to `In Progress` and runs the slices. `To be reviewed`, `To be fixed`, `To be human reviewed`, and `Complete` require every slice in `feature_list.json` to be `passing`.
- `To be fixed` is set by the Evaluator when its verdict is Revise or Block (a blocking finding or failed hard gate); the Generator then resolves every blocking Code Review and Test Review finding in the workspace `review.md` before transitioning to `To be human reviewed`.
- The Markdown link label and target must both resolve to that exact `.scratch/` workspace.
- Several features may be `In Progress` at once when their workspaces and files do not overlap; record a dependency on another row as `Blocked` with the reason.
- Name the affected platform(s) (`Android`, `iOS`, or `Android + iOS`) in the Notes column.

<!-- HARNESS_TRACKER_START -->
| ID | Feature | Workspace | Status | Updated | Notes |
|---|---|---|---|---|---|
| onboarding-authentication | Onboarding and Authentication | [.scratch/2026-11-30-onboarding-authentication/](../../.scratch/2026-11-30-onboarding-authentication/) | Complete | 2026-12-06 | Android + iOS. Implementation plan approved 2026-12-01; sliced lane US-1 and US-2 passing (documented exceptions in summary.md). Marked complete by the user on 2026-12-06 without a separate review pass; spec deltas archived into the living requirements 2026-12-06. |
| sample-tabs | Sample tab experience | [.scratch/2026-11-30-sample-tabs/](../../.scratch/2026-11-30-sample-tabs/) | Complete | 2026-12-01 | Android + iOS. Temporary launch experience with static sample content. |
| home-recent-previews | Home recent folders and note previews | [.scratch/2026-12-04-home-recent-previews/](../../.scratch/2026-12-04-home-recent-previews/) | Complete | 2026-12-06 | Android + iOS. US-1 and US-2 pass; all 12 Home states are approved. Final test, requirement, and install evidence is in summary.md. Marked complete by the user on 2026-12-06 without a separate review pass. |
| fix-home-preview-rendering | Home preview rendering corrections | [.scratch/2026-12-05-fix-home-preview-rendering/](../../.scratch/2026-12-05-fix-home-preview-rendering/) | Complete | 2026-12-06 | Android + iOS. Implementation, UI verification, testing, Code Quality Fix (no lint exception) and Install recorded. First independent review said Revise; its code finding was fixed, and the user accepted the remaining test-review gaps as unchanged parent-feature behavior on 2026-12-06. |
| fix-home-folder-filter | Home All Notes card and folder note filter | [.scratch/2026-12-05-fix-home-folder-filter/](../../.scratch/2026-12-05-fix-home-folder-filter/) | Complete | 2026-12-06 | Android + iOS. Restores home-tab FR-002: All Notes as the first, selected card and folder note filtering. Fix Plan and design approved 2026-12-05; independent review PASS 2026-12-06 after test fixes (android `afaf888`, ios `6b9e158`). |
| home-selected-folder-border-title | Home selected folder border and notes heading | [.scratch/2026-12-06-home-selected-folder-border-title/](../../.scratch/2026-12-06-home-selected-folder-border-title/) | Complete | 2026-12-06 | Android + iOS. Standard mode; intent, spec delta, and frames approved 2026-12-06. Builds on the committed fix-home-folder-filter code. Verified and archived 2026-12-06; committed in both apps. |
| android-device-tests | Repair Android device tests and the suite crash | [.scratch/2026-12-06-android-device-tests/](../../.scratch/2026-12-06-android-device-tests/) | Complete | 2026-12-06 | Android. Standard mode (test code only); approved 2026-12-06 after the edits were made. 56/56 device tests; archived with no requirement delta. |
| lint-gates-green | Make the lint gates pass in both apps | [.scratch/2026-12-06-lint-gates-green/](../../.scratch/2026-12-06-lint-gates-green/) | Complete | 2026-12-06 | Android + iOS. Standard mode; intent approved 2026-12-06. detekt, ktlintCheck and swiftlint exit 0; builds and tests pass. Committed in both apps. |
| archive-home-note-option | Archive a note from the Home note options sheet | [.scratch/2026-12-07-archive-home-note-option/](../../.scratch/2026-12-07-archive-home-note-option/) | Complete | 2026-12-08 | Android + iOS. Standard mode. Intent and FR-009 to FR-011 approved by the user 2026-12-08. Archive calls the existing `deleteItem` operation (`DELETE /v1/items/{itemID}`, server name Archive); no contract change. Implemented, tested and archived 2026-12-08; UI approved by the user. Self-review passed with non-blocking findings recorded; completion checks pass on both platforms. iOS coverage 89.41% with the Auth0 package excluded by `--exclude-target-if-present`. Not committed. |
| folder-collections | Folders tab collection counts and lists | [.scratch/2026-12-09-folder-collections/](../../.scratch/2026-12-09-folder-collections/) | Complete | 2026-12-09 | Android + iOS. Standard mode. Verified, UI states approved 2026-12-09; ready for code review. |
| folders-tree-sheets | Folders tab notes tree and bottom sheets | [.scratch/2026-12-09-folders-tree-sheets/](../../.scratch/2026-12-09-folders-tree-sheets/) | Complete | 2026-12-09 | Android + iOS. Standard mode. Intent, spec deltas and 10 UI states approved by the user 2026-12-09. Real read-only tree, Add sheet creating folders and notes, disabled actions sheets. Verified on both apps; ready for code review. |
| sheet-actions | Enable the remaining Home and Folders sheet actions | [.scratch/2026-12-09-sheet-actions/](../../.scratch/2026-12-09-sheet-actions/) | Complete | 2026-12-10 | Android + iOS. Standard mode. Intent, spec deltas and 15 UI states approved by the user 2026-12-09. Favorite, rename, folder description, move (full-screen picker) and archive-from-Folders; Home sheet restyled to the Folders style. Implemented, tested, approved and archived 2026-12-10; self-reviewed. |
| home-folders-search | Search bar on the Home and Folders tabs | [.scratch/2026-12-10-home-folders-search/](../../.scratch/2026-12-10-home-folders-search/) | To be reviewed | 2026-12-10 | Android + iOS. Rigorous mode (user requested harness-planning). Specification and design approved 2026-12-10; implementation plan approved 2026-12-10. Home FR-003 modified (full note body) and FR-015 added; Folders FR-016 added. |
| jscpd-refactor | Reduce reported duplication | [.scratch/2026-12-12-jscpd-refactor/](../../.scratch/2026-12-12-jscpd-refactor/) | To be human reviewed | 2026-12-13 | Android + iOS. Independent evaluation: Accept, 5.0 / 5; all 5 in-scope findings resolved and reverified. Note Sharing AC-014/015 and AC-016 remain separate unverified follow-up gaps under the approved scope amendment. Four iOS preview windows retain report-bound user-approved exceptions. |
| note-editor | Note editor and bottom toolbar | [.scratch/2026-12-13-note-editor/](../../.scratch/2026-12-13-note-editor/) | Complete | 2026-12-19 | Android + iOS. Rigorous mode; plan approved; US-1 and US-2 pass. US-2 evaluation: Revise, 3.4/5; fix pass applied, 5/7 findings fixed (2 waived by user: Won't fix — see note). Human review completed by the user 2026-12-19 with no issues; spec deltas archived into the living requirements 2026-12-19. |
| note-editor-formatting | Note editor formatting toolbar | [.scratch/2026-12-19-note-editor-formatting/](../../.scratch/2026-12-19-note-editor-formatting/) | To be reviewed | 2026-12-20 | Android + iOS. Rigorous mode (user confirmed). Three stories: US-1 Editor status and loading, US-2 Format text, US-3 Undo and redo. Specification amended (skeleton title bar; read-only and unsupported in the top-bar status) and re-approved by the user 2026-12-19; UX Design revision next. Formulas and links (FR-005–FR-008) are a separate later change. Implementation plan approved by the user 2026-12-19 (decisions 1–4); US-1 and US-2 verified. US-3 Undo and redo is next. |
| note-editor-formulas | Inline formulas in notes | [.scratch/2026-12-20-note-editor-formulas/](../../.scratch/2026-12-20-note-editor-formulas/) | Complete | 2026-12-23 | Android + iOS. Standard mode (user override). Independent review: approved with risks; no fully clean Android API 29 device run. Scope excludes `\ll` and `\gg`. Follow-ups in the workspace's `evidence/current-workflow.md`. |
| fix-editor-unfinished-word | Insert and Undo while a word is unfinished | [.scratch/2026-12-24-fix-editor-unfinished-word/](../../.scratch/2026-12-24-fix-editor-unfinished-word/) | Complete | 2026-12-24 | Android. Standard-mode bug fix, delivered 2026-12-24. Bold and other marks mid-word, and iOS, not checked. |
| formula-sheet-preview | Formula sheet with live preview | [.scratch/2026-12-24-formula-sheet-preview/](../../.scratch/2026-12-24-formula-sheet-preview/) | Complete | 2026-12-24 | Android + iOS. Standard mode. Plan, design and built screens approved 2026-12-24. |
| note-editor-links | Internal note links | [.scratch/2026-12-24-note-editor-links/](../../.scratch/2026-12-24-note-editor-links/) | Complete | 2026-12-24 | Android + iOS. Standard mode. Intent, spec deltas and 9 UI states approved by the user 2026-12-24. |
| note-editor-checklists | Checklists in notes | [.scratch/2026-12-24-note-editor-checklists/](../../.scratch/2026-12-24-note-editor-checklists/) | Complete | 2026-12-24 | Android + iOS. Standard mode. Intent, spec deltas and 3 UI states approved by the user 2026-12-24. |
| note-editor-blocks | Headings, lists and other basic blocks | [.scratch/2026-12-25-note-editor-blocks/](../../.scratch/2026-12-25-note-editor-blocks/) | Complete | 2026-12-25 | Android + iOS. Standard mode. Intent, spec deltas and 6 UI states approved by the user 2026-12-25. |
| note-editor-code-blocks | Code blocks in notes, and dark mode | [.scratch/2026-12-26-note-editor-code-blocks/](../../.scratch/2026-12-26-note-editor-code-blocks/) | To be human reviewed | 2026-12-28 | Android + iOS. Rigorous mode (third-party highlighting library; editor body architecture). Four stories (code, highlighting, dark theme, theme choice). Specification, design and implementation plan approved by the user 2026-12-26; sliced lane, US-1 to US-4 implemented. Independent review 2026-12-27: Revise, 6 blocking and 10 optional findings (`review.md`). Fix pass applied; 6/6 findings fixed. |
| mermaid-diagrams | Mermaid diagrams in notes | [.scratch/2027-01-01-mermaid-diagrams/](../../.scratch/2027-01-01-mermaid-diagrams/) | To be reviewed | 2027-01-01 | Android + iOS. Rigorous mode requested by user. Specification and revised OpenPencil design approved on 2027-01-01. Implementation plan (bundled Mermaid 13.0.0, native drawing) approved by the user 2027-01-01; sliced lane; US-1 (author and preserve) and US-2 (view, inspect and share) passing on both platforms 2027-01-01; requirements reconciled; awaiting independent review. |
| web-bookmarks | Web bookmarks in notes | [.scratch/2027-01-01-web-bookmarks/](../../.scratch/2027-01-01-web-bookmarks/) | Awaiting implementation approval | 2027-01-01 | Android + iOS. Rigorous mode for URL handling, public HTTPS page details and external browser handoff. Specification approved by the user 2027-01-01; 15-screen design approved 2027-01-02. Implementation plan approved 2027-01-02; sliced lane, US-1 is next. |
<!-- HARNESS_TRACKER_END -->

## Capability Index

Each delivered capability is listed here; its requirements live in `requirements/`.

| Capability | Requirements |
|---|---|
| AI Summarization | [ai-summarization.md](requirements/ai-summarization.md) |
| App Navigation and Settings | [app-navigation-and-settings.md](requirements/app-navigation-and-settings.md) |
| Authentication and Session Persistence | [authentication.md](requirements/authentication.md) |
| Charts | [charts.md](requirements/charts.md) |
| Code Blocks | [code-blocks.md](requirements/code-blocks.md) |
| Comments and Mentions | [comments-and-mentions.md](requirements/comments-and-mentions.md) |
| Debug UI Automation | [debug-ui-automation.md](requirements/debug-ui-automation.md) |
| Developer Runtime API Routing | [developer-runtime-api-routing.md](requirements/developer-runtime-api-routing.md) |
| Document Blocks | [document-blocks.md](requirements/document-blocks.md) |
| Emoji | [emoji.md](requirements/emoji.md) |
| Folders and Collections | [folders-and-collections.md](requirements/folders-and-collections.md) |
| Folders Tab | [folders-tab.md](requirements/folders-tab.md) |
| Home Tab | [home-tab.md](requirements/home-tab.md) |
| Mermaid Diagrams | [mermaid-diagrams.md](requirements/mermaid-diagrams.md) |
| Note Editor | [note-editor.md](requirements/note-editor.md) |
| Note Export | [note-export.md](requirements/note-export.md) |
| Note Management | [note-management.md](requirements/note-management.md) |
| Note Sharing & Access Control | [note-sharing.md](requirements/note-sharing.md) |
| Notion Notes | [notion-notes.md](requirements/notion-notes.md) |
| Onboarding | [onboarding.md](requirements/onboarding.md) |
| Settings Tab | [settings-tab.md](requirements/settings-tab.md) |
| Tables | [tables.md](requirements/tables.md) |
| Voice Notes | [voice-notes.md](requirements/voice-notes.md) |
| Web Bookmarks | [web-bookmarks.md](requirements/web-bookmarks.md) |
