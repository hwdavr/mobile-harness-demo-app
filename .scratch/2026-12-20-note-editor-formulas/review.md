# Code Review

## Review Scope and Evidence Provenance

| Item | Value |
|---|---|
| Change / slice | Standard note-editor-formulas; Android and iOS |
| Current commit; merge base or prior reviewed commit | Common f18b10141aff07ece54f744a5c0ab5cb3139a132; implementation baselines Android cae197aca3775c675db69e199423794750fbf4ff and iOS 57ce448c7bb411c05399a5cad20a50a6720bdc09; app worktrees modified |
| Baselines reviewed | Approved intent and note-editor delta; current-workflow, security-review and jscpd-exception-request evidence; platform indexes and review skills |
| Changed production and test files reviewed | Diff inventory and selected formula validators, editor actions, sync, draft storage and production journey tests inspected; full diff and acceptance assertions remain incompletely audited. |
| Independently executed checks | Lifecycle and both quick-change checks exit 0; Android full-source exit 0; Android unit command exit 0 with all tasks up-to-date; iOS full-source exit 1, iOS xcodebuild test exit 74. |
| Recorded / up-to-date / skipped checks | See evidence/current-workflow.md; runtime receipts were not validated independently. Skill invocation interface unavailable; skills read from disk. |

## Rule Applicability Reconciliation

Reconciled against the approved intent, diff inventory, selected source and recorded evidence. An incomplete review is not a pass.

| Rule ID | Approved decision / rationale | Trigger observed | Evidence checked | Result |
|---|---|---|---|---|
| ARCH | Required | Editor, model, sync and data | Android source bundle independently passed; selected sync/validator files inspected, full diff audit pending | REVISION REQUIRED |
| IMPL | Required | Editor state and async validation | Android EditorFormulaActions and iOS formatting actions inspected; remaining branches pending | REVISION REQUIRED |
| TEST | Required | Unit and real-device boundaries | Recorded test results below; full trace and independent iOS run incomplete | REVISION REQUIRED |
| SUI | Required | Formula sheets and attachments | Recorded captures and structure checks; per-state approval missing | REVISION REQUIRED |
| L10N | Required | New UI strings | Android full-source passed independently; iOS source/l10n recorded pass, independent source blocked | REVISION REQUIRED |
| NAV | Not applicable: no new route | Existing overlay | Intent and UI diff inventory indicate no new route | N/A |
| API | Not applicable: no contract change | Existing content payload | Save journey sources exercise existing PATCH and refetch; no API contract change claimed | N/A |
| OBS | Required | Privacy of formula source | Selected validators do not log source; full logging diff audit pending | REVISION REQUIRED |
| ANL | Not applicable: no event requested | No event identified | Diff inventory identifies no analytics file or contract | N/A |
| SEC | Required | Untrusted source reaches native parser; draft payload | Selected validators and draft encryption inspected; runtime evidence recorded, complete security diff audit pending | REVISION REQUIRED |

## Requirement-to-Production Traceability

Production entry points and representative tests are identified below; outcomes and lifecycle paths still marked revision require deeper inspection.

