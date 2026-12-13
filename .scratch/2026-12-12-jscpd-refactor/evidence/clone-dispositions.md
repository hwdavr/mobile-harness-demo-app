# Baseline clone dispositions

Pair IDs follow the supplied baseline reports. Every row has now been reviewed against source in US-1 or US-2. The US-1 implementation is at iOS commit `80f4982`; US-2 source changes build on both platforms. Fresh post-implementation reports and pair-level dispositions are recorded below; rerun both reports after any source change.

| Platform and pair | Fragments | Planned disposition |
|---|---|---|
| android 1 | DefaultCollectionsRepository.kt:8–13 / DefaultNoteTitleRepository.kt:7–12 | Verified — retain: common imports or declarations, not duplicated behavior. |
| android 2 | DefaultCollectionsRepository.kt:17–26 / DefaultItemActionsRepository.kt:19–28 | Verified — retain: matched fragment consists of imports and a file-private logging tag, not duplicated request behavior. |
| android 3 | OnboardingScreen.kt:1–10 / FoldersTree.kt:1–10 | Verified — retained: the matched source contains common imports or declarations, not duplicated runtime behavior. |
| android 4 | OnboardingScreen.kt:3–8 / CollectionTiles.kt:6–11 | Verified — retained: the matched source contains common imports or declarations, not duplicated runtime behavior. |
| android 5 | OnboardingScreen.kt:3–8 / AppComponents.kt:4–9 | Verified — retained: the matched source contains common imports or declarations, not duplicated runtime behavior. |
| android 6 | OnboardingScreen.kt:4–10 / FoldersSheets.kt:6–12 | Verified — retained: the matched source contains common imports or declarations, not duplicated runtime behavior. |
| android 7 | OnboardingScreen.kt:32–38 / SettingsScreen.kt:31–37 | Verified — retained: the matched source contains common imports or declarations, not duplicated runtime behavior. |
| android 8 | RestoringScreen.kt:10–17 / FoldersSearchResults.kt:9–16 | Verified — retained: the matched source contains common imports or declarations, not duplicated runtime behavior. |
| android 9 | RestoringScreen.kt:11–16 / CollectionListScreen.kt:20–25 | Verified — retained: the matched source contains common imports or declarations, not duplicated runtime behavior. |
| android 10 | CollectionListScreen.kt:6–13 / CollectionTiles.kt:8–15 | Verified — retained: the matched source contains common imports or declarations, not duplicated runtime behavior. |
| android 11 | CollectionListScreen.kt:6–11 / FoldersScreen.kt:3–8 | Verified — retained: the matched source contains common imports or declarations, not duplicated runtime behavior. |
| android 12 | CollectionListScreen.kt:6–11 / HomeScreen.kt:17–22 | Verified — retained: the matched source contains common imports or declarations, not duplicated runtime behavior. |
| android 13 | CollectionTiles.kt:6–13 / AppComponents.kt:4–11 | Verified — retained: the matched source contains common imports or declarations, not duplicated runtime behavior. |
| android 14 | CollectionTiles.kt:7–13 / SettingsScreen.kt:6–12 | Verified — retained: the matched source contains common imports or declarations, not duplicated runtime behavior. |
| android 15 | FoldersSheets.kt:1–10 / SettingsScreen.kt:1–10 | Verified — retained: the matched source contains common imports or declarations, not duplicated runtime behavior. |
| android 16 | FoldersSheets.kt:4–13 / ItemActions.kt:11–20 | Verified — retained: the matched source contains common imports or declarations, not duplicated runtime behavior. |
| android 17 | FoldersSheets.kt:13–18 / ItemActions.kt:21–26 | Verified — retained: the matched source contains common imports or declarations, not duplicated runtime behavior. |
| android 18 | FoldersSheets.kt:31–38 / ItemActions.kt:44–51 | Verified — retained: the matched source contains common imports or declarations, not duplicated runtime behavior. |
| android 19 | FoldersSheets.kt:46–51 / FoldersTree.kt:25–30 | Verified — retained: the matched source contains common imports or declarations, not duplicated runtime behavior. |
| android 20 | FoldersSheets.kt:47–54 / AppComponents.kt:38–45 | Verified — retained: the matched source contains common imports or declarations, not duplicated runtime behavior. |
| android 21 | FoldersSheets.kt:54–60 / ItemActions.kt:75–81 | Verified — retained: the matched source contains common imports or declarations, not duplicated runtime behavior. |
| android 22 | FoldersSheets.kt:109–130 / ItemActions.kt:161–182 | Verified — extracted shared `SheetHeading` in `ui/components/SheetHeading.kt`, preserving text styling, alignment, and the caller supplied test tag. |
| android 23 | FoldersSheets.kt:176–188 / ItemActions.kt:340–352 | Verified — extracted shared `SheetCancelButton` in `ui/components/SheetHeading.kt`, preserving the Add sheet enabled state, item-edit saving disable state, and each caller tag. |
| android 24 | FoldersTree.kt:8–15 / FoldersScreen.kt:7–14 | Verified — retained: the matched source contains common imports or declarations, not duplicated runtime behavior. |
| android 25 | FoldersViewModel.kt:1–8 / ItemActionsViewModel.kt:1–8 | Verified — retained: the matched source contains common imports or declarations, not duplicated runtime behavior. |
| android 26 | FoldersViewModel.kt:1–8 / HomeViewModel.kt:1–8 | Verified — retained: the matched source contains common imports or declarations, not duplicated runtime behavior. |
| android 27 | FoldersViewModel.kt:20–29 / HomeViewModel.kt:15–24 | Verified — retained: the matched source contains common imports or declarations, not duplicated runtime behavior. |
| android 28 | FoldersViewModel.kt:21–29 / ItemActionsViewModel.kt:16–24 | Verified — retained: the matched source contains common imports or declarations, not duplicated runtime behavior. |
| android 29 | ItemActions.kt:4–10 / HomeScreen.kt:7–13 | Verified — retained: the matched source contains common imports or declarations, not duplicated runtime behavior. |
| android 30 | FoldersScreen.kt:4–11 / SettingsScreen.kt:8–15 | Verified — retained: the matched source contains common imports or declarations, not duplicated runtime behavior. |
| android 31 | HomeScreen.kt:23–28 / SettingsScreen.kt:13–18 | Verified — retained: the matched source contains common imports or declarations, not duplicated runtime behavior. |
| android 32 | SettingsScreen.kt:114–121 / SettingsScreen.kt:143–150 | Verified — extracted private `SettingsSection` for common card padding/surface/spacing while retaining the different Connected Apps and General section contents. |
| ios 1 | DefaultCollectionsRepository.swift:62–76 / DefaultItemActions.swift:42–56 | Verified — see the US-1 protected-grant and JSON request handling disposition above (`80f4982`). |
| ios 2 | DefaultItemActions.swift:35–56 / DefaultNoteTitleRepository.swift:31–52 | Verified — see the US-1 protected-grant and JSON request handling disposition above (`80f4982`). |
| ios 3 | NotesService.swift:211–217 / NotesService.swift:241–249 | Verified — see the US-1 protected-grant and JSON request handling disposition above (`80f4982`). |
| ios 4 | Session.swift:25–30 / NoteTitle.swift:42–47 | Verified — retained: profile sanitization is an authentication privacy boundary, while note-title sanitization belongs to note content; limits and ownership differ. |
| ios 5 | FolderCollectionsReviewPreviews.swift:39–71 / FoldersTreeReviewPreviews.swift:44–76 | Verified — shared the identical collections preview repository and empty note-title test double, preserving the collection and tree fixture outcomes. |
| ios 6 | FolderCollectionsReviewPreviews.swift:108–119 / FolderCollectionsReviewPreviews.swift:120–131 | Verified — shared each preview scene shell through its scene content property; every named preview retains its original state and fixture. |
| ios 7 | FolderCollectionsReviewPreviews.swift:108–119 / FolderCollectionsReviewPreviews.swift:132–143 | Verified — shared each preview scene shell through its scene content property; every named preview retains its original state and fixture. |
| ios 8 | FolderCollectionsReviewPreviews.swift:108–119 / FolderCollectionsReviewPreviews.swift:144–155 | Verified — shared each preview scene shell through its scene content property; every named preview retains its original state and fixture. |
| ios 9 | FolderCollectionsReviewPreviews.swift:108–119 / FolderCollectionsReviewPreviews.swift:156–167 | Verified — shared each preview scene shell through its scene content property; every named preview retains its original state and fixture. |
| ios 10 | FolderCollectionsReviewPreviews.swift:108–119 / FolderCollectionsReviewPreviews.swift:168–179 | Verified — shared each preview scene shell through its scene content property; every named preview retains its original state and fixture. |
| ios 11 | FolderCollectionsReviewPreviews.swift:108–119 / FoldersTreeReviewPreviews.swift:114–125 | Verified — shared each preview scene shell through its scene content property; every named preview retains its original state and fixture. |
| ios 12 | FolderCollectionsReviewPreviews.swift:120–131 / FoldersTreeReviewPreviews.swift:126–137 | Verified — shared each preview scene shell through its scene content property; every named preview retains its original state and fixture. |
| ios 13 | FolderCollectionsReviewPreviews.swift:132–143 / FoldersTreeReviewPreviews.swift:138–149 | Verified — shared each preview scene shell through its scene content property; every named preview retains its original state and fixture. |
| ios 14 | FolderCollectionsReviewPreviews.swift:156–167 / FolderCollectionsReviewPreviews.swift:180–191 | Verified — shared each preview scene shell through its scene content property; every named preview retains its original state and fixture. |
| ios 15 | FoldersTreeReviewPreviews.swift:30–35 / SearchReviewPreviews.swift:69–74 | Verified — consolidated identical 12/3/2 collection tile-count setup in `applyReviewTileCounts`, while each preview keeps its distinct tree fixture. |
| ios 16 | FoldersTreeReviewPreviews.swift:30–35 / SheetActionsReviewPreviews.swift:35–40 | Verified — consolidated identical 12/3/2 collection tile-count setup in `applyReviewTileCounts`, while each preview keeps its distinct tree fixture. |
| ios 17 | FoldersTreeReviewPreviews.swift:114–125 / FoldersTreeReviewPreviews.swift:150–161 | Verified — shared each preview scene shell through its scene content property; every named preview retains its original state and fixture. |
| ios 18 | FoldersTreeReviewPreviews.swift:114–125 / FoldersTreeReviewPreviews.swift:162–173 | Verified — shared each preview scene shell through its scene content property; every named preview retains its original state and fixture. |
| ios 19 | FoldersTreeReviewPreviews.swift:162–173 / FoldersTreeReviewPreviews.swift:177–189 | Verified — shared each preview scene shell through its scene content property; every named preview retains its original state and fixture. |
| ios 20 | FoldersTreeReviewPreviews.swift:162–173 / FoldersTreeReviewPreviews.swift:193–205 | Verified — shared each preview scene shell through its scene content property; every named preview retains its original state and fixture. |
| ios 21 | FoldersTreeReviewPreviews.swift:162–173 / FoldersTreeReviewPreviews.swift:210–222 | Verified — shared each preview scene shell through its scene content property; every named preview retains its original state and fixture. |
| ios 22 | HomeFolderFilterReviewPreviews.swift:45–52 / HomeFolderFilterReviewPreviews.swift:66–73 | Verified — shared the folder-filter preview content builder; selected folder identifiers, state names, and preview fixture data remain distinct. |
| ios 23 | HomeFolderFilterReviewPreviews.swift:52–59 / HomeFolderFilterReviewPreviews.swift:73–80 | Verified — shared the folder-filter preview content builder; selected folder identifiers, state names, and preview fixture data remain distinct. |
| ios 24 | HomeFolderFilterReviewPreviews.swift:59–66 / HomeFolderFilterReviewPreviews.swift:80–86 | Verified — shared the folder-filter preview content builder; selected folder identifiers, state names, and preview fixture data remain distinct. |
| ios 25 | SearchReviewPreviews.swift:71–77 / SheetActionsReviewPreviews.swift:37–43 | Verified — consolidated identical 12/3/2 collection tile-count setup in `applyReviewTileCounts`, while each preview keeps its distinct tree fixture. |
| ios 26 | SearchReviewPreviews.swift:159–172 / SearchReviewPreviews.swift:173–186 | Verified — shared the search preview content builder; each named preview preserves its mode, tab, query, loading/failure outcome, and idle-tree input. |
| ios 27 | SearchReviewPreviews.swift:159–172 / SearchReviewPreviews.swift:187–200 | Verified — shared the search preview content builder; each named preview preserves its mode, tab, query, loading/failure outcome, and idle-tree input. |
| ios 28 | SearchReviewPreviews.swift:159–172 / SearchReviewPreviews.swift:201–214 | Verified — shared the search preview content builder; each named preview preserves its mode, tab, query, loading/failure outcome, and idle-tree input. |
| ios 29 | SearchReviewPreviews.swift:159–172 / SearchReviewPreviews.swift:243–256 | Verified — shared the search preview content builder; each named preview preserves its mode, tab, query, loading/failure outcome, and idle-tree input. |
| ios 30 | SearchReviewPreviews.swift:187–200 / SearchReviewPreviews.swift:215–228 | Verified — shared the search preview content builder; each named preview preserves its mode, tab, query, loading/failure outcome, and idle-tree input. |
| ios 31 | SearchReviewPreviews.swift:187–200 / SearchReviewPreviews.swift:229–242 | Verified — shared the search preview content builder; each named preview preserves its mode, tab, query, loading/failure outcome, and idle-tree input. |
| ios 32 | SearchReviewPreviews.swift:187–200 / SearchReviewPreviews.swift:257–270 | Verified — shared the search preview content builder; each named preview preserves its mode, tab, query, loading/failure outcome, and idle-tree input. |
| ios 33 | SearchReviewPreviews.swift:201–214 / SearchReviewPreviews.swift:271–284 | Verified — shared the search preview content builder; each named preview preserves its mode, tab, query, loading/failure outcome, and idle-tree input. |
| ios 34 | SearchReviewPreviews.swift:215–228 / SearchReviewPreviews.swift:285–298 | Verified — shared the search preview content builder; each named preview preserves its mode, tab, query, loading/failure outcome, and idle-tree input. |
| ios 35 | SearchReviewPreviews.swift:229–242 / SearchReviewPreviews.swift:299–311 | Verified — shared the search preview content builder; each named preview preserves its mode, tab, query, loading/failure outcome, and idle-tree input. |
| ios 36 | FoldersViewModel.swift:337–347 / HomeViewModel.swift:156–166 | Verified — retained the short typed error conversion because Home and Folders have different repositories, result types, and independently guarded async requests; a generic helper would couple them. |
| ios 37 | HomeViewModel.swift:114–123 / HomeViewModel.swift:153–162 | Verified — addressed in US-1 by shared Home load-result conversion (`80f4982`); the distinct completion paths, selection behavior, and request identity guards remain local. |
| ios 38 | HomeViewModel.swift:127–133 / HomeViewModel.swift:166–172 | Verified — addressed in US-1 by shared Home preview publication (`80f4982`); the distinct completion paths, selection behavior, and request identity guards remain local. |
| ios 39 | FoldersSheets.swift:89–95 / ItemActionSheets.swift:133–139 | Verified — extracted shared `SheetCancelButton` in `ItemActionSheets.swift`, preserving both accessibility identifiers and the item-edit disabled state. |

