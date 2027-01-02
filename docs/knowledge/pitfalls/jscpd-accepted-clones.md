# Accepted duplicate-code matches (jscpd)

Look-alike code recorded as exceptions for later review.

## Standing approval

On 2027-01-02 the repository owner authorized recording remaining jscpd false positives after fixing
real duplication. For either app, inspect both sides of each match, fix duplicated logic, then rerun
the scan. Record each remaining false positive and its reason in the change's
`evidence/jscpd-exceptions-<platform>.json` and in this registry. Cite this dated standing approval
in the manifest and rerun the gate with it. Record qualifying exceptions directly for later review
without a separate approval prompt.

## Why they are not flagged again

The new-clone gate reports only matches **added** since a change's base commit, so an accepted match is
part of the baseline for every later change. It comes back only if a later change edits one of the two
blocks enough to make a new match; check this list first, and merge it if the two now do the same job.
This file is a record: the tool does not read it. The report-bound approval the gate reads is
`evidence/jscpd-exceptions-<platform>.json` in the change workspace. No `jscpd:ignore` comment or
ignore pattern is used, because either would also hide real duplication added later.

## note-editor-links (approved by the user, 2026-12-24)

| App | First | Second | Why it stays |
|---|---|---|---|
| android | `DraftMarksJson.kt:3-9` | `EditorLinkActions.kt:7-11` | Import and declaration lines that only share a shape. |
| android | `DraftSyncJson.kt:19-24` | `DraftSyncJson.kt:63-67` | Draft fields saved and read field by field; the links line sits beside marks and formulas. |
| android | `DraftSyncJson.kt:49-57` | `DraftSyncJson.kt:73-81` | Draft fields saved and read field by field; the links line sits beside marks and formulas. |
| android | `DraftStore.kt:60-66` | `DraftStore.kt:87-93` | Draft fields saved and read field by field; the links line sits beside marks and formulas. |
| android | `EditorRecovery.kt:66-71` | `EditorRecovery.kt:68-79` | Dialog enum entries: data, not logic. |
| android | `EditorScreen.kt:146-152` | `LinkPickerScreen.kt:104-110` | Compose layout of the same shape on unrelated screens (header, button, spinner or rail). |
| android | `EditorToolbar.kt:31-37` | `SettingsScreen.kt:39-45` | Compose layout of the same shape on unrelated screens (header, button, spinner or rail). |
| android | `LinkPickerScreen.kt:89-96` | `ItemActions.kt:376-379` | Compose layout of the same shape on unrelated screens (header, button, spinner or rail). |
| android | `LinkPickerScreen.kt:157-167` | `HomeScreen.kt:155-165` | Compose layout of the same shape on unrelated screens (header, button, spinner or rail). |
| android | `EditorFormulaActions.kt:8-13` | `EditorLinkActions.kt:20-25` | Import and declaration lines that only share a shape. |
| ios | `EditorDraftStore.swift:64-69` | `NoteSync.swift:75-80` | Draft fields saved and read field by field; the links line sits beside marks and formulas. |
| ios | `EditorViewModel.swift:129-138` | `EditorViewModel.swift:130-139` | Initialiser assignments of unrelated dependencies. |

Follow-up candidate: a shared loading indicator with its label for Home and the link picker.

## note-editor-checklists (approved by the user, 2026-12-24)

| App | First | Second | Why it stays |
|---|---|---|---|
| android | `DraftItemJson.kt:11-17` | `DraftLinkJson.kt:11-17` | Two draft fields with the same list shape; each checks different positions. |
| android | `DraftSyncJson.kt:51-57` | `DraftSyncJson.kt:77-83` | The pending save and the kept draft list the same fields for different records. |
| android | `DraftStore.kt:63-70` | `DraftStore.kt:91-98` | Two draft types declare the same body fields as constructor properties. |
| android | `EditorCallbacks.kt:29-34` | `MainTabsScreen.kt:157-162` | Unrelated lists of callback properties with default values. |
| ios | `EditorDraft.swift:15-21` | `NoteSync.swift:29-34` | Two draft types with memberwise initializers for the same body fields. |
| ios | `EditorDraft.swift:16-23` | `NoteSync.swift:29-36` | Two draft types with memberwise initializers for the same body fields. |
| ios | `NoteSync.swift:54-60` | `NoteSync.swift:71-77` | Two optional draft fields decoded the same way with different checks. |