| Source ID | Required behavior | Production entry point | Completion / cleanup path | Test evidence | Result |
|---|---|---|---|---|---|
| FR-028 | Save, recover and protect formulas | NoteSyncUseCase / NoteSync; draft stores and codecs | Save and reopen through editor; complete lifecycle audit pending | NoteEditorFormattingPlatformTest.aFormattedNoteIsSavedWithItsMarksAndReopensWithTheSameTextAndMarks; EditorSaveJourneyTests.testFormulaSavedByProductionEditorReopensRenderedAndEditable | REVISION REQUIRED |
| AC-110 | Save and reopen formula across supported formats | NoteSyncUseCase / NoteSync, note codecs and editor | PATCH followed by fixture refetch and reopening | Both production save journeys and shared codec corpus, below | PASS |
| AC-111 | See approved delta | Draft stores, editor restore and validators | Save/recovery or cancel/history path; complete audit pending | See corresponding test trace below | REVISION REQUIRED |
| AC-112 | Read-only formulas | EditorScreen / FormattedTextView access guards | Read-only fixture; complete lifecycle audit pending | NoteEditorFormatRowTest.aReadOnlyFormulaShowsTheDisabledExpandedFormatRow; EditorFormulaReviewStructureTests.testFormulaReadonly | REVISION REQUIRED |
| AC-113 | Preserve unsupported payload; deletion and undo | NoteContentJsonCodec / NoteDocument; StyledText and history | Decode, edit surrounding content, encode; model history; complete lifecycle audit pending | NoteContentCodecTest.formulaChildrenPreserveUnknownJsonAndSurroundingEdits; StyledFormulaModelTests.openedFormulaPreservesUnknownJSONThroughSurroundingEdits; StyledTextModelTest.undoAndRedoRestoreDeletedFormulaIncludingOriginalPayload | REVISION REQUIRED |
| FR-005 | Insert and edit formula | EditorFormulaActions / EditorViewModel+Formatting | Open, change and confirm; complete lifecycle audit pending | EditorViewModelFormattingTest.supportedFormulaCanBeEditedWithoutLosingUnknownPayload; NoteEditorFormulaViewModelTests.editedFormulaUndoRestoresPayloadAndNativeRendering | REVISION REQUIRED |
| AC-005 | Insert at selection and open for editing | EditorFormulaActions / EditorViewModel+Formatting; StyledText | Model insertion and replacement; complete lifecycle audit pending | StyledTextModelTest.formulaInsertionReplacementAndSourceEditsAreAtomicHistorySteps; StyledFormulaModelTests.formulaInsertionReplacementAndSourceEditsAreAtomicHistorySteps | REVISION REQUIRED |
| AC-114 | Reject empty invalid unsupported input | NativeFormulaValidator (both); formula sheet | Native validator and UI invalid source; complete lifecycle audit pending | NativeFormulaValidatorTest.malformedExcludedAndOversizedInputFailsSafely; StyledFormulaModelTests.nativeFormulaValidatorAcceptsExamplesAndRejectsUnsupportedInput; NoteEditorFormattingPlatformTest.formulaSheetKeepsInvalidInputAndCancelPreservesTheNote | REVISION REQUIRED |
| AC-115 | See approved delta | EditorFormulaActions.cancel / cancelFormula | Save/recovery or cancel/history path; complete audit pending | See corresponding test trace below | REVISION REQUIRED |
| AC-116 | See approved delta | StyledText, EditHistory and formula confirm | Save/recovery or cancel/history path; complete audit pending | See corresponding test trace below | REVISION REQUIRED |
| AC-117 | Render common syntax | NativeFormulaValidator and native renderer | Native parsers; complete lifecycle audit pending | NativeFormulaValidatorTest.requiredExamplesAndSharedSymbolsAreValidated; StyledFormulaModelTests.nativeFormulaValidatorAcceptsExamplesAndRejectsUnsupportedInput | REVISION REQUIRED |
| AC-118 | Wide formula scroll and source | EditorScreen / MarkStyle native attachment | Render and scroll; complete lifecycle audit pending | NoteEditorFormattingPlatformTest.wideFormulaScrollsWithinTheNoteAndStillOpensItsCompleteSource; FormattedRenderingTests.supportedWideFormulaUsesNativeMathAndScrollsInsideItsAttachment | REVISION REQUIRED |
| AC-119 | Reject excluded commands and preserve data | NativeFormulaValidator and shared formula guards | Shared command corpus and codec edit; complete lifecycle audit pending | StyledTextModelTest.sharedExcludedFormulaCommandsUseWholeControlWords; StyledTextModelTests.sharedExcludedFormulaCommandsUseWholeControlWords; StyledFormulaModelTests.openedFormulaPreservesUnknownJSONThroughSurroundingEdits | REVISION REQUIRED |
| FR-017 | Protect unsupported content and toolbar | Codec classification and editor access guards | Open unsupported document; complete lifecycle audit pending | NoteEditorJourneyTest.unsupportedDocumentPreservesItsOriginalContent; EditorExistingNoteJourneyTests.testUnsupportedDocumentRemainsUnchangedAndReadOnly | REVISION REQUIRED |
| AC-028 | Unsupported documents are read-only | Codec classification and editor access guards | Open unsupported fixture; complete lifecycle audit pending | NoteEditorJourneyTest.unsupportedDocumentPreservesItsOriginalContent; EditorExistingNoteJourneyTests.testUnsupportedDocumentRemainsUnchangedAndReadOnly | REVISION REQUIRED |
| AC-029 | Toolbar access states | EditorToolbar and EditorFormatRow | Interact with controls; complete lifecycle audit pending | NoteEditorFormatRowTest.linkIsDisabledAndFormulaOpensTheEditor; NoteEditorFormattingViewModelTests.readOnlyAndUnsupportedNotesRefuseEveryFormattingControl | REVISION REQUIRED |
| AC-030 | Toolbar tracks keyboard | EditorScreen keyboard insets | Focus with real keyboard; complete lifecycle audit pending | NoteEditorJourneyTest.editorKeyboardKeepsTheToolbarDirectlyAboveItWhileTheBodyIsFocusedAndDismissesItForTheTitle; EditorDraftJourneyTests.testBodyKeyboardOpenKeepsBackAboveKeyboardAndToolbarAboveIt | REVISION REQUIRED |
| AC-040 | Classify editable and protected content | NoteContentJsonCodec / NoteDocument | Open shared content scenarios; complete lifecycle audit pending | NoteEditorSyncJourneyTest.storedContentOpensEditableOrReadOnlyByClass; EditorSaveJourneyTests.testStoredContentClassesOpenEditableOrReadOnly; NoteEditorDocumentCoverageTests.storedContentClassificationMatchesTheSharedScenario | REVISION REQUIRED |
| AC-041 | Save version one and preserve paragraph identity | NoteSyncUseCase / NoteSync and codecs | Save and reopen without editing; complete lifecycle audit pending | NoteEditorSyncJourneyTest.versionOneSaveKeepsParagraphIdsAndOpenWithoutEditSendsNothing; EditorSaveJourneyTests.testVersionOneParagraphsSaveWithIDsAndOpeningWithoutEditSendsNothing | REVISION REQUIRED |
| FR-019 | Open format row and controls | EditorToolbar / EditorFormatRow | Open format row; complete lifecycle audit pending | NoteEditorFormatRowTest.linkIsDisabledAndFormulaOpensTheEditor; EditorFormatJourneyTests.testFormatRowOpensAboveKeyboardKeepingFocusAndCollapses | REVISION REQUIRED |
| AC-058 | Open row and retain focus | EditorFormatRow and EditorScreen | Open row with keyboard; complete lifecycle audit pending | NoteEditorFormattingPlatformTest.theFormatRowStaysAboveTheOpenKeyboardAndKeepsFocusAndSelectionThroughEveryControl; EditorFormatJourneyTests.testFormatRowOpensAboveKeyboardKeepingFocusAndCollapses | REVISION REQUIRED |
| AC-059 | Link disabled, formula enabled | EditorFormatRow | Show row; complete lifecycle audit pending | NoteEditorFormatRowTest.linkIsDisabledAndFormulaOpensTheEditor; EditorFormulaReviewStructureTests.testFormulaFormatRow | REVISION REQUIRED |
| AC-060 | Controls retain focus and selection | EditorFormatRow and editor input bridge | Use controls with keyboard; complete lifecycle audit pending | NoteEditorFormattingPlatformTest.theFormatRowStaysAboveTheOpenKeyboardAndKeepsFocusAndSelectionThroughEveryControl; EditorFormatJourneyTests.testFormatRowOpensAboveKeyboardKeepingFocusAndCollapses | REVISION REQUIRED |
| AC-061 | Collapse restores toolbar | EditorFormatRow and editor state | Collapse row; complete lifecycle audit pending | EditorViewModelFormattingTest.theFormatRowOpensAndCollapsesWithoutTouchingTheText; EditorFormatJourneyTests.testFormatRowOpensAboveKeyboardKeepingFocusAndCollapses | REVISION REQUIRED |
| AC-062 | Read-only and conflict disable controls | EditorViewModel access/conflict guard | Conflict/read-only guard; complete lifecycle audit pending | EditorViewModelFormatGuardTest.theFormatRowDisablesAndNothingChangesWhenConflictRecoveryBeginsWhileItIsOpen; NoteEditorFormattingViewModelTests.readOnlyAndUnsupportedNotesRefuseEveryFormattingControl | REVISION REQUIRED |

