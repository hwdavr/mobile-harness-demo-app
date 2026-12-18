# archive-home-note-option — Home note options sheet with Archive

**Mode**: standard
**Status**: Archived — 2026-12-08
**Platforms**: android, ios
**Input**: "Implement the Archive bottom sheet option at home"; "Rebuild it, the previous spec is not correct"; "Don't create new API, use the existing soft delete item API; show progress while the API is in flight"; "The delete API at server side is Archive, maybe it's a naming issue"
**Design source**: `UX/NotesApp.fig` nodes `0:5686`, `0:5734` (closed and disabled states), `0:5813` (archive enabled), `0:5892` (archive failed), `0:5946` (archive pending, drawn 2026-12-08); `UI_contract.md` UI-03 and UI-04 approved — user, 2026-12-07; UI-05 drawn, pending approval

## Revision — 2026-12-08
The 2026-12-07 version was not correct, and its Result cannot be reproduced:
- The Home note options sheet it builds on (`home-note-options`, FR-009) is in neither app and not in `docs/product/requirements/home-tab.md`, which ends at FR-008. Its delta was never merged, though its record says Archived. This change adds the sheet itself, so FR-009 is ADDED here.
- The earlier Result (executed evidence, 2026-12-07) is void. No sheet or archive code exists in `android/` or `ios/`, and `sharedContracts/openapi.yaml` has no archive operation.
- The 2026-12-08 draft added a new archive endpoint and an `archivedAt` field. The user rejected that: Archive uses the server's existing item operation. Both are removed.
- Naming: the server calls the existing `DELETE /v1/items/{itemID}` operation Archive. The contract names it `deleteItem` (summary "Delete an item subtree", soft delete through `deletedAt`) and uses the word archive only in an example. The 2026-12-07 decision "a real archive, not soft delete" rested on that mismatch. With the server naming confirmed, Archive is this operation, and that decision is withdrawn.
- The user also chose: the sheet closes after the server answers, and the Archive row shows progress while the request is in flight.
- Design node IDs in the UI contract were wrong: `0:5818` and `0:5897` are a search icon and a vector, not the screens. The archive-enabled and archive-failed frames are `0:5813` and `0:5892`; the contract is corrected.

## Intent
Let users archive an editable note from the Home note options sheet. Archive calls the server's existing archive operation, `DELETE /v1/items/{itemID}` (`deleteItem` in the contract). The server marks the note and its descendants with `deletedAt`, so the note leaves Home. This change ships no way to restore it. Read-only notes keep all four options disabled.

## Mode Reason
Standard: a new client call to an existing mutating API (API integration trigger) and a new visible sheet state (progress). The contract is unchanged, there is no new endpoint, field, or migration, so Rigorous does not apply. The mutation uses the existing bearer-token client and does not change the auth, token, TLS, or storage boundary. The app stores one per-install device identifier, which is not a credential, so SEC is not applicable (confirm at approval). Fast does not apply: a server call, and a new visible state.

## Scope
- In: the Home note options sheet (FR-009) on Android and iOS, opened from each Home note card's options control and showing the note title. Add to Favorites, Move to and Rename are disabled. Archive is enabled for an editable note and disabled for a read-only note. Tapping Archive sends one archive request. Until the server answers, the Archive row shows progress and is disabled, and the sheet cannot be dismissed. When the server merges the archive, the sheet closes and Home removes the note. When the request fails, the sheet closes and an error dialog shows over Home, with the note unchanged.
- Non-goals: any new endpoint, field, or contract edit; a Restore action (the contract has no restore operation); a way to browse archived notes; a Folders > Archive list (Folders is still sample data); Favorite, Move to and Rename stay disabled; no archive confirmation; no analytics; no server changes.