## note-editor-blocks (approved by the user, 2026-12-25)

| App | First | Second | Why it stays |
|---|---|---|---|
| android | `DraftStore.kt:63-70` | `DraftStore.kt:91-98` | Two draft types declare the same body fields as constructor properties. |
| android | `EditorBlocksPanel.kt:62-71` | `EditorBlocksPanel.kt:70-79` | Block panel tile table: data, not logic. |
| android | `EditorChecklist.kt:36-41` | `EditorLinkBar.kt:41-46` | Import and declaration lines that only share a shape. |
| android | `EditorScreen.kt:159-164` | `LinkPickerScreen.kt:104-109` | Compose header layout of the same shape on unrelated screens. |
| ios | `EditorDraft.swift:15-21` | `NoteSync.swift:29-34` | Two draft types with memberwise initializers for the same body fields. |
| ios | `EditorDraft.swift:16-23` | `NoteSync.swift:29-36` | Two draft types with memberwise initializers for the same body fields. |
| ios | `AppTabsReviewPreviews.swift:81-93` | `EditorBlocksPanel.swift:38-43` | Data tables of the same shape: preview sample data and the block panel tiles. |
| ios | `AppTabsReviewPreviews.swift:82-93` | `EditorBlocksPanel.swift:41-44` | Data tables of the same shape: preview sample data and the block panel tiles. |
| ios | `BlockLook.swift:41-49` | `BlockLook.swift:42-50` | Switch cases that map each block type to its own value. |
| ios | `EditorBlocksPanel.swift:16-23` | `EditorBlocksPanel.swift:18-25` | Block panel tile table: data, not logic. |
| ios | `EditorBlocksPanel.swift:23-33` | `EditorBlocksPanel.swift:25-34` | Block panel tile table: data, not logic. |
| ios | `EditorBlocksPanel.swift:39-44` | `EditorBlocksPanel.swift:41-45` | Block panel tile table: data, not logic. |

## note-editor-code-blocks US-3 (approved by the user, 2026-12-26)

| App | First | Second | Why it stays |
|---|---|---|---|
| android | `EditorFormulaSheet.kt:54-59` | `MainTabsScreen.kt:42-48` | Import and declaration lines that only share a shape. |
| android | `LinkPickerScreen.kt:89-96` | `ItemActions.kt:376-379` | Layout of the same shape on separate controls; new only because its color lines changed. |
| android | `AppColors.kt:10-29` | `AppColors.kt:11-30` | Color token tables: parallel data lines, not logic. |
| android | `AppColors.kt:35-53` | `AppColors.kt:36-54` | Color token tables: parallel data lines, not logic. |
| android | `AppColors.kt:35-44` | `AppColors.kt:58-67` | Color token tables: parallel data lines, not logic. |
| android | `AppColors.kt:35-42` | `AppColors.kt:71-78` | Color token tables: parallel data lines, not logic. |
| android | `AppColors.kt:45-54` | `AppColors.kt:68-77` | Color token tables: parallel data lines, not logic. |
| android | `AppColors.kt:48-55` | `AppColors.kt:72-79` | Color token tables: parallel data lines, not logic. |
| android | `AppColors.kt:90-101` | `AppColors.kt:92-102` | Color token tables: parallel data lines, not logic. |
| android | `AppColors.kt:102-107` | `AppColors.kt:103-108` | Color token tables: parallel data lines, not logic. |
| android | `AppColors.kt:111-119` | `AppColors.kt:112-120` | Color token tables: parallel data lines, not logic. |
| android | `AppColors.kt:120-125` | `AppColors.kt:121-126` | Color token tables: parallel data lines, not logic. |
| ios | `AppColors.swift:5-14` | `AppColors.swift:6-15` | Color token tables: parallel data lines, not logic. |
| ios | `ThemeColors.swift:17-26` | `ThemeColors.swift:18-27` | Color token tables: parallel data lines, not logic. |
| ios | `MoveScreen.swift:77-84` | `MoveScreen.swift:198-207` | Layout of the same shape on separate controls; new only because its color lines changed. |
| ios | `SettingsScreen.swift:56-65` | `SettingsScreen.swift:82-91` | Layout of the same shape on separate controls; new only because its color lines changed. |