## State Completion and Reachability Audit

Selected paths: Android `EditorFormulaActions` invalidates stale validations with a generation counter on source change, cancel and commit; it checks the current formula and editability before opening. iOS `EditorViewModel+Formatting` similarly checks generation and current state and clears the sheet on cancel or confirmation. Sync retains formula metadata in pending saves and newer-draft comparison. Full state/lifecycle completion audit remains outstanding.

| Changed state, callback, job, or listener | Set / entry point | Production completion or cleanup call site | Test-only substitute? | Result |
|---|---|---|---|---|
| Formula validation | Source changes start async checks; generation counters | Cancellation/confirmation invalidates generation and closes sheet; latest-state guards in both actions | No | PASS |
| Save, recovery and lifecycle state | Sync and draft actions | Partially inspected; full cleanup audit outstanding | Unknown | REVISION REQUIRED |

## Build & Test Results

| Check | Exit code | Commit | Provenance | Result | Failure detail / scope |
|---|---:|---|---|---|---|
| Android full source | 0 | modified worktree | Independently executed | PASS | Full bundle |
| Android unit | 0 | modified worktree | Independently executed | PASS | Gradle reported UP-TO-DATE; no fresh test execution |
| iOS full source | 1 | modified worktree | Independently executed | FAIL | SwiftPM module cache access denied by sandbox |
| iOS unit + integration | 74 | modified worktree | Independently executed | FAIL | CoreSimulator service and SwiftPM cache access denied |
| Build, coverage, lint and Android device / iOS device | — | modified worktree | Recorded | Not run | See current-workflow.md; receipts not verified |
| Suppression audit | — | modified worktree | Not run | Not run | Full diff audit outstanding |
| iOS affected registry | — | modified worktree | Recorded | FAIL | 13/14; history/shortcut/reopen failure also reproduced at pre-formula baseline |
| Android jscpd | — | modified worktree | Recorded | FAIL | Two unapproved report-bound import/declaration matches; see evidence/jscpd-exception-request.md |
| UI conformance | — | modified worktree | Recorded | FAIL | 11 states per platform await user approval; no ui_verification.json |

