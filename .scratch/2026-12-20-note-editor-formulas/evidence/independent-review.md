# Independent formula review — Blocked

Superseded: the current verdict is in `../review.md`.

## Confirmed blocking correctness finding

**iOS: valid formulas disappear into unavailable fallback when a note contains more than 32 distinct valid sources.** `ios/NotesTakingAppiOS/ViewModels/EditorViewModel+Formatting.swift:44` validates all formulas before triggering a single render revision. `ios/NotesTakingAppiOS/Data/Notes/Formula/NativeFormulaValidator.swift:54` retains only 32 parsed lists, evicting earlier entries at lines 61–62. `ios/NotesTakingAppiOS/Views/Editor/MarkStyle.swift:53` fetches each model from this cache and lines 149–150 render only when present; otherwise it installs unavailable fallback. Thus opening a note with 33 distinct supported formulas causes the first to be displayed unavailable, violating AC-110, AC-112 and AC-117. A shared global cache can also evict models while another editor is active. Add a regression exercising actual rendering for more than 32 sources and retain the models needed by the current document.

## Blocking evidence gaps

This is an incomplete independent review, not an approval. Full acceptance traceability, source-to-test reconciliation, dependency vulnerability/maintenance assessment, draft isolation boundary, real-device journeys, visual conformance, coverage, and complete rule reconciliation have not been independently established. The contract explicitly requires these; existing finite parser corpus is not proof of renderer parity. The iOS simulator and source-rule commands failed in this sandbox, and Android unit results were cached. No direct device or receipt validation was performed. The review skill interface was not exposed; platform test-review and code-review SKILL.md files were read directly. Do not treat this report as the required complete review.md.

## Evidence examined

- Approved `.scratch/2026-12-20-note-editor-formulas/intent.md` and `specs/note-editor.md`; Android and iOS platform indexes and evaluator workflow; platform test-review and code-review skills.
- Formula native validators, iOS rendering preparation and attachment paths, Android transformation, and formula-related changed-file inventory. The implementations apply bounded source length and nesting checks; that observation is not a complete security assessment.
- Dependency pins `android/app/build.gradle.kts:179` and `ios/NotesTakingAppiOS.xcodeproj/project.pbxproj:784`; bundled notice directories exist. License completeness and vulnerability status not verified.
- Independently executed from Android: `./gradlew testDebugUnitTest` exit 0, all tasks up to date (not fresh test execution); `bash harness/scripts/check-full-source-rules.sh` exit 0.
- Independently executed from iOS: `xcodebuild -project NotesTakingAppiOS.xcodeproj -scheme NotesTakingAppiOS -destination 'platform=iOS Simulator,name=iPhone 16e' -derivedDataPath /tmp/formula-review-derived test -enableCodeCoverage YES` exit 74: simulator service unavailable and package hosts inaccessible; `bash harness/scripts/check-full-source-rules.sh` exit 1: Swift package/AST checker could not run in sandbox.
- Common root: `bash harness/scripts/check-quick-change.sh --platform android .scratch/2026-12-20-note-editor-formulas` and equivalent `--platform ios` each exit 0 (record mode only, not runtime acceptance).

## Disposition

Block completion; fix the confirmed rendering defect and perform a fresh complete independent review with executable simulator/device, full test and security evidence. No production files were changed by this review.