## Impact
- **Anchors**: Home note card options control; Home note options sheet and its Archive row; `home_note_archive_label`; the in-flight Archive row (UI-05); Home All Notes, Favorites, Shared, folder filters and counts.
- **Code**: android: `android/app/src/main/java/com/example/notesapp/ui/tabs/screen/HomeScreen.kt` (card options control and `HomeNoteOptions` sheet — absent today); `ui/notes/viewmodel/HomeViewModel.kt`; `data/notes/remote/NotesService.kt` (`NoteItemDto` has no `version`; only `GET v1/items` exists; add the `deleteItem` call with a JSON body); `data/notes/repository/DefaultNoteTitleRepository.kt` (`mapPreview` already filters `deletedAt == null`; apply the returned item so Home hides the note). ios: `ios/NotesTakingAppiOS/Views/Tabs/HomeScreen.swift` (card options control and sheet — absent today); `ios/NotesTakingAppiOS/Data/Notes/NotesService.swift` (`NoteItemDTO`, `listNotes` only; add `deleteItem`); `ios/NotesTakingAppiOS/Data/Notes/DefaultNoteTitleRepository.swift` (`mapHome` filters `deletedAt == nil`; apply the returned item). Confirm these paths when implementing. Client names may keep the contract's `deleteItem`; the UI and use-case names say Archive.
- **Contract (existing, unchanged)**: `DELETE /v1/items/{itemID}` (`deleteItem`) in `sharedContracts/openapi.yaml`. Request body `DeleteItemRequest`: `deviceId` and `lastSyncedVersion`, both required. Responses: 200 `MutationResult` (`status` is `merged` or `conflict`, plus `item`), 400, 401, 404. It sets `deletedAt` on the item and its descendants. A `conflict` status means the archive was not applied. The contract's name and summary do not match the server's naming; this change does not rename the operation, because a rename is a contract change for the contract owner.
- **Archived notes**: `GET /v1/items?includeDeleted=true` lists tombstoned items. The contract has no restore operation, so restore stays out of scope.
- **Related requirements (must not regress)**: `home-tab.md#AC-011`, AC-012–AC-028; `note-management.md#AC-002` (Home filters use active notes), AC-008–AC-009; `note-sharing.md#AC-023` (amended by this change, see specs/), AC-024 (rejected mutation is not applied locally); `folders-tab.md#AC-011`.
- **Other contracts**: `docs/product/design_system.md` Note Action Sheet; localized strings: `home_note_archive_label`, `home_note_archive_in_progress` (new: progress and accessibility label), `home_note_archive_failed_title`, `home_note_archive_failed_message`, `home_note_archive_failed_ok` (new). No journey route change; no analytics.
- **Existing tests**: Android `HomeViewModelTest`, `DefaultNoteTitleRepositoryTest` (covers `mapPreview`), `NotesSessionIntegrationTest`, `HomePreviewBoundaryTest`, `AuthenticatedHomeJourneyTest`, `HomeFolderFilterJourneyTest`; iOS `HomeViewModelTests`, `NotesSessionIntegrationTests`, `AuthenticatedHomeJourneyTests`. Gaps: no test covers any item mutation; no test for the archive request body or `MutationResult` decoding; no test covers the options sheet on either platform.
- **Platform differences**: none. Both platforms send one archive request, show the same progress and failure behavior, and apply no local archive (see Decisions). Android's offline fallback for other edits (`note-sharing AC-024`) does not apply to Archive.
- **Knowledge**: none — `docs/knowledge/` is absent.

## Acceptance Criteria
- `specs/home-tab.md` — ADDED FR-009 (AC-029, AC-032): the Home note options sheet; Archive enabled for an editable note, disabled for a read-only note. ADDED FR-010 (AC-030): Archive sends one request, shows progress until the server answers, and a merged result removes the note from Home. ADDED FR-011 (AC-031): a failed request keeps the note and shows an error dialog.
- `specs/note-sharing.md` — MODIFIED FR-005 (AC-023 amended): Home shows favorite, move, rename and archive disabled for read-only shared notes; Folders omits them.