## Rule Detail Findings

- Selected SEC source inspection: user and decoded note formula source enters native AndroidMath/iosMath parsers. Both validators reject blank, >4096 UTF-16 units, excluded commands, unsupported literals and excessive grouping before parsing off the UI thread. Android bounds raster dimensions and area and catches parser/render failures; iOS returns unsupported on parser failure and retains a native render model. A scan of added production source lines found no added content-logging calls, WebViews or suppressions; existing draft diagnostics use fixed messages. This does not prove third-party parser safety.
- Android draft storage uses AES-GCM with subject/record AAD and no-backup storage; iOS draft store uses AES-GCM with associated data. Formula fields are included in the encrypted payload. Android uses a 256-bit Keystore key; iOS applies complete file protection, backup exclusion and ThisDeviceOnly Keychain accessibility. Existing account isolation and device journeys are recorded in `evidence/security-review.md`; release configuration and all indirect logging paths remain incompletely audited.
- Dependency declarations pin AndroidMath v1.1.0 with transitive dependencies disabled and iosMath revision b2b19a892c54c5fd2b6cd87ee60d3339d5587550; notices and recorded advisory searches are listed in security evidence. Neither sampled validator uses WebView or a network call. No conclusion that dependencies are vulnerability-free.
- ARCH, IMPL, TEST, UI and complete SEC source audits remain incomplete.
- Unrelated changes and suppression audit: not fully assessed.
- UI appearance: user approval pending, even where captures and structure checks are recorded.

## Release Risk

**Level**: high — incomplete independent review, failed iOS journey, pending clone and visual gates. Compatibility, feature flag, force update and backend dependency have not been independently established.

## Required Findings