## iOS review previews (note-editor-code-blocks US-4, approved 2026-12-27)

93 matches, all between files in `ios/NotesTakingAppiOS/ReviewPreviews/`: fixture declarations and preview tables that
only feed screenshots. The exact pairs are in
`.scratch/2026-12-26-note-editor-code-blocks/evidence/jscpd-exceptions-ios.json`.

## mermaid-diagrams US-2 (approved by the user, 2027-01-01)

| App | First | Second | Why it stays |
|---|---|---|---|
| android | `SandboxDiagramRenderer.kt:30-38` | `SandboxCodeHighlighter.kt:35-44` | The Hilt class header that both script engines declare; the shared work is in SandboxEngine. |
| android | `EditorChecklist.kt:36-41` | `EditorLinkBar.kt:41-46` | Import and declaration lines that only share a shape. |
| android | `EditorDiagramViewer.kt:69-75` | `EditorScreen.kt:114-121` | Import and declaration lines that only share a shape. |
| ios | `AppTabsReviewPreviews.swift:195-206` | `EditorMermaidReviewPreviews.swift:105-115` | Review preview fixtures only: declarations that feed screenshots, not app logic. |
| ios | `EditorCodeReviewPreviews.swift:85-92` | `EditorMermaidReviewPreviews.swift:105-112` | Review preview fixtures only: declarations that feed screenshots, not app logic. |
| ios | `EditorFormulaReviewPreviews.swift:99-104` | `EditorMermaidReviewPreviews.swift:111-116` | Review preview fixtures only: declarations that feed screenshots, not app logic. |
| ios | `EditorFormulaReviewPreviews.swift:99-104` | `EditorMermaidReviewPreviews.swift:112-117` | Review preview fixtures only: declarations that feed screenshots, not app logic. |
| ios | `EditorFormulaReviewPreviews.swift:99-104` | `EditorMermaidReviewPreviews.swift:113-118` | Review preview fixtures only: declarations that feed screenshots, not app logic. |
| ios | `EditorFormulaReviewPreviews.swift:99-104` | `EditorMermaidReviewPreviews.swift:114-119` | Review preview fixtures only: declarations that feed screenshots, not app logic. |
| ios | `EditorFormulaReviewPreviews.swift:99-104` | `EditorMermaidReviewPreviews.swift:115-120` | Review preview fixtures only: declarations that feed screenshots, not app logic. |
| ios | `EditorFormulaReviewPreviews.swift:99-104` | `EditorMermaidReviewPreviews.swift:116-121` | Review preview fixtures only: declarations that feed screenshots, not app logic. |
| ios | `EditorFormulaReviewPreviews.swift:99-104` | `EditorMermaidReviewPreviews.swift:117-122` | Review preview fixtures only: declarations that feed screenshots, not app logic. |
| ios | `EditorFormulaReviewPreviews.swift:99-104` | `EditorMermaidReviewPreviews.swift:118-123` | Review preview fixtures only: declarations that feed screenshots, not app logic. |
| ios | `EditorFormulaReviewPreviews.swift:99-104` | `EditorMermaidReviewPreviews.swift:119-124` | Review preview fixtures only: declarations that feed screenshots, not app logic. |
| ios | `EditorFormulaReviewPreviews.swift:99-104` | `EditorMermaidReviewPreviews.swift:120-125` | Review preview fixtures only: declarations that feed screenshots, not app logic. |
| ios | `EditorFormulaReviewPreviews.swift:99-104` | `EditorMermaidReviewPreviews.swift:121-126` | Review preview fixtures only: declarations that feed screenshots, not app logic. |

## web-bookmarks US-1 (approved by the user, 2027-01-02)

| App | First | Second | Why it stays |
|---|---|---|---|
| android | `EditorBlocksPanel.kt:46-53` | `EditorBookmarkCard.kt:32-39` | Import list running into the first declaration. |
| android | `EditorFormulaSheet.kt:52-57` | `EditorRecovery.kt:63-68` | Import list running into the first declaration. |
| android | `EditorCallbacks.kt:56-61` | `MainTabsScreen.kt:167-172` | Unrelated lists of callback properties with default values. |
| android | `EditorRecovery.kt:85-101` | `EditorRecovery.kt:93-103` | Dialog enum entries: data, not logic. |
| android | `EditorBookmarkActions.kt:67-72` | `EditorLinkActions.kt:20-25` | Constructor parameters of two separate editor action holders. |