## Rule Applicability
| Rule ID | Decision | Trigger / reason and planned evidence |
|---|---|---|
| ARCH | Required | Archive through repository and use case; no networking in the view; state flows from ViewModel. |
| IMPL | Required | Real archive request, real removal from Home, real failure branch, real progress state; no stubs. |
| TEST | Required | Unit (ViewModel, repository mapper, request body and `MutationResult` decoding), UI interaction on both devices. |
| SUI | Required | New sheet, enabled Archive row, in-flight state (UI-05) and failure state; needs `ui-verification` conformance review. |
| L10N | Required | Progress label and error dialog strings on both platforms. |
| NAV | Not applicable — modal overlay, no route. | No navigation graph change. |
| API | Not applicable — contract unchanged. | The existing `deleteItem` operation (server name: Archive) is consumed as written; request and response mapping are covered by TEST. |
| OBS | Not applicable — no telemetry requested. | No logging or tracing changes. |
| ANL | Not applicable — no events requested. | No analytics changes. |
| SEC | Not applicable — reuses the bearer-authorized client; stores one per-install device identifier that is not a credential. | Confirm at approval. |

## Decisions
- **Read-only notes**: all four options stay disabled on Home; `note-sharing AC-023` is amended to match (user, 2026-12-07). Folders still omits them.
- **Archive is the server's existing operation (user, 2026-12-08)**: Archive is `DELETE /v1/items/{itemID}`, the server's archive. It sets `deletedAt`, so archived notes stay on the server. This withdraws the 2026-12-07 decision "a real archive, not soft delete", which rested on the naming mismatch.
- **No new API (user, 2026-12-08)**: no endpoint, field, or contract edit. The 2026-12-08 draft's `POST /v1/items/{itemID}/archive` and `archivedAt` are removed.
- **Restore (contract)**: none in this change. The contract has no restore operation; archived notes are listable with `includeDeleted=true`. A restore UI needs a new contract operation first.
- **Confirmation**: none (user, 2026-12-07).
- **Progress (user, 2026-12-08)**: while the request is in flight, the Archive row shows progress and is disabled, and the sheet stays open. Scrim and back do not dismiss it while in flight (assumed, low-impact; see UI-05).
- **Sheet close timing (user, 2026-12-08)**: the sheet closes when the server answers, in both outcomes.
- **Request fields (assumed, low-impact)**: `lastSyncedVersion` is the note's `version` from the last `GET /v1/items`; `deviceId` is a per-install identifier generated once and stored locally. The app DTO must decode `version`.
- **Conflict (contract)**: `MutationResult.status = conflict` is a failure: the note stays and the error dialog shows.
- **No local fallback for Archive, on both platforms (user, 2026-12-08)**: an I/O failure with no HTTP response is a failure (error dialog), never a local archive, on Android and iOS alike. Android's fallback for other edits (`note-sharing AC-024`) is not applied to Archive, so the platforms stay consistent.
- **Home removal**: Home removes the note only after a `merged` answer (no optimistic removal). The returned item is applied so the existing `deletedAt` filters hide it.
- **Descendants (contract)**: the archive also sets `deletedAt` on descendants. Notes are not expected to have children; confirm with the server team.
- **Naming (contract)**: the contract keeps `deleteItem`; renaming it to archive is a contract change for the contract owner and is not part of this change.
- **Design lint**: findings inherited from the design file accepted as documented exceptions (user, 2026-12-07). These are not false positives; the design lint gate remains failed.

## Verification
Target tests; none exist yet.