## Fresh report pair dispositions — US-2 source review

Final standard jscpd reports from the post-refactor Android and iOS production sources. Scanner version and report settings are unchanged; import-only matches are retained with reasons.
### Android — 34 clones, 250 duplicated lines, 4.190%
Report SHA-256: `80e5a519a473a49a2a5b22a7cbe7a1e8fee1b313815c6365a77fa6e05adc2495`

| Pair | Fragments | Disposition |
|---|---|---|
| 1 | `DefaultCollectionsRepository.kt:8–13` / `DefaultNoteTitleRepository.kt:7–12` | Retain — the shared fragment contains only package/import declarations required by each Kotlin source file; it has no duplicated runtime behavior. |
| 2 | `DefaultCollectionsRepository.kt:17–26` / `DefaultItemActionsRepository.kt:19–28` | Retain — the shared lines are imports plus a file-private logging tag; no duplicate request behavior is present. |
| 3 | `OnboardingScreen.kt:1–10` / `FoldersTree.kt:1–10` | Retain — the shared fragment contains only package/import declarations required by each Kotlin source file; it has no duplicated runtime behavior. |
| 4 | `OnboardingScreen.kt:3–8` / `CollectionTiles.kt:6–11` | Retain — the shared fragment contains only package/import declarations required by each Kotlin source file; it has no duplicated runtime behavior. |
| 5 | `OnboardingScreen.kt:3–8` / `AppComponents.kt:4–9` | Retain — the shared fragment contains only package/import declarations required by each Kotlin source file; it has no duplicated runtime behavior. |
| 6 | `OnboardingScreen.kt:4–10` / `FoldersSheets.kt:6–12` | Retain — the shared fragment contains only package/import declarations required by each Kotlin source file; it has no duplicated runtime behavior. |
| 7 | `OnboardingScreen.kt:32–38` / `SettingsScreen.kt:31–37` | Retain — the shared fragment contains only package/import declarations required by each Kotlin source file; it has no duplicated runtime behavior. |
| 8 | `RestoringScreen.kt:10–17` / `FoldersSearchResults.kt:9–16` | Retain — the shared fragment contains only package/import declarations required by each Kotlin source file; it has no duplicated runtime behavior. |
| 9 | `RestoringScreen.kt:11–17` / `SheetHeading.kt:12–18` | Retain — the shared fragment contains only package/import declarations required by each Kotlin source file; it has no duplicated runtime behavior. |
| 10 | `RestoringScreen.kt:11–16` / `CollectionListScreen.kt:20–25` | Retain — the shared fragment contains only package/import declarations required by each Kotlin source file; it has no duplicated runtime behavior. |
| 11 | `SheetHeading.kt:4–9` / `SettingsScreen.kt:12–17` | Retain — the shared fragment contains only package/import declarations required by each Kotlin source file; it has no duplicated runtime behavior. |
| 12 | `CollectionListScreen.kt:6–13` / `CollectionTiles.kt:8–15` | Retain — the shared fragment contains only package/import declarations required by each Kotlin source file; it has no duplicated runtime behavior. |
| 13 | `CollectionListScreen.kt:6–11` / `FoldersScreen.kt:3–8` | Retain — the shared fragment contains only package/import declarations required by each Kotlin source file; it has no duplicated runtime behavior. |
| 14 | `CollectionListScreen.kt:6–11` / `HomeScreen.kt:17–22` | Retain — the shared fragment contains only package/import declarations required by each Kotlin source file; it has no duplicated runtime behavior. |
| 15 | `CollectionListScreen.kt:27–32` / `ItemActions.kt:74–79` | Retain — the shared fragment contains only package/import declarations required by each Kotlin source file; it has no duplicated runtime behavior. |
| 16 | `CollectionTiles.kt:6–13` / `AppComponents.kt:4–11` | Retain — the shared fragment contains only package/import declarations required by each Kotlin source file; it has no duplicated runtime behavior. |
| 17 | `CollectionTiles.kt:7–13` / `SettingsScreen.kt:6–12` | Retain — the shared fragment contains only package/import declarations required by each Kotlin source file; it has no duplicated runtime behavior. |
| 18 | `FoldersSheets.kt:1–10` / `SettingsScreen.kt:1–10` | Retain — the shared fragment contains only package/import declarations required by each Kotlin source file; it has no duplicated runtime behavior. |
| 19 | `FoldersSheets.kt:4–13` / `ItemActions.kt:11–20` | Retain — the shared fragment contains only package/import declarations required by each Kotlin source file; it has no duplicated runtime behavior. |
| 20 | `FoldersSheets.kt:13–18` / `ItemActions.kt:21–26` | Retain — the shared fragment contains only package/import declarations required by each Kotlin source file; it has no duplicated runtime behavior. |
| 21 | `FoldersSheets.kt:22–27` / `AppComponents.kt:20–25` | Retain — the shared fragment contains only package/import declarations required by each Kotlin source file; it has no duplicated runtime behavior. |
| 22 | `FoldersSheets.kt:31–38` / `ItemActions.kt:44–51` | Retain — the shared fragment contains only package/import declarations required by each Kotlin source file; it has no duplicated runtime behavior. |
| 23 | `FoldersSheets.kt:46–51` / `FoldersTree.kt:25–30` | Retain — the shared fragment contains only package/import declarations required by each Kotlin source file; it has no duplicated runtime behavior. |
| 24 | `FoldersSheets.kt:47–54` / `AppComponents.kt:41–48` | Retain — the shared fragment contains only package/import declarations required by each Kotlin source file; it has no duplicated runtime behavior. |
| 25 | `FoldersSheets.kt:54–59` / `ItemActions.kt:76–81` | Retain — the shared fragment contains only package/import declarations required by each Kotlin source file; it has no duplicated runtime behavior. |
| 26 | `FoldersSheets.kt:60–65` / `ItemActions.kt:87–91` | Retain — the matching code is the imports needed by both sheet files; the adjacent explanatory comment appears only once and no runtime logic is duplicated. |
| 27 | `FoldersTree.kt:8–15` / `FoldersScreen.kt:7–14` | Retain — the shared fragment contains only package/import declarations required by each Kotlin source file; it has no duplicated runtime behavior. |
| 28 | `FoldersViewModel.kt:1–8` / `ItemActionsViewModel.kt:1–8` | Retain — the shared fragment contains only package/import declarations required by each Kotlin source file; it has no duplicated runtime behavior. |
| 29 | `FoldersViewModel.kt:1–8` / `HomeViewModel.kt:1–8` | Retain — the shared fragment contains only package/import declarations required by each Kotlin source file; it has no duplicated runtime behavior. |
| 30 | `FoldersViewModel.kt:20–29` / `HomeViewModel.kt:15–24` | Retain — the shared fragment contains only package/import declarations required by each Kotlin source file; it has no duplicated runtime behavior. |
| 31 | `FoldersViewModel.kt:21–29` / `ItemActionsViewModel.kt:16–24` | Retain — the shared fragment contains only package/import declarations required by each Kotlin source file; it has no duplicated runtime behavior. |
| 32 | `ItemActions.kt:4–10` / `HomeScreen.kt:7–13` | Retain — the shared fragment contains only package/import declarations required by each Kotlin source file; it has no duplicated runtime behavior. |
| 33 | `FoldersScreen.kt:4–11` / `SettingsScreen.kt:8–15` | Retain — the shared fragment contains only package/import declarations required by each Kotlin source file; it has no duplicated runtime behavior. |
| 34 | `HomeScreen.kt:23–28` / `SettingsScreen.kt:13–18` | Retain — the shared fragment contains only package/import declarations required by each Kotlin source file; it has no duplicated runtime behavior. |