1. `review.md` — Complete the independent production and test diff review, remaining traceability and state completion rows, and SEC logging, key, release and real-runtime audit. Selected parser, storage and dependency inspection is recorded above.
2. `ios/NotesTakingAppiOSUITests/EditorFormatJourneyTests.swift:7` — Resolve and rerun the failed affected journey gate; its pre-feature reproduction does not make it passing.
3. `evidence/jscpd-exception-request.md` — Resolve the two exact clone findings or obtain approval for the report-bound exception; neither has been approved.
4. `UI_contract.md` — Obtain per-state user conformance decisions for all 11 states on each platform and validate the resulting artifact.
5. `review.md` — Rerun iOS source and unit gates in an environment with permitted SwiftPM cache and simulator access; verify runtime receipts or rerun the affected device gates. Independently run remaining build, lint and coverage gates.

## Optional Findings

None.

## Verdict

**REVISION REQUIRED** — Findings 1–5; independent review is incomplete.

# Test Review

## Review Scope and Evidence Provenance

| Item | Value |
|---|---|
| Change / slice; current commit | Standard formulas; common f18b10141aff07ece54f744a5c0ab5cb3139a132 and modified platform worktrees |
| Baselines reviewed | Approved intent and note-editor delta; current-workflow and security evidence |
| Changed production and test files reviewed | Test method inventory sampled; full test and production diff review outstanding |

| Command | Exit code | Commit | Provenance | Result / failure detail |
|---|---:|---|---|---|
| Android ./gradlew testDebugUnitTest | 0 | modified | Independently executed | UP-TO-DATE, not a fresh run |
| Android instrumented suite | — | modified | Recorded | 23/23 formula and 14/14 affected registry reported; receipts not independently validated |
| iOS xcodebuild test -enableCodeCoverage YES | 74 | modified | Independently executed | Simulator and cache access denied; no tests executed |
| iOS XCUITest | — | modified | Recorded | Formula 19/19; affected registry 13/14, failed history test |

## Rule Applicability Test Reconciliation

| Rule ID | Approved decision / rationale | Trigger or planned evidence checked | Test / static-check evidence | Result |
|---|---|---|---|---|
| ARCH | Required | editor layering | Android source bundle passed independently; iOS source recorded pass, sandbox rerun failed | REVISION REQUIRED |
| IMPL | Required | editing and recovery | Formula sheet and model tests exist; full branch assertions need review | REVISION REQUIRED |
| TEST | Required | both platforms | Recorded Android 581 and iOS 281 unit tests; iOS journey 13/14 | REVISION REQUIRED |
| SUI | Required | formula UI | Recorded captures and structures; per-state approval missing | REVISION REQUIRED |
| L10N | Required | messages and controls | Android full-source pass; iOS recorded localization pass; sandbox rerun failed | REVISION REQUIRED |
| NAV | Not applicable: no new route | existing overlay | Existing editor overlay, no new route in inventory | N/A |
| API | Not applicable: no contract change | existing content payload | Existing PATCH/refetch exercised in production editor tests; no contract change | N/A |
| OBS | Required | privacy logging | Validator files do not log input; full log-sink review outstanding | REVISION REQUIRED |
| ANL | Not applicable: no event requested | no event identified | No analytics event identified in diff inventory | N/A |
| SEC | Required | untrusted renderer and encrypted drafts | Native validation and encrypted draft tests recorded; runtime receipts and full source security review outstanding | REVISION REQUIRED |

## Requirement-to-Test Traceability

Rows still marked revision require complete method-to-assertion and derived-outcome inspection. Android `NoteEditorFormattingPlatformTest.aFormattedNoteIsSavedWithItsMarksAndReopensWithTheSameTextAndMarks` asserts saved source and bold, reopened rendering, editable source and rendered bold; iOS `EditorSaveJourneyTests.testFormulaSavedByProductionEditorReopensRenderedAndEditable` asserts PATCH content against the fixture refetch and reopened rendered and editable source. These are per-platform production journeys using fixtures; they do not themselves execute a live Android-to-iOS transfer. Android fixture `NotesFixtureSupport.answeredBody` echoes the PATCH content into its saved item and `detailBody` serves it on refetch; iOS compares the captured PATCH to its explicit saved refetch fixture. Both platforms classify the same shared `note-editor-content-classification.json` formula cases. Their codec tests also assert exact preservation of the same version-1 formula object with unknown large-number data; both parser tests consume the shared validation corpus. Together these establish shared wire-format evidence and separate production save/refetch journeys. The source was inspected; execution is recorded, not independently rerun.