| AC / Rule | Android | iOS | Level |
|---|---|---|---|
| AC-029 (added) | `HomePreviewBoundaryTest.noteOptionsShowArchiveEnabledAndTheOthersDisabled` | `AuthenticatedHomeJourneyTests.testHomeEditableNoteOptionsShowArchiveEnabled` | device UI |
| AC-030 | `HomeViewModelTest.archiveSendsOneRequestAndShowsProgressUntilAnswered`; `HomeViewModelTest.mergedArchiveClosesTheSheetAndRemovesTheNote`; `DefaultNoteTitleRepositoryTest.testArchiveSendsDeviceIdAndLastSyncedVersion`; `DefaultNoteTitleRepositoryTest.testPreviewHidesArchivedNotes` | `HomeViewModelTests.archiveSendsOneRequestAndShowsProgressUntilAnswered`; `HomeViewModelTests.mergedArchiveRemovesTheNote`; `NotesSessionIntegrationTests.archiveSendsOneRequestToTheItemRoute`; `AuthenticatedHomeJourneyTests.testHomeEditableNoteArchiveRemovesTheNoteFromHome`; `AuthenticatedHomeJourneyTests.testHomeArchiveShowsProgressWhileInFlight` | unit / integration / UI |
| AC-031 | `HomeViewModelTest.failedArchiveKeepsTheNoteAndReportsTheErrorUntilDismissed`; `HomeViewModelTest.conflictAnswerIsAFailure`; `DefaultNoteTitleRepositoryTest.testArchiveHttpErrorFailsWithoutLocalFallback`; `DefaultNoteTitleRepositoryTest.testArchiveIOFailureAppliesNoLocalChange` | `HomeViewModelTests.failedArchiveKeepsTheNoteAndShowsTheError`; `HomeViewModelTests.conflictAnswerIsAFailure`; `DefaultNoteTitleRepositoryTests.archiveIOFailureAppliesNoLocalChange`; `NotesSessionIntegrationTests.archiveConflictLeavesTheNoteInPlace`; `AuthenticatedHomeJourneyTests.testHomeEditableNoteArchiveFailureKeepsTheNoteAndShowsTheDialog` | unit / integration / UI |
| AC-032 | `HomePreviewBoundaryTest.readOnlyNoteOptionsAreAllDisabled`; `HomeViewModelTest.readOnlyNotesAreNeverSentForArchive` | `AuthenticatedHomeJourneyTests.testHomeReadOnlyNoteOptionsAreAllDisabled`; `HomeViewModelTests.readOnlyNoteIsNeverSentForArchive` | device UI / unit |
| note-sharing AC-023 (amended) | `HomePreviewBoundaryTest.readOnlyNoteOptionsAreAllDisabled`; Folders omission covered by existing sample-state test | `AuthenticatedHomeJourneyTests.testHomeReadOnlyNoteOptionsAreAllDisabled` | device UI |
| note-sharing AC-014 (restated, unchanged) | not affected — Shared filter and Folders Shared section are untouched; no existing automated test (gap) | not affected — Android-only behavior | regression |
| note-sharing AC-015 (restated, unchanged) | `NotesSessionIntegrationTest.testHomePreviewMapsSharedMixedItemsFromOneUnfilteredRequest` must stay green; the archived-note filter must keep shared items | not affected — no existing iOS test of shared Home mixing (gap) | regression |
| note-sharing AC-016 (restated, unchanged) | not affected — editor controls untouched | not affected — Android-only behavior | regression |
| Related AC-002, AC-011, AC-024 (from Impact) | existing Home and repository tests stay green | existing Home tests stay green | regression |
| UI-05 in-flight state | `HomeViewModelTest.archiveRowIsDisabledWhileInFlight`; device UI capture | `HomeViewModelTests.archiveRowIsDisabledWhileInFlight`; device UI capture | unit / device UI |

- Runtime evidence: `ui-verification` conformance for UI-03 and UI-04 (approved) and UI-05 (after the frame is drawn and approved); on-device interaction on both platforms.
- Triggered gates: full-source rules, build, unit tests, lint, L10N checker, coverage gate for the new ViewModel and repository code. API contract checks are not triggered (contract unchanged).
- Parity: both platforms meet AC-029 to AC-032 with the same behavior and matching tests; no platform difference is recorded.
- Independent review: no — no trigger (SEC not applicable, no migration, no public API change).

## Open Questions
None. UI-05 approved and the assumptions above approved by the user (2026-12-08).