### Ios — 1 clone, 6 duplicated lines, 0.093%
Report SHA-256: `f569e5654001521d85cfc1d508974701e918df2d2f05d33c5be1fa811f19fa26`

| Pair | Fragments | Disposition |
|---|---|---|
| 1 | `Session.swift:25–30` / `NoteTitle.swift:42–47` | Retain — profile sanitization enforces the authentication privacy boundary, while note-title sanitization belongs to note content; ownership and limits differ. |

### Rename-tolerant new-clone gate review

- Android: PASS — zero new code clones since app commit `f2dd639`; import-only matches are excluded by the existing gate rule.
- iOS: the gate reports four renamed windows since app commit `80f4982`, all in mandatory named review-preview declarations:
  1. `FolderCollectionsReviewPreviews.swift:189–197` / `FolderCollectionsReviewPreviews.swift:191–198` (9 lines; overlapping windows).
  2. `FolderCollectionsReviewPreviews.swift:191–196` / `OnboardingReviewPreviews.swift:85–90` (6 lines).
  3. `FolderCollectionsReviewPreviews.swift:191–196` / `OnboardingReviewPreviews.swift:90–95` (6 lines).
  4. `SearchReviewPreviews.swift:172–177` / `SearchReviewPreviews.swift:177–182` (6 lines).
- Review: each match is repeated `#Preview` declaration structure. The distinct preview names and state values are compile-time capture targets; the gate normalizes identifiers and literals, so these declarations compare as clones. Shared preview scenes, factories, and fixture setup have been extracted. Removing or dynamically generating declarations would break named capture targets, and adding no-op syntax would only game the scanner. No repeated production view or fixture implementation remains in these matches.
- The final rename-tolerant report is preserved at `evidence/final-jscpd/ios-jscpd-new-clones.json`, raw SHA-256 `e11e74147323a4311ed6233703f25aecbed90044925f42af4e2c529f44fa7846`; canonical report-content SHA-256 (excluding only `statistics.detectionDate`) `1149ede2fa2f96fad970497d1dccacb11bf15113ff6280ec2a62c3fc52145a06`.
- Disposition for the four iOS gate matches: user approved on 2026-12-12 as unavoidable required preview declarations. The exact set is bound to platform, resolved base commit, canonical report-content hash, clone fingerprints, and reasons in `evidence/jscpd-exceptions-ios.json`. The gate still scans and rejects any report or clone-set change. No suppression, ignore pattern, threshold change, or baseline change is applied.