| Source ID | Acceptance Test ID | Required behavior | Test file + method | Production trigger exercised | Observable assertion | Evidence status | Result |
|---|---|---|---|---|---|---|---|
| FR-028 | derived | Save, recover and protect formulas | NoteEditorFormattingPlatformTest.aFormattedNoteIsSavedWithItsMarksAndReopensWithTheSameTextAndMarks; EditorSaveJourneyTests.testFormulaSavedByProductionEditorReopensRenderedAndEditable | Save and reopen through editor | PATCH source and rendered/editable x^2 | Recorded suites; full assertion/outcome review pending | REVISION REQUIRED |
| AC-110 | derived | Save, reopen, render, edit | Android NoteEditorFormattingPlatformTest.aFormattedNoteIsSavedWithItsMarksAndReopensWithTheSameTextAndMarks; iOS EditorSaveJourneyTests.testFormulaSavedByProductionEditorReopensRenderedAndEditable; NoteContentCodecTest.sharedContentClassificationCasesHold; NoteEditorDocumentCoverageTests.storedContentClassificationMatchesTheSharedScenario | Production save/refetch and shared classification | PATCH source, rendered and editable source; both codecs classify shared payload | Recorded pass; shared payload parity plus separate platform journeys | PASS |
| AC-111 | derived | Recover formula draft | Android NoteEditorFormattingPlatformTest.aFormattedUnsavedDraftSurvivesLeavingAndReopeningThroughTheRealKeystore; iOS EditorFormatBoundaryTests.testFormattedDraftSurvivesLeavingAndRestart | Editor input, leave/reopen or restart | Rendered formula opens with x^2 | Recorded 1/1 each | PASS |
| AC-112 | derived | Read-only formulas | NoteEditorFormatRowTest.aReadOnlyFormulaShowsTheDisabledExpandedFormatRow; EditorFormulaReviewStructureTests.testFormulaReadonly | Read-only fixture | Formula and disabled controls | Recorded suites; full assertion/outcome review pending | REVISION REQUIRED |
| AC-113 | derived | Preserve unsupported payload; deletion and undo | NoteContentCodecTest.formulaChildrenPreserveUnknownJsonAndSurroundingEdits; StyledFormulaModelTests.openedFormulaPreservesUnknownJSONThroughSurroundingEdits; StyledTextModelTest.undoAndRedoRestoreDeletedFormulaIncludingOriginalPayload | Decode, edit surrounding content, encode; model history | Exact payload and restored formula | Recorded suites; full assertion/outcome review pending | REVISION REQUIRED |
| FR-005 | derived | Insert and edit formula | EditorViewModelFormattingTest.supportedFormulaCanBeEditedWithoutLosingUnknownPayload; NoteEditorFormulaViewModelTests.editedFormulaUndoRestoresPayloadAndNativeRendering | Open, change and confirm | Source, payload and undo | Recorded suites; full assertion/outcome review pending | REVISION REQUIRED |
| AC-005 | derived | Insert at selection and open for editing | StyledTextModelTest.formulaInsertionReplacementAndSourceEditsAreAtomicHistorySteps; StyledFormulaModelTests.formulaInsertionReplacementAndSourceEditsAreAtomicHistorySteps | Model insertion and replacement | Offset, source, payload and selection | Recorded suites; full assertion/outcome review pending | REVISION REQUIRED |
| AC-114 | derived | Reject empty invalid unsupported input | NativeFormulaValidatorTest.malformedExcludedAndOversizedInputFailsSafely; StyledFormulaModelTests.nativeFormulaValidatorAcceptsExamplesAndRejectsUnsupportedInput; NoteEditorFormattingPlatformTest.formulaSheetKeepsInvalidInputAndCancelPreservesTheNote | Native validator and UI invalid source | False result and preserved note | Recorded suites; full assertion/outcome review pending | REVISION REQUIRED |
| AC-115 | derived | Cancel preserves original | Android NoteEditorFormattingPlatformTest.formulaSheetKeepsInvalidInputAndCancelPreservesTheNote; iOS EditorFormatJourneyTests.testFormulaSheetAcceptsInputAndCancelPreservesNote | Open sheet and cancel | Original note remains | Recorded formula suite pass; editing-existing branch still requires detailed trace | REVISION REQUIRED |
| AC-116 | derived | Atomic formula history | Android NoteEditorFormattingPlatformTest.insertedFormulaCanBeUndoneFromTheProductionEditor; iOS EditorFormatJourneyTests.testInsertedFormulaCanBeUndoneInTheProductionEditor; model history tests | Insert and undo | Formula removed/restored as asserted | Recorded formula suite pass; selected deletion and editing branches need detailed trace | REVISION REQUIRED |
| AC-117 | derived | Render common syntax | NativeFormulaValidatorTest.requiredExamplesAndSharedSymbolsAreValidated; StyledFormulaModelTests.nativeFormulaValidatorAcceptsExamplesAndRejectsUnsupportedInput | Native parsers | x^2 and fraction accepted; parser acceptance alone does not establish rendered meaning | Recorded suites; full assertion/outcome review pending | REVISION REQUIRED |
| AC-118 | derived | Wide formula scroll and source | NoteEditorFormattingPlatformTest.wideFormulaScrollsWithinTheNoteAndStillOpensItsCompleteSource; FormattedRenderingTests.supportedWideFormulaUsesNativeMathAndScrollsInsideItsAttachment | Render and scroll | Bounds and full source | Recorded suites; full assertion/outcome review pending | REVISION REQUIRED |
| AC-119 | derived | Reject excluded commands and preserve data | StyledTextModelTest.sharedExcludedFormulaCommandsUseWholeControlWords; StyledTextModelTests.sharedExcludedFormulaCommandsUseWholeControlWords; StyledFormulaModelTests.openedFormulaPreservesUnknownJSONThroughSurroundingEdits | Shared command corpus and codec edit | Exclusions and exact payload | Recorded suites; full assertion/outcome review pending | REVISION REQUIRED |
| FR-017 | derived | Protect unsupported content and toolbar | NoteEditorJourneyTest.unsupportedDocumentPreservesItsOriginalContent; EditorExistingNoteJourneyTests.testUnsupportedDocumentRemainsUnchangedAndReadOnly | Open unsupported document | Read-only and unchanged content | Recorded suites; full assertion/outcome review pending | REVISION REQUIRED |
| AC-028 | derived | Unsupported documents are read-only | NoteEditorJourneyTest.unsupportedDocumentPreservesItsOriginalContent; EditorExistingNoteJourneyTests.testUnsupportedDocumentRemainsUnchangedAndReadOnly | Open unsupported fixture | Read-only and original content | Recorded suites; full assertion/outcome review pending | REVISION REQUIRED |
| AC-029 | derived | Toolbar access states | NoteEditorFormatRowTest.linkIsDisabledAndFormulaOpensTheEditor; NoteEditorFormattingViewModelTests.readOnlyAndUnsupportedNotesRefuseEveryFormattingControl | Interact with controls | Disabled link and access guards | Recorded suites; full assertion/outcome review pending | REVISION REQUIRED |
| AC-030 | derived | Toolbar tracks keyboard | NoteEditorJourneyTest.editorKeyboardKeepsTheToolbarDirectlyAboveItWhileTheBodyIsFocusedAndDismissesItForTheTitle; EditorDraftJourneyTests.testBodyKeyboardOpenKeepsBackAboveKeyboardAndToolbarAboveIt | Focus with real keyboard | Toolbar geometry | Recorded suites; full assertion/outcome review pending | REVISION REQUIRED |
| AC-040 | derived | Classify editable and protected content | NoteEditorSyncJourneyTest.storedContentOpensEditableOrReadOnlyByClass; EditorSaveJourneyTests.testStoredContentClassesOpenEditableOrReadOnly; NoteEditorDocumentCoverageTests.storedContentClassificationMatchesTheSharedScenario | Open shared content scenarios | Editability and text/source | Recorded suites; full assertion/outcome review pending | REVISION REQUIRED |
| AC-041 | derived | Save version one and preserve paragraph identity | NoteEditorSyncJourneyTest.versionOneSaveKeepsParagraphIdsAndOpenWithoutEditSendsNothing; EditorSaveJourneyTests.testVersionOneParagraphsSaveWithIDsAndOpeningWithoutEditSendsNothing | Save and reopen without editing | IDs retained and no unnecessary save | Recorded suites; full assertion/outcome review pending | REVISION REQUIRED |
| FR-019 | derived | Open format row and controls | NoteEditorFormatRowTest.linkIsDisabledAndFormulaOpensTheEditor; EditorFormatJourneyTests.testFormatRowOpensAboveKeyboardKeepingFocusAndCollapses | Open format row | Control state, focus and collapse | Recorded suites; full assertion/outcome review pending | REVISION REQUIRED |
| AC-058 | derived | Open row and retain focus | NoteEditorFormattingPlatformTest.theFormatRowStaysAboveTheOpenKeyboardAndKeepsFocusAndSelectionThroughEveryControl; EditorFormatJourneyTests.testFormatRowOpensAboveKeyboardKeepingFocusAndCollapses | Open row with keyboard | Focus and geometry | Recorded suites; full assertion/outcome review pending | REVISION REQUIRED |
| AC-059 | derived | Link disabled, formula enabled | NoteEditorFormatRowTest.linkIsDisabledAndFormulaOpensTheEditor; EditorFormulaReviewStructureTests.testFormulaFormatRow | Show row | Disabled link and enabled formula | Recorded suites; full assertion/outcome review pending | REVISION REQUIRED |
| AC-060 | derived | Controls retain focus and selection | NoteEditorFormattingPlatformTest.theFormatRowStaysAboveTheOpenKeyboardAndKeepsFocusAndSelectionThroughEveryControl; EditorFormatJourneyTests.testFormatRowOpensAboveKeyboardKeepingFocusAndCollapses | Use controls with keyboard | Focus and selection | Recorded suites; full assertion/outcome review pending | REVISION REQUIRED |
| AC-061 | derived | Collapse restores toolbar | EditorViewModelFormattingTest.theFormatRowOpensAndCollapsesWithoutTouchingTheText; EditorFormatJourneyTests.testFormatRowOpensAboveKeyboardKeepingFocusAndCollapses | Collapse row | Toolbar and focus | Recorded suites; full assertion/outcome review pending | REVISION REQUIRED |
| AC-062 | derived | Read-only and conflict disable controls | EditorViewModelFormatGuardTest.theFormatRowDisablesAndNothingChangesWhenConflictRecoveryBeginsWhileItIsOpen; NoteEditorFormattingViewModelTests.readOnlyAndUnsupportedNotesRefuseEveryFormattingControl | Conflict/read-only guard | No changes and disabled controls | Recorded suites; full assertion/outcome review pending | REVISION REQUIRED |