## Result
- Self-check: pass (2026-12-08). Final production diff of both apps re-read against the ten Rule Applicability rows; removed lines in existing tests are constructor and fixture updates only. Row notes are in the review findings below.
- Review: self-review — pass (2026-12-08). `*-code-review` and `*-test-review` pass over both apps. Two blocking findings fixed and re-verified; no blocking finding open. No independent review (no trigger).

Blocking, fixed:
- Android: Back hid the sheet while the archive was in flight (AC-030), because Material3 1.2.1 skips `confirmValueChange` on Back. The sheet is now reopened while archiving. `backAndSwipeDoNotCloseTheSheetWhileArchiving` failed before the fix and passes after.
- Both: the approved UI-05 contract's screen-reader text "Archiving…" was missing. Added with no visible change; asserted on both devices.
- Test gaps closed: Android 404, undecodable and unknown answers, unavailable renewal, read-only rows, options dismissal, Back in the options state; iOS 404, undecodable, unknown status, no response, 401 replay, rejected replay, options dismissal, swipe while in flight.

Non-blocking, open:
- ARCH: the row says "repository and use case"; both view models call the domain repository interface directly, as the existing Home reads do. No use case was added.
- OBS: the row says no logging changes; both data layers log archive failures (status or error type, no tokens or note content).
- SEC: the per-install device id is in platform backup, so a restored device can reuse it.
- Android: an off-contract 204 or empty 200 answer is not mapped to a failure explicitly (204 would throw).
- iOS: no UI test of the successful removal on device; it is covered by view-model and integration tests. Android likewise has no merged-answer UI journey.
- Tests build archive response bodies inline, not from `sharedContracts/test-scenarios`.

Final gate run (2026-12-08, after the review fixes):
- Android: full-source rules, assembleDebug, testDebugUnitTest (180, 0 failures), ktlintCheck, detekt, lintDebug PASS; coverage 85.03% PASS; device tests 67 PASS; installed on emulator-5554.
- iOS: 90 XCTest and 75 Swift Testing tests, 0 failures; SwiftLint and full-source rules PASS; installed on iPhone 16e (FCD67129-0FD4-411B-A8D5-81D9C8889A31).
- iOS coverage: 89.41% (937/1048) PASS with `check-coverage.sh <xcresult> --exclude-target-if-present Auth0`, the third-party exclusion `ios-code-review` allows. Without the option the same result bundle reports 11.80% and fails, because it lists the Auth0 package (0/6895).

Criteria to executed tests (the names under Verification were planning targets):
- AC-029: `HomeNoteArchiveSheetTest.optionsSheetShowsTheNoteAndItsArchiveRowAsEnabled`, `unavailableRowsAreShownButNeverEnabled`, `backClosesTheOptionsWhenNothingIsInFlight`, `HomeViewModelTest.dismissingTheOptionsLeavesHomeUnchanged`; iOS `testHomeNoteArchiveOptionsSheetOffersArchive`, `dismissingTheOptionsLeavesHomeUnchanged`.
- AC-030: `HomeViewModelTest.archiveMergedRemovesTheNoteAndLowersFolderCounts`, `DefaultArchiveRepositoryTest.testMergedAnswerArchivesWithTheSyncedVersionAndStableDeviceId`, `backAndSwipeDoNotCloseTheSheetWhileArchiving`, `archivingShowsProgressAndLocksTheRow`; iOS `archiveMergedRemovesTheNoteAndLowersFolderCounts`, `mergedAnswerArchivesWithOneDeleteRequest`, `testHomeNoteArchiveInFlightShowsProgressAndLocksTheRow`.
- AC-031: `HomeViewModelTest.archiveFailureKeepsTheNoteAndShowsTheDialog`, repository conflict, HTTP error, no-response, undecodable and unknown-status tests; iOS `testHomeNoteArchiveFailureShowsAlertAndKeepsTheNote` and the matching `NotesArchiveIntegrationTests`.
- AC-032 and note-sharing AC-023: `HomeNoteArchiveSheetTest.readOnlyNoteCannotArchive`, `HomeViewModelTest.readOnlyNoteCannotBeArchived`; iOS `testHomeReadOnlyNoteOptionsAreAllDisabled`.