## web-bookmarks US-1 (recorded under standing user approval, 2027-01-02)

| App | First | Second | Why it stays |
|---|---|---|---|
| android | `EditorBlocksPanel.kt:46-53` | `EditorBookmarkCard.kt:32-39` | Imports followed by unrelated UI constants for panel height and card shape. |
| android | `EditorCallbacks.kt:56-61` | `MainTabsScreen.kt:167-172` | Callback declarations with empty defaults for separate editor and tab actions. |
| android | `EditorFormulaSheet.kt:52-57` | `EditorRecovery.kt:63-68` | Imports followed by unrelated declarations for a field shape and a dialog data class. |
| android | `EditorRecovery.kt:85-101` | `EditorRecovery.kt:93-103` | Overlapping enum entries that map separate dialog cases to their own string resources and test identifiers. |
| android | `EditorBookmarkActions.kt:67-72` | `EditorLinkActions.kt:20-25` | Constructor declarations that receive the same editor state callbacks for separate bookmark and link actions. |

## web-bookmarks US-2 (recorded under standing user approval, 2027-01-02)

| App | First | Second | Why it stays |
|---|---|---|---|
| android | `EditorBookmarkActions.kt:91-97` | `EditorLinkActions.kt:20-25` | Constructor parameters of two separate editor action holders. |
| ios | `AppTabsReviewPreviews.swift:195-206` | `EditorBookmarkReviewPreviews.swift:90-101` | Named SwiftUI preview declarations and their state table; capture targets that cannot be merged. |
| ios | `AppTabsReviewPreviews.swift:200-206` | `EditorBookmarkReviewPreviews.swift:97-102` | Named SwiftUI preview declarations and their state table; capture targets that cannot be merged. |
| ios | `AppTabsReviewPreviews.swift:202-208` | `EditorFormulaReviewPreviews.swift:100-106` | Named SwiftUI preview declarations and their state table; capture targets that cannot be merged. |
| ios | `AppTabsReviewPreviews.swift:202-212` | `EditorStateReviewPreviews.swift:52-62` | Named SwiftUI preview declarations and their state table; capture targets that cannot be merged. |
| ios | `EditorBookmarkReviewPreviews.swift:90-98` | `EditorCodeReviewPreviews.swift:85-92` | Named SwiftUI preview declarations and their state table; capture targets that cannot be merged. |
| ios | `EditorBookmarkReviewPreviews.swift:90-98` | `EditorLinkReviewPreviews.swift:69-76` | Named SwiftUI preview declarations and their state table; capture targets that cannot be merged. |
| ios | `EditorBookmarkReviewPreviews.swift:90-108` | `EditorMermaidReviewPreviews.swift:105-122` | Named SwiftUI preview declarations and their state table; capture targets that cannot be merged. |
| ios | `EditorBookmarkReviewPreviews.swift:97-107` | `EditorBookmarkReviewPreviews.swift:98-108` | Named SwiftUI preview declarations and their state table; capture targets that cannot be merged. |
| ios | `EditorBookmarkReviewPreviews.swift:97-102` | `EditorFormulaReviewPreviews.swift:99-104` | Named SwiftUI preview declarations and their state table; capture targets that cannot be merged. |
| ios | `EditorBookmarkReviewPreviews.swift:97-106` | `EditorMermaidReviewPreviews.swift:117-126` | Named SwiftUI preview declarations and their state table; capture targets that cannot be merged. |
| ios | `EditorBookmarkReviewPreviews.swift:97-108` | `EditorStateReviewPreviews.swift:28-39` | Named SwiftUI preview declarations and their state table; capture targets that cannot be merged. |
| ios | `EditorBookmarkReviewPreviews.swift:97-108` | `EditorStateReviewPreviews.swift:34-45` | Named SwiftUI preview declarations and their state table; capture targets that cannot be merged. |
| ios | `EditorBookmarkReviewPreviews.swift:97-108` | `EditorStateReviewPreviews.swift:40-51` | Named SwiftUI preview declarations and their state table; capture targets that cannot be merged. |
| ios | `EditorBookmarkReviewPreviews.swift:97-107` | `EditorStateReviewPreviews.swift:46-56` | Named SwiftUI preview declarations and their state table; capture targets that cannot be merged. |