## Test Quality Findings

- Naming, assertions, test isolation, loopback receipts and import hygiene have not been fully reviewed.

| Conditional category | In scope? | Coverage / N/A reason | Result |
|---|---|---|---|
| Runtime permissions | Unverified | Contract inspection incomplete | REVISION REQUIRED |
| Asynchronous callbacks and animation | Yes | Recorded Reduce Motion 3 static + 2 animated; completion audit outstanding | REVISION REQUIRED |
| Lifecycle and navigation cleanup | Yes | Draft and save runs recorded; call sites and assertions unverified | REVISION REQUIRED |
| Error, retry, and API/data error matrix | Yes | Unsupported input and preservation recorded; full outcome audit outstanding | REVISION REQUIRED |
| UI conformance review | Yes | 11 states per platform pending approval; no artifact | REVISION REQUIRED |

## Coverage and Regression

| Item | Evidence | Result |
|---|---|---|
| Overall project coverage | Recorded Android 85.83%, iOS 94.51%; independent verification outstanding | REVISION REQUIRED |
| New ViewModel / use case coverage | Per-class coverage not independently assessed | REVISION REQUIRED |
| Reproduction test red before the fix, green after (bug fixes) | Not a bug-fix change | N/A |
| No uncontrolled timing or threading | Test review incomplete; iOS history journey fails | REVISION REQUIRED |

## Optional Findings

None.

## Verdict

**REVISION REQUIRED** — Rows marked REVISION REQUIRED and their derived outcomes require independent mapping and assertion review by a fresh evaluator in the review stage; resolve findings 1–5 and rerun the gates first.