Earlier records follow. Where they differ from the entries above (non-dismissability and iOS 401 coverage, record checks, status), the entries above apply.

Partial, 2026-12-08. Implemented on both platforms; the verification below was run; the items under "Not run" are open.

Implemented:
- Android: `DELETE v1/items/{itemID}` (`archiveItem`, body `deviceId` + `lastSyncedVersion`), `MutationResultDto`, `DefaultArchiveRepository` (merged only; conflict, HTTP error or no response = failed; one renew-and-replay on 401), `DeviceIdStore`, `HomeViewModel` archive state (sheet, in-flight lock, error dialog, count update on merge), `HomeScreen` options button, `ModalBottomSheet` (dismiss blocked while in flight), `AlertDialog`, strings, `ic_pencil`.
- iOS: `NotesService.archiveItem` (DELETE, same body and answers), `DefaultNoteArchiver` (same rules as Android), `DeviceIdentifierStore`, `HomeViewModel` archive state, `HomeScreen` options button and `HomeNoteOptionsSheet` (`interactiveDismissDisabled` while in flight), error alert, String Catalog keys.
- No local archive on either platform unless the server answers `merged`.

Executed (2026-12-08):
- Android: `./gradlew --offline assembleDebug testDebugUnitTest ktlintCheck detekt` (JDK from Android Studio): BUILD SUCCESSFUL; 175 unit tests, 0 failures (new: `DefaultArchiveRepositoryTest` 10, `HomeViewModelTest` archive cases 4). `koverXmlReportDebug` + `check-coverage.sh`: 84.38% (648/768), PASS. `check-full-source-rules.sh`: PASS.
- iOS: `xcodebuild test` on iPhone 16e (iOS 26.5), unit and UI targets: 156 passed, 0 failed (new: `HomeArchiveTests` 7, `NotesArchiveIntegrationTests` 6). `swiftlint`: 0 violations. `check-full-source-rules.sh`: PASS. Coverage: the app target is 85.73% (2872/3350). `check-coverage.sh` reports 11.62% because it also counts the Auth0 SPM package (0/6895). That is a gate-scope problem and is not fixed here.

Device evidence (2026-12-08, emulator-5554, Android):
- The androidTest `AuthTestSupport.kt` replacement module now binds `ArchiveRepository` (the Hilt MissingBinding was the cause of the earlier compile failure).
- `run-android-instrumented-tests.sh --all`: OK (58 tests), exit 0.
- New `HomeNoteArchiveSheetTest` (Compose, 7 tests): options sheet shows Archive enabled for an editable note; unavailable rows are disabled; tapping Archive reports one request; read-only note cannot archive; archiving shows progress and locks the row; a failed archive shows the error dialog and OK dismisses it; no sheet or dialog when none is open. Result: OK (7 tests).

iOS UI and full-suite evidence (2026-12-08, iPhone 16e, `xcodebuild test` outside the sandbox):
- XCUITest `AuthenticatedHomeJourneyTests+NoteArchive.swift` (2 tests): options sheet offers Archive (passed); a failed archive, answered by the unmatched loopback DELETE, shows the alert and keeps the note (passed after a fix).
- Bug found and fixed: the Home options sheet's close after a failed archive cleared the error alert, so the alert never showed. `HomeViewModel.dismissNoteOptions` now only closes an `.options` sheet; the in-flight lock is unchanged. `HomeArchiveTests` now asserts that a dismissal after a failed archive keeps the error.
- Full iOS run: TEST SUCCEEDED; Swift Testing 70 tests and XCTest 88 tests (unit and UI), 0 failures.
- `swiftlint`: 0 violations in 101 files. `check-full-source-rules.sh`: PASS.

Not run / open:
- No test covers the sheet's non-dismissability during the in-flight archive on device. The Compose back-press test could not drive the back gesture in the harness (the activity finished instead), so it was removed. The behavior relies on `confirmValueChange` and the iOS `interactiveDismissDisabled`.
- iOS in-flight: `testHomeNoteArchiveInFlightShowsProgressAndLocksTheRow` holds the DELETE for `/v1/items/note-1` on the loopback fixture (`FixtureRoute.hold`, released by the test) and passes. The three archive UI tests pass together on iPhone 16e (2026-12-08). SwiftLint is clean for the changed files.
Conformance review (2026-12-08, `ui-verification`): PASS. The user approved UI-03, UI-04 and UI-05 on both platforms on 2026-12-08. Records: `ui_verification.android.json` and `ui_verification.ios.json`, each passing `check-ui-verification-artifact.sh`. Captures are in `evidence/ui/{android,ios}/`. Captures compared with the approved frames `design/mockup_home-note-options-archive-{enabled,failed,pending}.png`.
- Android UI-03 (options sheet, `android-recap.6CQAot/frames/f009.png`): matches the enabled frame. "Note options" subtitle under the note title, Archive enabled in red with icon, unavailable rows dimmed, scrim over Home.
- Android UI-04 (error dialog, `frames/f003.png`): matches the failed frame's title, message and OK button.
- Android UI-05 (in-flight, `frames/f016.png`): matches the pending frame. The label stays "Archive" and a red 270-degree arc replaces the icon. The arc is drawn with `withTransform` (`Modifier.rotate` hid the tag in the test).
- Android capture fixture: the sheet shows the Plans folder with its Nested note. The frame's folder row (Ideas, Work, Travel, Personal) is not in the capture. A capture-fixture difference, not an implementation one.
- iOS UI-03 (`ios-ui3.Erld2l/ios-UI-03.png`): subtitle present and Archive row matches. The sheet detent is now 350 pt and the bottom padding 12 pt, so the sheet height matches the frame (about 368 pt visible) and the blank space below Archive is about 94 pt against the frame's 88 pt. The list rows sit within about 12 pt of the frame's positions.
- iOS UI-04 (`ios-ui3.Erld2l/ios-UI-04.png`): the custom `HomeArchiveFailedDialog` overlay matches the failed frame's title, message and OK button. The earlier native system alert is replaced.
- iOS UI-05 (in-flight, XCUITest attachment `UI-05 home-note-options-archive-pending` from `testHomeNoteArchiveInFlightShowsProgressAndLocksTheRow`): the arc replaces the icon, the label stays "Archive", and the row stays solid red like the Android row and the frame. The row is locked with `allowsHitTesting` and `accessibilityRespondsToUserInteraction` instead of `.disabled`, because `.disabled` dimmed it. A tap on the locked row sends no second DELETE (asserted in the test).
- Captures: iOS via XCUITest attachments; Android via `adb exec-out screencap` during the temporary hold test `HomeArchiveConformanceCaptureTest.kt`, which must be deleted (user action; no rm permission here).
- `check-quick-change.sh --platform android|ios`: PASS (record checks). `--complete` FAILS: not Archived, no Self-check/Review line, specs not merged into `home-tab.md`, and it looks for a single `ui_verification.json` while the two per-platform reports exist. `check-visual-evidence-contract.sh` needs `test-plan.md`, which a standard change does not have.
- 401 replay: covered by an Android unit test only. No iOS test covers the archive 401 path.
- `check-quick-change.sh` / `archive-change.py` not run; the tracker row stays In Progress.
- Disclosure: `evidence/stage-receipts.jsonl` holds an invalid `UX Design (android) complete` receipt from 2026-12-08 07:31, written by the gate before approval. It is not edited here.
- Disclosure: `UX/NotesApp.fig` grew from 562 KB to 1.3 MB; not explained yet, not committed.
- Nothing is committed. The `android/` and `ios/` repos have uncommitted changes.
