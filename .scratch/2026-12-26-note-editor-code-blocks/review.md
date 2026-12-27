# Evaluation

Independent review of the whole change, slices US-1 to US-4, on Android `9bc1829` and iOS `ace1f2f`, 2026-12-27.

## Platform Hard Gate

- Platform Capability Matrix present in the plan's platform contract: Yes
- Minimum, target, and important API boundaries explicitly tested: Yes
- Unsupported environment policy is `fail_loudly`: Yes
- Real instrumented platform-boundary test passed: Yes
- Platform proof includes real-boundary evidence, not only fake or JVM tests: Yes

The plan has no version-gated path, so only the target runtimes (Android API 34, iOS 26.5) are required.

## Rule Applicability Hard Gate

- Complete approved matrix exists in the feature specification: Yes
- The Code Review part includes all ten reconciliation rows: Yes
- The Test Review part includes all ten reconciliation rows: Yes
- Every `Not applicable` / exception decision is supported by the diff and cited approval: Yes

## Visual Verification Hard Gate

- Every `UI_contract.md` state has a review capture rendered at its Viewport (Pen frame size and density): Yes
- Every state's structural check (test identifiers present, ordered, bounds within tolerance) passes: Yes
- The user approved every state side by side with its approved design in `ui_verification.json`: Yes
- `ui_verification.json` passes `check-ui-verification-artifact.sh`; no screenshot golden was recorded or compared: Yes
- Reused registered components are called from the changed UI files, and the UI-framework "Registered design-system components" rule passes: Yes
- `check-visual-evidence-contract.sh "$FEATURE_DIR" --evaluate` exits 0: Yes
- Rich-text/inline-formatting appearance claims assert the rendered AnnotatedString span styles: Yes

The structural checks pass with the layout differences the user accepted on 2026-12-27 (`AcceptedDifferences` in each app).

## Evidence Contract

`check-full-source-rules.sh` ran on both full trees and exits 0. `check-evaluation-fix-contract.sh --evaluation` ran for
both platforms on this report.

## Verdict

**Revise**

Six Required Findings. Findings 1 and 2 are defects of the Android highlighter, shown on the real engine. Finding 3 is a
failing required gate. Findings 4 to 6 are small rule and test gaps.

## Required Follow-Up

- Missing evidence: Android tests of an unavailable, refused, dropped and slow engine; tests of a failed code-only save;
  iOS tests of Copy draft with code and of the line numbers.
- Required fixes: Findings 1, 2 and 4 in code; Finding 3 by a package update or the user's recorded acceptance;
  Findings 5 and 6 in tests and in the acceptance mapping.
- Next review trigger: all six findings closed through `harness-fix`, with the Android highlighter classes rerun on a device.

# Code Review

## Review Scope and Evidence Provenance

| Item | Value |
|---|---|
| Change / slice | note-editor-code-blocks, US-1 to US-4, Android and iOS |
| Current commit; merge base or prior reviewed commit | Android `9bc1829` from `b30ce5f`; iOS `ace1f2f` from `860c51b`; common `a57c4a2`, slices recorded from `d4a81cc` to `817f98d` |
| Baselines reviewed | `intent.md`, five `specs/` deltas, `implementation-plan.md`, `tasks.md`, `summary.md`, `ui_verification.json`, Test Review part |
| Changed production and test files reviewed | Android 67 production and 58 test files; iOS 79 production and 35 test files; the vendored highlight.js was checked as a bundled asset, not line by line |
| Independently executed checks | Builds, unit tests, coverage, lint, full source rules, suppression audit, secrets, dependencies, release settings, traceability, platform and visual validators, affected device classes, two probe tests in a scratch copy |
| Recorded / up-to-date / skipped checks | Recorded: conformance captures and the user's approvals, full UI suites of 2026-12-27. Not run here: full UI suites (they need the user's approval) |

## Rule Applicability Reconciliation

| Rule ID | Approved decision / rationale | Trigger observed | Evidence checked | Result |
|---|---|---|---|---|
| ARCH | Required | New domain rules, engines and stores | Domain free of platform types, engines and stores in data, views only render; architecture rules exit 0 | PASS |
| IMPL | Required | New branches and fallbacks | The Android fallback for a failing engine is not complete (Findings 1 and 2) | REVISION REQUIRED |
| TEST | Required | New behavior on both apps | Suites and coverage pass; outcomes without a test in Findings 5 and 6 | REVISION REQUIRED |
| SUI | Required | New card, sheets and theme | Stateless views, test identifiers, tokens and registered components; view rules exit 0 | PASS |
| L10N | Required | New labels | All new texts in string resources and the string catalog; localization checks exit 0 | PASS |
| NAV | Not applicable, no route or back-stack change | None | Diff has no route, destination or tab change | N/A |
| API | Not applicable, no endpoint or contract change | None | OpenAPI unchanged; note content stays an opaque string | N/A |
| OBS | Required | New logs for the engine and the theme | Logs hold no note text; the tag and the subsystem break the rule (Finding 4) | REVISION REQUIRED |
| ANL | Not applicable, no analytics | None | Diff sends no event | N/A |
| SEC | Required | Bundled script, engine, clipboard, stored content, dependency files | Isolated engine, code passed as data, size bound, strict parsing, plain clipboard, licences present, secrets check exit 0; the Android dependency check fails (Finding 3) | REVISION REQUIRED |

## Requirement-to-Production Traceability

Entry points are given as Android / iOS.

| Source ID | Required behavior | Production entry point | Completion / cleanup path | Test evidence | Result |
|---|---|---|---|---|---|
| code-blocks#FR-006 | Keep typed code as typed | `EditorCodeInput.kt`, `EditorSegments.kt` / `CodeField.swift` | text change goes to `partChanged`, then `EditHistory` and the draft | Test Review row | PASS |
| code-blocks#AC-006 | No automatic changes | `EditorCodeInput.kt`, `EditorSegments.kt` / `CodeField.swift` | text change goes to `partChanged`, then `EditHistory` and the draft | Test Review row | PASS |
| code-blocks#AC-007 | Enter inside code | `EditorCodeInput.kt`, `EditorSegments.kt` / `CodeField.swift` | text change goes to `partChanged`, then `EditHistory` and the draft | Test Review row | PASS |
| code-blocks#AC-008 | Paste into code | `EditorCodeInput.kt`, `EditorSegments.kt` / `CodeField.swift` | text change goes to `partChanged`, then `EditHistory` and the draft | Test Review row | PASS |
| code-blocks#AC-009 | No formatting in code | `EditorCodeInput.kt`, `EditorSegments.kt` / `CodeField.swift` | text change goes to `partChanged`, then `EditHistory` and the draft | Test Review row | PASS |
| code-blocks#AC-010 | Tools on selected code | `EditorCodeInput.kt`, `EditorSegments.kt` / `CodeField.swift` | text change goes to `partChanged`, then `EditHistory` and the draft | Test Review row | PASS |
| code-blocks#FR-007 | Show code with line numbers | `EditorCodeCard.kt` / `CodeCard.swift` | redrawn from the body state | Test Review row | PASS |
| code-blocks#AC-011 | Line numbers | `EditorCodeCard.kt` / `CodeCard.swift` | redrawn from the body state | Test Review row | PASS |
| code-blocks#AC-012 | Long line | `EditorCodeCard.kt` / `CodeCard.swift` | redrawn from the body state | Test Review row | PASS |
| code-blocks#AC-013 | Large text | `EditorCodeCard.kt` / `CodeCard.swift` | redrawn from the body state | Test Review row | PASS |
| code-blocks#AC-014 | Screen reader | `EditorCodeCard.kt` / `CodeCard.swift` | redrawn from the body state | Test Review row | PASS |
| code-blocks#AC-057 | Dark theme | `EditorCodeCard.kt` / `CodeCard.swift` | redrawn from the body state | Test Review row | PASS |
| code-blocks#FR-008 | Move between code and the surrounding text | `EditorSegments.kt`, `EditorFieldEdges.kt` / `EditorSegments.swift`, `CodeField.swift` | domain edge rules in `CodeBlocks.kt` / `StyledText+Code.swift` | Test Review row | PASS |
| code-blocks#AC-015 | Place the cursor | `EditorSegments.kt`, `EditorFieldEdges.kt` / `EditorSegments.swift`, `CodeField.swift` | domain edge rules in `CodeBlocks.kt` / `StyledText+Code.swift` | Test Review row | PASS |
| code-blocks#AC-016 | Write around a code block | `EditorSegments.kt`, `EditorFieldEdges.kt` / `EditorSegments.swift`, `CodeField.swift` | domain edge rules in `CodeBlocks.kt` / `StyledText+Code.swift` | Test Review row | PASS |
| code-blocks#AC-017 | A selection stays in one part | `EditorSegments.kt`, `EditorFieldEdges.kt` / `EditorSegments.swift`, `CodeField.swift` | domain edge rules in `CodeBlocks.kt` / `StyledText+Code.swift` | Test Review row | PASS |
| code-blocks#AC-036 | Edit selected code | `EditorSegments.kt`, `EditorFieldEdges.kt` / `EditorSegments.swift`, `CodeField.swift` | domain edge rules in `CodeBlocks.kt` / `StyledText+Code.swift` | Test Review row | PASS |
| code-blocks#AC-019 | Backspace at the start of a block | `EditorSegments.kt`, `EditorFieldEdges.kt` / `EditorSegments.swift`, `CodeField.swift` | domain edge rules in `CodeBlocks.kt` / `StyledText+Code.swift` | Test Review row | PASS |
| code-blocks#AC-020 | Backspace on a blank line after a block | `EditorSegments.kt`, `EditorFieldEdges.kt` / `EditorSegments.swift`, `CodeField.swift` | domain edge rules in `CodeBlocks.kt` / `StyledText+Code.swift` | Test Review row | PASS |
| code-blocks#AC-021 | Backspace on a text line after a block | `EditorSegments.kt`, `EditorFieldEdges.kt` / `EditorSegments.swift`, `CodeField.swift` | domain edge rules in `CodeBlocks.kt` / `StyledText+Code.swift` | Test Review row | PASS |
| code-blocks#AC-022 | Delete key next to a block | `EditorSegments.kt`, `EditorFieldEdges.kt` / `EditorSegments.swift`, `CodeField.swift` | domain edge rules in `CodeBlocks.kt` / `StyledText+Code.swift` | Test Review row | PASS |
| code-blocks#FR-009 | Keep code blocks in history, notes and drafts | `NoteContentJsonCodec.kt`, `DraftCodeJson.kt` / `NoteDocument`, `DraftText` | existing sync, draft and conflict flow | Test Review row | PASS |
| code-blocks#AC-023 | History | `NoteContentJsonCodec.kt`, `DraftCodeJson.kt` / `NoteDocument`, `DraftText` | existing sync, draft and conflict flow | Test Review row | PASS |
| code-blocks#AC-024 | Saved like text | `NoteContentJsonCodec.kt`, `DraftCodeJson.kt` / `NoteDocument`, `DraftText` | existing sync, draft and conflict flow | Test Review row | PASS |
| code-blocks#AC-025 | Same code on both platforms | `NoteContentJsonCodec.kt`, `DraftCodeJson.kt` / `NoteDocument`, `DraftText` | existing sync, draft and conflict flow | Test Review row | PASS |
| code-blocks#AC-026 | Drafts and conflict recovery | `NoteContentJsonCodec.kt`, `DraftCodeJson.kt` / `NoteDocument`, `DraftText` | existing sync, draft and conflict flow | Test Review row | PASS |
| code-blocks#AC-027 | Read-only note | `NoteContentJsonCodec.kt`, `DraftCodeJson.kt` / `NoteDocument`, `DraftText` | existing sync, draft and conflict flow | Test Review row | PASS |
| code-blocks#AC-028 | Code blocks stored earlier | `NoteContentJsonCodec.kt`, `DraftCodeJson.kt` / `NoteDocument`, `DraftText` | existing sync, draft and conflict flow | Test Review row | PASS |
| code-blocks#AC-029 | Code block that cannot be kept | `NoteContentJsonCodec.kt`, `DraftCodeJson.kt` / `NoteDocument`, `DraftText` | existing sync, draft and conflict flow | Test Review row | PASS |
| code-blocks#AC-030 | Notes without code | `NoteContentJsonCodec.kt`, `DraftCodeJson.kt` / `NoteDocument`, `DraftText` | existing sync, draft and conflict flow | Test Review row | PASS |
| code-blocks#AC-031 | Search and previews | `NoteContentJsonCodec.kt`, `DraftCodeJson.kt` / `NoteDocument`, `DraftText` | existing sync, draft and conflict flow | Test Review row | PASS |
| code-blocks#FR-010 | Copy and paste code as plain text | copy, cut and paste of the fields; Copy draft | system clipboard, plain text only | Test Review row | PASS |
| code-blocks#AC-032 | Paste into note text | copy, cut and paste of the fields; Copy draft | system clipboard, plain text only | Test Review row | PASS |
| code-blocks#AC-034 | Paste outside the body | copy, cut and paste of the fields; Copy draft | system clipboard, plain text only | Test Review row | PASS |
| code-blocks#AC-035 | Copy draft includes code | copy, cut and paste of the fields; Copy draft | system clipboard, plain text only | Test Review row | PASS |
| code-blocks#FR-011 | Offer code block actions in an options sheet | `EditorCodeSheets.kt` / `CodeSheets.swift` | sheet state cleared on choice and on dismiss | Test Review row | PASS |
| code-blocks#AC-052 | Open the options | `EditorCodeSheets.kt` / `CodeSheets.swift` | sheet state cleared on choice and on dismiss | Test Review row | PASS |
| code-blocks#AC-053 | Options that cannot edit | `EditorCodeSheets.kt` / `CodeSheets.swift` | sheet state cleared on choice and on dismiss | Test Review row | PASS |
| code-blocks#AC-054 | Dismiss without a choice | `EditorCodeSheets.kt` / `CodeSheets.swift` | sheet state cleared on choice and on dismiss | Test Review row | PASS |
| code-blocks#AC-055 | Keyboard after the options sheet | `EditorCodeSheets.kt` / `CodeSheets.swift` | sheet state cleared on choice and on dismiss | Test Review row | PASS |
| code-blocks#FR-001 | Edit code in a dedicated block | Code tile, `EditorCodeActions.insert` / `insertCode()` | one history step, focus request consumed by the field | Test Review row | PASS |
| code-blocks#AC-001 | Edit code in a dedicated block | Code tile, `EditorCodeActions.insert` / `insertCode()` | one history step, focus request consumed by the field | Test Review row | PASS |
| code-blocks#AC-037 | Line with text | Code tile, `EditorCodeActions.insert` / `insertCode()` | one history step, focus request consumed by the field | Test Review row | PASS |
| code-blocks#AC-038 | Blank line | Code tile, `EditorCodeActions.insert` / `insertCode()` | one history step, focus request consumed by the field | Test Review row | PASS |
| code-blocks#AC-039 | Selection | Code tile, `EditorCodeActions.insert` / `insertCode()` | one history step, focus request consumed by the field | Test Review row | PASS |
| code-blocks#AC-040 | Closed toggle | Code tile, `EditorCodeActions.insert` / `insertCode()` | one history step, focus request consumed by the field | Test Review row | PASS |
| code-blocks#FR-002 | Select syntax highlighting | language sheet, `EditorHighlighting.kt`, `SandboxCodeHighlighter.kt` / `JavaScriptCodeHighlighter.swift` | tokens stored by block with their code | see AC-002, AC-043, AC-044 | REVISION REQUIRED |
| code-blocks#AC-002 | Select syntax highlighting | language sheet, `EditorHighlighting.kt`, `SandboxCodeHighlighter.kt` / `JavaScriptCodeHighlighter.swift` | tokens stored by block with their code | Finding 2 | REVISION REQUIRED |
| code-blocks#AC-041 | Languages offered | language sheet, `EditorHighlighting.kt`, `SandboxCodeHighlighter.kt` / `JavaScriptCodeHighlighter.swift` | tokens stored by block with their code | Test Review row | PASS |
| code-blocks#AC-042 | Plain Text | language sheet, `EditorHighlighting.kt`, `SandboxCodeHighlighter.kt` / `JavaScriptCodeHighlighter.swift` | tokens stored by block with their code | Test Review row | PASS |
| code-blocks#AC-043 | Highlighting follows typing | language sheet, `EditorHighlighting.kt`, `SandboxCodeHighlighter.kt` / `JavaScriptCodeHighlighter.swift` | tokens stored by block with their code | Finding 2 | REVISION REQUIRED |
| code-blocks#AC-044 | Highlighting fails | language sheet, `EditorHighlighting.kt`, `SandboxCodeHighlighter.kt` / `JavaScriptCodeHighlighter.swift` | tokens stored by block with their code | Findings 1 and 2 | REVISION REQUIRED |
| code-blocks#AC-045 | Language of a new block | language sheet, `EditorHighlighting.kt`, `SandboxCodeHighlighter.kt` / `JavaScriptCodeHighlighter.swift` | tokens stored by block with their code | Test Review row | PASS |
| code-blocks#AC-056 | Keyboard after the language choice | language sheet, `EditorHighlighting.kt`, `SandboxCodeHighlighter.kt` / `JavaScriptCodeHighlighter.swift` | tokens stored by block with their code | Test Review row | PASS |
| code-blocks#FR-003 | Recover an unknown stored language | `CodeLanguage` read of the stored name | stored name kept until a choice | Test Review row | PASS |
| code-blocks#AC-003 | Recover an unknown stored language | `CodeLanguage` read of the stored name | stored name kept until a choice | Test Review row | PASS |
| code-blocks#AC-046 | No stored language | `CodeLanguage` read of the stored name | stored name kept until a choice | Test Review row | PASS |
| code-blocks#FR-004 | Copy a snippet | options sheet, Copy | feedback cleared after 2 s by a cancellable job | Test Review row | PASS |
| code-blocks#AC-004 | Copy a snippet | options sheet, Copy | feedback cleared after 2 s by a cancellable job | Test Review row | PASS |
| code-blocks#AC-047 | Exactly the code | options sheet, Copy | feedback cleared after 2 s by a cancellable job | Test Review row | PASS |
| code-blocks#AC-048 | Feedback is announced | options sheet, Copy | feedback cleared after 2 s by a cancellable job | Test Review row | PASS |
| code-blocks#AC-049 | Empty block | options sheet, Copy | feedback cleared after 2 s by a cancellable job | Test Review row | PASS |
| code-blocks#FR-005 | Delete an editable code block | options sheet, Delete, `removeCodeBlock` / `StyledText+Code.swift` | one history step | Test Review row | PASS |
| code-blocks#AC-005 | Delete an editable code block | options sheet, Delete, `removeCodeBlock` / `StyledText+Code.swift` | one history step | Test Review row | PASS |
| code-blocks#AC-050 | Delete and Undo | options sheet, Delete, `removeCodeBlock` / `StyledText+Code.swift` | one history step | Test Review row | PASS |
| code-blocks#AC-051 | No other way to delete | options sheet, Delete, `removeCodeBlock` / `StyledText+Code.swift` | one history step | Test Review row | PASS |
| document-blocks#FR-001 | Offer the basic block catalog | `EditorBlocksPanel.kt` / `EditorBlocksPanel.swift` | panel closed on choice, Add or Back | Test Review row | PASS |
| document-blocks#AC-001 | Offer the basic block catalog | `EditorBlocksPanel.kt` / `EditorBlocksPanel.swift` | panel closed on choice, Add or Back | Test Review row | PASS |
| note-editor#FR-017 | Protect unsupported content and limit the toolbar actions | `NoteContentJsonCodec.kt` / `NoteDocument`, toolbar | read-only or editable by class | Test Review row | PASS |
| note-editor#AC-028 | Unsupported document | `NoteContentJsonCodec.kt` / `NoteDocument`, toolbar | read-only or editable by class | Test Review row | PASS |
| note-editor#AC-029 | Toolbar actions | `NoteContentJsonCodec.kt` / `NoteDocument`, toolbar | read-only or editable by class | Test Review row | PASS |
| note-editor#AC-030 | Keyboard | `NoteContentJsonCodec.kt` / `NoteDocument`, toolbar | read-only or editable by class | Test Review row | PASS |
| note-editor#AC-040 | Edit supported content | `NoteContentJsonCodec.kt` / `NoteDocument`, toolbar | read-only or editable by class | Test Review row | PASS |
| note-editor#AC-041 | Save supported content | `NoteContentJsonCodec.kt` / `NoteDocument`, toolbar | read-only or editable by class | Test Review row | PASS |
| note-editor#FR-035 | Choose a line's block type | `EditorBlocksPanel.kt` / `EditorBlocksPanel.swift` | panel closed on choice, Add or Back | Test Review row | PASS |
| note-editor#AC-160 | Open the blocks panel | `EditorBlocksPanel.kt` / `EditorBlocksPanel.swift` | panel closed on choice, Add or Back | Test Review row | PASS |
| note-editor#AC-161 | Apply a type | `EditorBlocksPanel.kt` / `EditorBlocksPanel.swift` | panel closed on choice, Add or Back | Test Review row | PASS |
| note-editor#AC-162 | Close the panel | `EditorBlocksPanel.kt` / `EditorBlocksPanel.swift` | panel closed on choice, Add or Back | Test Review row | PASS |
| note-editor#AC-187 | Advanced blocks are not yet available | `EditorBlocksPanel.kt` / `EditorBlocksPanel.swift` | panel closed on choice, Add or Back | Test Review row | PASS |
| note-editor#AC-163 | Add unavailable | `EditorBlocksPanel.kt` / `EditorBlocksPanel.swift` | panel closed on choice, Add or Back | Test Review row | PASS |
| note-editor#FR-019 | Open the text-format row | `EditorFormatRow.kt` / `EditorFormatRow.swift` | row state follows access | Test Review row | PASS |
| note-editor#AC-058 | Open the row | `EditorFormatRow.kt` / `EditorFormatRow.swift` | row state follows access | Test Review row | PASS |
| note-editor#AC-059 | Link and formula in the row | `EditorFormatRow.kt` / `EditorFormatRow.swift` | row state follows access | Test Review row | PASS |
| note-editor#AC-060 | Controls keep focus | `EditorFormatRow.kt` / `EditorFormatRow.swift` | row state follows access | Test Review row | PASS |
| note-editor#AC-061 | Collapse | `EditorFormatRow.kt` / `EditorFormatRow.swift` | row state follows access | Test Review row | PASS |
| note-editor#AC-062 | Row follows access | `EditorFormatRow.kt` / `EditorFormatRow.swift` | row state follows access | Test Review row | PASS |
| app-navigation-and-settings#FR-005 | Show the app in light or dark theme | `Theme.kt`, `AppColors.kt` / `ThemeColors.swift`, `WindowTheme.swift` | follows the device configuration | Test Review row | PASS |
| app-navigation-and-settings#AC-008 | Dark theme in effect | `Theme.kt`, `AppColors.kt` / `ThemeColors.swift`, `WindowTheme.swift` | follows the device configuration | Test Review row | PASS |
| app-navigation-and-settings#AC-009 | Light theme in effect | `Theme.kt`, `AppColors.kt` / `ThemeColors.swift`, `WindowTheme.swift` | follows the device configuration | Test Review row | PASS |
| app-navigation-and-settings#AC-010 | Device setting changes while the app is open | `Theme.kt`, `AppColors.kt` / `ThemeColors.swift`, `WindowTheme.swift` | follows the device configuration | Test Review row | PASS |
| app-navigation-and-settings#AC-011 | Readable in both themes | `Theme.kt`, `AppColors.kt` / `ThemeColors.swift`, `WindowTheme.swift` | follows the device configuration | Test Review row | PASS |
| app-navigation-and-settings#AC-012 | Note content in dark theme | `Theme.kt`, `AppColors.kt` / `ThemeColors.swift`, `WindowTheme.swift` | follows the device configuration | Test Review row | PASS |
| app-navigation-and-settings#AC-013 | System bars | `Theme.kt`, `AppColors.kt` / `ThemeColors.swift`, `WindowTheme.swift` | follows the device configuration | Test Review row | PASS |
| app-navigation-and-settings#AC-014 | Start in dark | `Theme.kt`, `AppColors.kt` / `ThemeColors.swift`, `WindowTheme.swift` | follows the device configuration | Test Review row | PASS |
| settings-tab#FR-007 | Choose the app theme | Theme row, `ThemeViewModel` | `SharedPreferencesThemeRepository.kt` / `ThemeStore.swift` | Test Review row | PASS |
| settings-tab#AC-014 | Theme row | Theme row, `ThemeViewModel` | `SharedPreferencesThemeRepository.kt` / `ThemeStore.swift` | Test Review row | PASS |
| settings-tab#AC-015 | Offer the choices | Theme row, `ThemeViewModel` | `SharedPreferencesThemeRepository.kt` / `ThemeStore.swift` | Test Review row | PASS |
| settings-tab#AC-016 | Choice takes effect at once | Theme row, `ThemeViewModel` | `SharedPreferencesThemeRepository.kt` / `ThemeStore.swift` | Test Review row | PASS |
| settings-tab#AC-017 | Leave without choosing | Theme row, `ThemeViewModel` | `SharedPreferencesThemeRepository.kt` / `ThemeStore.swift` | Test Review row | PASS |
| settings-tab#AC-018 | Default | Theme row, `ThemeViewModel` | `SharedPreferencesThemeRepository.kt` / `ThemeStore.swift` | Test Review row | PASS |
| settings-tab#AC-019 | Light or Dark overrides the device | Theme row, `ThemeViewModel` | `SharedPreferencesThemeRepository.kt` / `ThemeStore.swift` | Test Review row | PASS |
| settings-tab#AC-020 | Kept after restart | Theme row, `ThemeViewModel` | `SharedPreferencesThemeRepository.kt` / `ThemeStore.swift` | Test Review row | PASS |
| settings-tab#AC-021 | Kept after sign-out | Theme row, `ThemeViewModel` | `SharedPreferencesThemeRepository.kt` / `ThemeStore.swift` | Test Review row | PASS |
| intent#SC-001 | Same characters and language on both platforms | `NoteContentJsonCodec.kt`, `DraftCodeJson.kt` / `NoteDocument`, `DraftText` | existing sync, draft and conflict flow | Test Review row | PASS |
| intent#SC-002 | Copied code equals the code, plain, adds no block | copy, cut and paste of the fields; Copy draft | system clipboard, plain text only | Test Review row | PASS |
| intent#SC-003 | Fifteen languages color a sample | language sheet, `EditorHighlighting.kt`, `SandboxCodeHighlighter.kt` / `JavaScriptCodeHighlighter.swift` | tokens stored by block with their code | Test Review row | PASS |
| intent#SC-004 | Notes without code stored exactly as before | `NoteContentJsonCodec.kt`, `DraftCodeJson.kt` / `NoteDocument`, `DraftText` | existing sync, draft and conflict flow | Test Review row | PASS |
| intent#SC-005 | No edit removes a block or changes its code from outside | `EditorSegments.kt`, `EditorFieldEdges.kt` / `EditorSegments.swift`, `CodeField.swift` | domain edge rules in `CodeBlocks.kt` / `StyledText+Code.swift` | Test Review row | PASS |
| intent#SC-006 | Every screen dark and in contrast | `Theme.kt`, `AppColors.kt` / `ThemeColors.swift`, `WindowTheme.swift` | follows the device configuration | Test Review row | PASS |
| intent#SC-007 | Light screens look as before | `Theme.kt`, `AppColors.kt` / `ThemeColors.swift`, `WindowTheme.swift` | follows the device configuration | Test Review row | PASS |
| intent#SC-008 | Theme kept after restart and sign-out | Theme row, `ThemeViewModel` | `SharedPreferencesThemeRepository.kt` / `ThemeStore.swift` | Test Review row | PASS |
| intent#SC-009 | Sheets end 12 above the keyboard | add-name, rename and description sheets | keyboard inset applied once | Test Review row | PASS |

## State Completion and Reachability Audit

| Changed state, callback, job, or listener | Set / entry point | Production completion or cleanup call site | Test-only substitute? | Result |
|---|---|---|---|---|
| `highlights` by block | `EditorHighlighting.kt`, `EditorViewModel+Code.swift` on open, edit and language choice | replaced by the next result; a late result is dropped when the code has changed | No | PASS |
| Android `Engine.sandbox`, `Engine.isolate` | `SandboxCodeHighlighter.start()` | `Engine.close()` after a caught failure; not reached for an uncaught exception or a cancelled connection (Findings 1 and 2) | No | REVISION REQUIRED |
| iOS `JSContext` | first `highlight` call on the actor | kept for the app's life; `failed` stops new attempts | No | PASS |
| Options and language sheet state | card controls | cleared by a choice, Cancel and dismiss | No | PASS |
| Copied feedback job | Copy option | cleared after 2 s; cancelled by the next copy and with the ViewModel | No | PASS |
| Focus and keyboard request | Code tile, tap on empty space | consumed by the target field | No | PASS |
| Theme choice | Theme row | saved, then applied to the window or activity at once; read before the first frame | No | PASS |

## Invariant Audit

`intent.md` lists no `INV-#`: the workspace dates from before the invariants rule (2026-12-28).

| Invariant | Across slices | Restart | Offline | Retry | Result |
|---|---|---|---|---|---|
| None listed | N/A — none listed | N/A — none listed | N/A — none listed | N/A — none listed | N/A |

## Runtime Hazard Audit

| Hazard | Applies? | Code path checked | Test or evidence | Result |
|---|---|---|---|---|
| Overlapping calls, late responses, token refresh | Yes | highlighting passes in `EditorHighlighting.kt` and `EditorViewModel+Code.swift`; results compared with the current code | `typingDoesNotWaitAndTheLatestCodeIsColoredAfterARunningPass`, `colorsFollowAnEditUntilNewOnesArrive` | PASS |
| Retry after an unknown outcome | Yes | code is saved by the existing versioned note save; this change adds no write | existing sync classes; `NoteEditorSyncJourneyTest` 20 of 20 here | PASS |
| Process death, background, resume | Yes | encrypted draft with code ranges; Android engine process ending or refusing its connection | drafts: `testACodeDraftSurvivesLeavingAndRestart`; engine: review probe shows the uncaught exception (Finding 1) | REVISION REQUIRED |
| Permission revoked during use | No — the change uses no runtime permission | manifest and Info.plist diff | manifest and Info.plist diff | N/A |
| Cancellation, leaks, main-thread work | Yes | cancelled connection in `SandboxCodeHighlighter.start()`; work runs off the main thread on both apps | review probe: no later run is colored (Finding 2) | REVISION REQUIRED |
| Upgrade with existing data | Yes | stored notes, drafts without code ranges, no saved theme | `storedBlocksReadAndWriteBackUnchanged`, `aDraftKeepsItsBlocksAndOneWrittenWithoutThemOpensAsBefore`, `systemIsInEffectWhenNoChoiceIsSavedOrItCannotBeRead` and their iOS equals | PASS |
| Build, dependency, or native library change | Yes | two libraries added in `android/app/build.gradle.kts`; highlight.js bundled in both apps | `check-dependencies.py --platform android` exits 1 (Finding 3); iOS exits 0 | REVISION REQUIRED |

## Build & Test Results

| Check | Exit code | Commit | Provenance | Result | Failure detail / scope |
|---|---:|---|---|---|---|
| Android build (`assembleDebug`) | 0 | `9bc1829` | Independently executed | PASS | |
| iOS build (`xcodebuild`, simulator) | 0 | `ace1f2f` | Independently executed | PASS | built for testing |
| Android unit + integration (`testDebugUnitTest --rerun`) | 0 | `9bc1829` | Independently executed | PASS | 866 tests, 0 failures, 0 skipped |
| iOS unit + integration (`xcodebuild test`) | 0 | `ace1f2f` | Independently executed | PASS | no failure |
| Android coverage | 0 | `9bc1829` | Independently executed | PASS | 85.05% (3448/4054); `ThemeViewModel` and `EditorHighlighting` 100% |
| iOS coverage | 0 | `ace1f2f` | Independently executed | PASS | 92.93% (5718/6153); new files 90% or more |
| Android device tests, 8 affected classes | 0 | `9bc1829` | Independently executed | PASS | 63 tests, 0 failures; own API 34 emulator |
| iOS device tests, 9 affected classes | 65 | `ace1f2f` | Independently executed | Superseded by the next row | 46 of 55 passed; the 9 others found a light app on a dark simulator |
| iOS theme classes and `testEditorLinkBarDark`, rerun | 0 | `ace1f2f` | Independently executed | PASS | Same build and simulator after a restart: 15 of 15, with all 9 above. 10 also passed on a second new simulator. The cause of the first result is not established |
| Android review probes, scratch copy | 1 | `9bc1829` | Independently executed | FAIL | 2 of 2 fail (Findings 1 and 2); not part of the app |
| `ktlintCheck`, `detekt` | 0 | `9bc1829` | Independently executed | PASS | |
| `lintDebug` | 0 | `9bc1829` | Independently executed | PASS | |
| `swiftlint` | 0 | `ace1f2f` | Independently executed | PASS | 40 warnings, none serious |
| `check-full-source-rules.sh`, both apps | 0 | both | Independently executed | PASS | Complete source tree |
| `check-secrets.py`, `check-release-config.py`, both apps | 0 | both | Independently executed | PASS | |
| `check-dependencies.py --platform ios` | 0 | `ace1f2f` | Independently executed | PASS | 4 packages |
| `check-dependencies.py --platform android` | 1 | `9bc1829` | Independently executed | FAIL | two HIGH results, Finding 3 |
| Acceptance traceability, platform and visual validators, both apps | 0 | both | Independently executed | PASS | Android 137 and iOS 166 rows; 82 states |
| Suppression audit | 0 | both | Independently executed | PASS | No new suppression in app code. `.swiftlint.yml` leaves out one build folder of the linked harness |
| Full UI suites | 0 | before the last test and preview changes | Recorded | Not run | They need the user's approval |

## Rule Detail Findings

- [x] ARCH: layer boundaries, state ownership and DI scope hold.
- [ ] IMPL: the Android engine fallback misses failures that the library reports (Findings 1 and 2).
- [ ] TEST: outcomes without a test in Findings 5 and 6.
- [x] No unrelated changes: None in app code.
- [x] UI: 82 states approved by the user on 2026-12-27; remaining differences: those in `AcceptedDifferences`, and the
  missing iOS `folders_shared_add`, all accepted by the user.
- [ ] SEC: rule loaded; no secret, no note text in logs, drafts stay encrypted; the dependency gate fails (Finding 3).

## Release Risk

**Level**: medium — an Android device whose engine connection fails can close the app while a note with code is open.
Backward compatible: yes. Feature flag: no. Force update: no. Backend dependency: no.

## Required Findings

1. `android/app/src/main/java/com/example/notesapp/data/highlight/SandboxCodeHighlighter.kt:65-97` — An engine connection
   failure can crash the app instead of showing plain code (AC-044, FR-002, plan fallback). Hazard: Process death,
   background, resume. `run()` catches `JavaScriptException`, `IOException` and `IllegalStateException`, but
   `javascriptengine` 1.1.1 reports a refused, dropped or null connection as `RuntimeException`, and can also give
   `SecurityException` or `SandboxUnsupportedException`. The highlighting job in `EditorViewModel.kt:249` has no handler. A probe
   with a refused bind got `RuntimeException: bindService() returned false` out of `highlight`. The probe source is `evidence/review/ReviewProbeTest.kt`. Required: turn every
   engine failure except cancellation into plain code with the engine closed, and keep a test of it.
   > **Fix Status:** Fixed ✅ — every failure but cancellation closes the engine and leaves the code plain; tests of a refused and a forbidden connection ran RED first (commit `e4b4da6` (android); verified: `run-android-instrumented-tests.sh --class com.example.notesapp.CodeHighlighterPlatformTest`, exit 0; 2026-12-28)
2. `android/app/src/main/java/com/example/notesapp/data/highlight/SandboxCodeHighlighter.kt:77-97` — Leaving a note while
   the engine connects switches highlighting off until the app restarts (AC-002, AC-043). Hazard: Cancellation, leaks,
   main-thread work. Cancelling the connect future only unbinds; the library still counts the service as bound, so each
   later connection throws `IllegalStateException`. A probe on the real engine cancelled one connection; three later
   runs, 3 s apart, all returned no colors. Required: do not let the caller's cancellation cancel the connection (for example,
   finish connecting in an app-owned scope), and keep a test of it.
   > **Fix Status:** Fixed ✅ — the process keeps the connection and waits for it apart from the caller; `leavingWhileTheEngineConnectsKeepsHighlightingUsable` ran RED first (commit `e4b4da6` (android); verified: `run-android-instrumented-tests.sh --class com.example.notesapp.CodeHighlighterPlatformTest`, exit 0; 2026-12-28)
3. `android/app/build.gradle.kts:167-184` — `check-dependencies.py --platform android` exits 1. Hazard: Build, dependency,
   or native library change. HIGH: `com.google.guava:guava` 32.1.3-android (GHSA-xxph-c9ww-hj94) and
   `com.google.protobuf:protobuf-javalite` 4.26.1 (GHSA-735f-pc8j-v9w8). Both come from packages that were there before
   this change, not from the two it adds, but the check is required because the dependency file changed, and no accepted
   exception is recorded. Required: update the packages, or record the user's acceptance.
   > **Fix Status:** Fixed ✅ — per the user's decision of 2026-12-28: MediaPipe removed, Guava raised to 33.7.2-android by a constraint; nothing accepted (commit `e4b4da6` (android); verified: `check-dependencies.py --platform android`, exit 0; 2026-12-28)
4. `android/app/src/main/java/com/example/notesapp/data/theme/SharedPreferencesThemeRepository.kt:13`,
   `ios/NotesTakingAppiOS/Data/Highlight/JavaScriptCodeHighlighter.swift:9` — New logs break rule OBS. The Android tag is
   `ThemeRepository` without the mandatory `NotesApp/` prefix; the iOS logger hard-codes its subsystem instead of
   `Bundle.main.bundleIdentifier`. Required: use the prefix and the bundle identifier.
   > **Fix Status:** Fixed ✅ — tag `NotesApp/ThemeRepository`; subsystem from the bundle identifier (commit `e4b4da6` (android), `127d0b0` (ios); verified: `check-full-source-rules.sh` on both apps, exit 0; 2026-12-28)
5. `android/app/src/androidTest/java/com/example/notesapp/CodeHighlighterPlatformTest.kt` — No Android test covers an
   engine that is unsupported, refused, dropped or over its time limit, although the plan says the fallback is tested in
   US-2. AC-044 is proven only with a fake that returns nothing, an oversized block and the token parser. Required: a test
   for each of these outcomes with the production highlighter.
   > **Fix Status:** Fixed ✅ — device tests of an unsupported, refused, forbidden, dropped and too slow engine and of leaving while it connects (commit `e4b4da6` (android); verified: `run-android-instrumented-tests.sh --class com.example.notesapp.CodeHighlighterPlatformTest` (10 tests), exit 0; 2026-12-28)
6. `ios/NotesTakingAppiOSTests/NoteEditorCodeBlockTests.swift:104-143`,
   `.scratch/2026-12-26-note-editor-code-blocks/summary.md` (US-1 Tests) — Acceptance rows without proof. No test on
   either app fails the save of a code-only change and retries it (AC-024). On iOS no test uses Copy draft with code
   (AC-035) or reads the line numbers (AC-011). Several iOS rows also name tests that prove another scenario: AC-024
   names undo tests, AC-029 draft tests, AC-026 storage tests, AC-050 a toolbar test. AC-026, AC-029 and AC-050 are
   proven by other tests, named in the Test Review. Required: add the missing tests and correct the iOS mapping.
   > **Fix Status:** Fixed ✅ — failed-save tests on both apps, iOS Copy draft, line-number and Delete and Undo tests; iOS rows and tags corrected (commit `e4b4da6` (android), `127d0b0` and `2fbaea8` (ios); verified: `check-acceptance-test-traceability.sh --evaluate` on both apps, exit 0; 2026-12-28)

## Optional Findings

- `SandboxCodeHighlighter.kt:97` — the connection has no time limit; an engine that never answers holds the lock and no
  block is colored.
- `EditorHighlighting.kt`, `EditorViewModel+Code.swift` — results of deleted blocks stay in memory until the note closes.
- `EditorHighlighting.kt:24-38` — a passing engine failure keeps a block plain until its code or language changes.
- `ios/NotesTakingAppiOS/Views/Editor/CodeCard.swift:88` — one text view per code line; a very long block draws them all.
- `EditorCodeActions.kt` — 71% unit coverage (44/62); the uncovered paths are covered by device tests.
- `implementation-plan.md` names `di/EditorModule.kt`, which does not exist; the binding is in `AuthModule.kt`.
- `summary.md` Open Items still says that the plan awaits approval; `intent.md` says Archived and the living requirements
  were merged before this review.
- iOS Folders has no `folders_shared_add` button, and Android draws it without an action (accepted by the user).

## Verdict

**Fix pass applied; routed to human review.** The 2026-12-27 verdict on Findings 1 to 6 is superseded by the statuses
above. The table rows and check results above show the reviewed commits, before the fix.

> **Fix Pass:** 6/6 findings fixed; 0 unresolved (2026-12-28).

Rule Applicability was reconciled again: all ten decisions are unchanged and no rule is newly triggered.

Remaining risks: not verified on physical devices, on runtimes other than
Android API 34 and iOS 26.5, or on a device whose WebView lacks the sandbox.

# Test Review

## Review Scope and Evidence Provenance

| Item | Value |
|---|---|
| Change / slice; current commit | US-1 to US-4; Android `9bc1829`, iOS `ace1f2f` |
| Baselines reviewed | Approved `specs/` deltas and `intent.md`, the plan's Verification Strategy, `tasks.md`, the four `summary.md` Tests sections |
| Changed production and test files reviewed | As in the Code Review part |

| Command | Exit code | Commit | Provenance | Result / failure detail |
|---|---:|---|---|---|
| Android: `./gradlew testDebugUnitTest --rerun`, `koverXmlReportDebug`, `check-coverage.sh` | 0 | `9bc1829` | Independently executed | 866 tests, 0 failures; 85.05% |
| Android: `run-android-instrumented-tests.sh --class` for `CodeHighlighterPlatformTest`, `NoteEditorCodeCardTest`, `NoteEditorCodeInputPlatformTest`, `NoteEditorCodeJourneyTest`, `DarkThemeJourneyTest`, `ThemeChoiceJourneyTest`, `SheetKeyboardLayoutTest`, `NoteEditorSyncJourneyTest` | 0 | `9bc1829` | Independently executed | 63 tests, 0 failures |
| Android: `am instrument` with two review probes in a scratch copy | 1 | `9bc1829` | Independently executed | 2 of 2 fail, Findings 1 and 2 |
| iOS: `xcodebuild test … -enableCodeCoverage YES` + `check-coverage.sh` | 0 | `ace1f2f` | Independently executed | no failure; 92.93% |
| iOS: `xcodebuild test … -only-testing` for `EditorCodeKeyboardBoundaryTests`, `EditorCodeJourneyTests`, `EditorCodeLanguageJourneyTests`, `DarkThemeJourneyTests`, `DarkThemeSheetTests`, `ThemeChoiceJourneyTests`, `EditorCodeKeyboardLayoutTests`, `SheetKeyboardLayoutTests`, `EditorBlocksJourneyTests` | 65 | `ace1f2f` | Independently executed | 46 of 55 passed; the 9 others expected dark and found light |
| iOS: `xcodebuild test-without-building`, the theme classes and `testEditorLinkBarDark`, same simulator restarted | 0 | `ace1f2f` | Independently executed | 15 of 15, with all 9 above; cause of the first result not established |
| Other mapped device classes and the conformance captures | 0 | slice commits | Recorded | From `summary.md`; not run here |

## Rule Applicability Test Reconciliation

| Rule ID | Approved decision / rationale | Trigger or planned evidence checked | Test / static-check evidence | Result |
|---|---|---|---|---|
| ARCH | Required | Domain rules tested without platform types | Domain tests of both apps; architecture checks exit 0 | PASS |
| IMPL | Required | Each branch and fallback has a test or review evidence | Android engine fallback branches have none (Finding 5) | REVISION REQUIRED |
| TEST | Required | Unit, integration and device layers, coverage gates | Gates pass; outcomes without a test (Finding 6) | REVISION REQUIRED |
| SUI | Required | Device tests by identifier, accessibility, keyboard, conformance | Classes above; visual validators exit 0 | PASS |
| L10N | Required | Localization checks, names for screen readers | Rule checks exit 0; names asserted in the journeys | PASS |
| NAV | Not applicable, no route change | Diff | None needed | N/A |
| API | Not applicable, no contract change | Diff | None needed | N/A |
| OBS | Required | Tests of the fallback paths, review of the logs | Engine fallback paths untested on Android (Finding 5); log names in Finding 4 | REVISION REQUIRED |
| ANL | Not applicable, no analytics | Diff | None needed | N/A |
| SEC | Required | Strict parsing, engine bounds, clipboard, licences | Shared classification cases, `codeIsPassedAsData…`, oversized block, clipboard tests pass; fallback untested on Android (Finding 5) | REVISION REQUIRED |

## Requirement-to-Test Traceability

Run list: the device classes in the table above. All unit tests ran here.

| Source ID | Acceptance Test ID | Required behavior | Test file + method | Production trigger exercised | Observable assertion | Evidence status | Result |
|---|---|---|---|---|---|---|---|
| code-blocks#FR-006 | via its scenarios | Keep typed code as typed | Android tests of AC-006, AC-007, AC-008, AC-009, AC-010. iOS tests of AC-006, AC-007, AC-008, AC-009, AC-010 | as the scenarios below | each scenario below | Independently executed | PASS |
| code-blocks#AC-006 | TC-US-1-PLATFORM, TC-US-1-06 | No automatic changes | Android `EditorViewModelCodeTest`: aPartsFieldChangesOnlyItsOwnText; `NoteEditorCodeJourneyTest`: backClosesTheKeyboardFromCodeAndPutsTheToolbarBack; `NoteEditorCodeInputPlatformTest`: composingAndCommittedInputStaysExactlyAsTypedAndTheAutomaticPeriodIsUndone, aLongLineScrollsSidewaysAloneAndFocusMovesBetweenFieldsWithTheKeyboardOpen, backspaceAtAFieldsStartChangesNothingInCodeOrInTheTextAfterIt. iOS `CodeFieldTests`: codeKeepsTheTextAsTypedWithNoAutomaticChanges, composedInputIsNeitherReportedNorOverwrittenUntilItCommits, theKeyboardsPeriodShortcutIsUndone; `EditorCodeJourneyTests`: testSwipingDownClosesTheKeyboardFromCodeAndPutsTheToolbarBack; `EditorCodeReviewCaptureTests`: testEditorCodeKeyboard, testEditorCodeFormatRow; `EditorCodeKeyboardBoundaryTests`: testTheRealKeyboardAddsAndChangesNothingInCode, testTappingAVisiblePlaceDoesNotScrollTheCodeSideways | shipped app with real gestures and production ViewModel, domain or codec entry point | state, saved content or screen named by the scenario | iOS: executed here, except the classes outside the run list (Recorded) | PASS |
| code-blocks#AC-007 | TC-US-1-07 | Enter inside code | Android `EditorViewModelCodeTest`: aPartsFieldChangesOnlyItsOwnText; `CodeBlocksTest`: fieldEditsStayInOnePartAndUndoAndRedo; `NoteEditorCodeJourneyTest`: addCodeTypeItSaveAndReopen, aNewCodeBlockIsEmptyFocusedAndNumbered. iOS `NoteEditorCodeBlockTests`: committedEditsKeepEveryBlockWhole; `EditorCodeJourneyTests`: testEnterAddsACodeLine | shipped app with real gestures and production ViewModel, domain or codec entry point | state, saved content or screen named by the scenario | Independently executed | PASS |
| code-blocks#AC-008 | TC-US-1-08 | Paste into code | Android `NoteEditorCodeJourneyTest`: copyAndDeleteABlockFromItsOptions. iOS `CodeFieldTests`: theClipboardCarriesPlainTextAndStaysInItsBlock; `EditorCodeJourneyTests`: testPasteIntoCodeStaysInTheBlock; `EditorCodeReviewCaptureTests`: testEditorCodeTextKeyboard | shipped app with real gestures and production ViewModel, domain or codec entry point | state, saved content or screen named by the scenario | iOS: executed here, except the classes outside the run list (Recorded) | PASS |
| code-blocks#AC-009 | TC-US-1-09 | No formatting in code | Android `CodeBlocksTest`: codeTakesNoFormattingAndAClosedToggleOpensBeforeABlockIsAdded; `NoteEditorCodeJourneyTest`: moveBetweenTextAndCodeAndSelectInsideOne, aTextLineBetweenBlocksKeepsTheKeyboardAndToolbar. iOS `NoteEditorCodeViewModelTests`: inCodeOnlyUndoAndRedoWork; `NoteEditorCodeBlockTests`: formattingDoesNothingInCode; `EditorCodeJourneyTests`: testTheCodeTileAddsABlockThatIsTypedInAndSaved | shipped app with real gestures and production ViewModel, domain or codec entry point | state, saved content or screen named by the scenario | Independently executed | PASS |
| code-blocks#AC-010 | TC-US-1-10 | Tools on selected code | Android `NoteEditorCodeJourneyTest`: moveBetweenTextAndCodeAndSelectInsideOne, aTextLineBetweenBlocksKeepsTheKeyboardAndToolbar. iOS `NoteEditorCodeViewModelTests`: inCodeOnlyUndoAndRedoWork; `NoteEditorCodeBlockTests`: formattingDoesNothingInCode; `EditorCodeJourneyTests`: testSelectAllInCodeStaysInTheBlock | shipped app with real gestures and production ViewModel, domain or codec entry point | state, saved content or screen named by the scenario | Independently executed | PASS |
| code-blocks#FR-007 | via its scenarios | Show code with line numbers | Android tests of AC-011, AC-012, AC-013, AC-014, AC-057. iOS tests of AC-011, AC-012, AC-013, AC-014, AC-057 | as the scenarios below | see AC-011 | Independently executed | REVISION REQUIRED |
| code-blocks#AC-011 | TC-US-1-11 | Line numbers | Android `NoteEditorCodeJourneyTest`: addCodeTypeItSaveAndReopen. iOS `EditorCodeJourneyTests`: testAReadOnlyNoteOffersOnlyCopy | shipped app with real gestures | Finding 6: iOS checks the heights of the fields, no iOS test reads the numbers | Independently executed | REVISION REQUIRED |
| code-blocks#AC-012 | TC-US-1-12 | Long line | Android `NoteEditorCodeJourneyTest`: addCodeTypeItSaveAndReopen. iOS `CodeFieldTests`: aLongLineScrollsSidewaysInsideItsFieldAndKeepsTheCursorInSight; `EditorCodeJourneyTests`: testDraggingAndTappingInAndAroundACodeCard | shipped app with real gestures and production ViewModel, domain or codec entry point | state, saved content or screen named by the scenario | Independently executed | PASS |
| code-blocks#AC-013 | TC-US-1-13 | Large text | Android `NoteEditorCodeCardTest`: largeTextKeepsTheHeaderTheCodeAndItsNumbersInReach. iOS `EditorCodeJourneyTests`: testWithLargeTextTheCardAndItsOptionsStayReachable | shipped app with real gestures | state, saved content or screen named by the scenario | Independently executed | PASS |
| code-blocks#AC-014 | TC-US-1-14 | Screen reader | Android `NoteEditorCodeJourneyTest`: addCodeTypeItSaveAndReopen. iOS `EditorCodeJourneyTests`: testTheCodeTileAddsABlockThatIsTypedInAndSaved | shipped app with real gestures | state, saved content or screen named by the scenario | Independently executed | PASS |
| code-blocks#AC-057 | TC-US-3-57 | Dark theme | Android `AppColorsContrastTest`: everyCodeColorStandsOutOnTheCard; `DarkThemeJourneyTest`: aCodeCardInDarkColorsItsCodeWithTheDarkColors. iOS `ThemeColorsTests`: everyCodeColorStandsOutOnTheCard; `DarkThemeJourneyTests`: testACodeCardInDarkColorsItsCodeWithTheDarkColors | shipped app with real gestures and production ViewModel, domain or codec entry point | state, saved content or screen named by the scenario | Independently executed | PASS |
| code-blocks#FR-008 | via its scenarios | Move between code and the surrounding text | Android tests of AC-015, AC-016, AC-017, AC-036, AC-019, AC-020, AC-021, AC-022. iOS tests of AC-015, AC-016, AC-017, AC-036, AC-019, AC-020, AC-021, AC-022 | as the scenarios below | each scenario below | Independently executed | PASS |
| code-blocks#AC-015 | TC-US-1-15 | Place the cursor | Android `NoteEditorCodeJourneyTest`: moveBetweenTextAndCodeAndSelectInsideOne, theFormatRowOffersNothingInsideCode. iOS `NoteEditorCodeViewModelTests`: theCursorAndASelectionStayInTheirPart; `CodeFieldTests`: theCursorMovesBetweenFields; `EditorCodeJourneyTests`: testDraggingAndTappingInAndAroundACodeCard | shipped app with real gestures and production ViewModel, domain or codec entry point | state, saved content or screen named by the scenario | Independently executed | PASS |
| code-blocks#AC-016 | TC-US-1-16 | Write around a code block | Android `EditorViewModelCodeTest`: theSpaceBelowABlockStartsATextLine; `CodeBlocksTest`: blockOperationsMatchTheSharedRows; `NoteEditorCodeJourneyTest`: moveBetweenTextAndCodeAndSelectInsideOne, theFormatRowOffersNothingInsideCode. iOS `NoteEditorCodeViewModelTests`: theEmptySpaceBelowTheLastBlockStartsALine; `NoteEditorCodeBlockTests`: blockOperationsMatchTheSharedScenario; `EditorCodeJourneyTests`: testTappingEmptySpaceBelowTheLastBlockStartsALine | shipped app with real gestures and production ViewModel, domain or codec entry point | state, saved content or screen named by the scenario | Independently executed | PASS |
| code-blocks#AC-017 | TC-US-1-17 | A selection stays in one part | Android `NoteEditorCodeJourneyTest`: moveBetweenTextAndCodeAndSelectInsideOne. iOS `NoteEditorCodeViewModelTests`: theCursorAndASelectionStayInTheirPart; `CodeFieldTests`: theClipboardCarriesPlainTextAndStaysInItsBlock; `EditorCodeJourneyTests`: testSelectAllInCodeStaysInTheBlock | shipped app with real gestures and production ViewModel, domain or codec entry point | state, saved content or screen named by the scenario | Independently executed | PASS |
| code-blocks#AC-036 | TC-US-1-18 | Edit selected code | Android `CodeBlocksTest`: fieldEditsStayInOnePartAndUndoAndRedo. iOS `NoteEditorCodeViewModelTests`: typingInABlockChangesItAloneAndIsKeptInTheDraft; `NoteEditorCodeBlockTests`: committedEditsKeepEveryBlockWhole | production ViewModel, domain or codec entry point | state, saved content or screen named by the scenario | Independently executed | PASS |
| code-blocks#AC-019 | TC-US-1-19 | Backspace at the start of a block | Android `CodeBlocksTest`: blockOperationsMatchTheSharedRows; `NoteEditorCodeJourneyTest`: backspaceAtABlocksEdgesChangesOnlyABlankLineAfterIt. iOS `NoteEditorCodeViewModelTests`: backspaceAtAPartStartNeverRemovesABlock; `CodeFieldTests`: backspaceAtAFieldStartChangesNoCodeAndMovesTheCursor; `NoteEditorCodeBlockTests`: blockOperationsMatchTheSharedScenario; `EditorCodeJourneyTests`: testBackspaceAtTheStartOfACodeBlockChangesNothing; `EditorCodeReviewCaptureTests`: testEditorLinkBarDark | shipped app with real gestures and production ViewModel, domain or codec entry point | state, saved content or screen named by the scenario | iOS: executed here, except the classes outside the run list (Recorded) | PASS |
| code-blocks#AC-020 | TC-US-1-20 | Backspace on a blank line after a block | Android `CodeBlocksTest`: blockOperationsMatchTheSharedRows; `NoteEditorCodeJourneyTest`: backspaceAtABlocksEdgesChangesOnlyABlankLineAfterIt. iOS `NoteEditorCodeBlockTests`: blockOperationsMatchTheSharedScenario; `EditorCodeJourneyTests`: testBackspaceOnABlankLineAfterACodeBlockRemovesOnlyThatLine | shipped app with real gestures and production ViewModel, domain or codec entry point | state, saved content or screen named by the scenario | Independently executed | PASS |
| code-blocks#AC-021 | TC-US-1-21 | Backspace on a text line after a block | Android `CodeBlocksTest`: blockOperationsMatchTheSharedRows; `NoteEditorCodeJourneyTest`: backspaceAtABlocksEdgesChangesOnlyABlankLineAfterIt. iOS `NoteEditorCodeViewModelTests`: backspaceAtAPartStartNeverRemovesABlock; `NoteEditorCodeBlockTests`: blockOperationsMatchTheSharedScenario; `EditorCodeJourneyTests`: testBackspaceAtTheStartOfTextAfterACodeBlockChangesNothing | shipped app with real gestures and production ViewModel, domain or codec entry point | state, saved content or screen named by the scenario | Independently executed | PASS |
| code-blocks#AC-022 | TC-US-1-22 | Delete key next to a block | Android `CodeBlocksTest`: blockOperationsMatchTheSharedRows. iOS `NoteEditorCodeBlockTests`: blockOperationsMatchTheSharedScenario | production ViewModel, domain or codec entry point | state, saved content or screen named by the scenario | Independently executed | PASS |
| code-blocks#FR-009 | via its scenarios | Keep code blocks in history, notes and drafts | Android tests of AC-023, AC-024, AC-025, AC-026, AC-027, AC-028, AC-029, AC-030, AC-031. iOS tests of AC-023, AC-024, AC-025, AC-026, AC-027, AC-028, AC-029, AC-030, AC-031 | as the scenarios below | see AC-024 | Independently executed | REVISION REQUIRED |
| code-blocks#AC-023 | TC-US-1-23 | History | Android `EditorViewModelHighlightTest`: choosingALanguageIsOneHistoryStepThatIsKeptAndColored; `CodeBlocksTest`: fieldEditsStayInOnePartAndUndoAndRedo, addingAndDeletingABlockAreOneUndoStepEach. iOS `NoteEditorCodeViewModelTests`: typingInABlockIsUndoneAndRedone; `NoteEditorCodeBlockTests`: addingABlockIsOneUndoStep; `NoteEditorCodeHighlightTests`: choosingALanguageStoresItColorsTheCodeAndCanBeUndone | production ViewModel, domain or codec entry point | state, saved content or screen named by the scenario | Independently executed | PASS |
| code-blocks#AC-024 | TC-US-1-24 | Saved like text | Android `EditorViewModelCodeTest`: aCodeOnlyChangeIsSavedLikeATextChangeAndShowsTheSameStates; `EditorViewModelHighlightTest`: choosingALanguageIsOneHistoryStepThatIsKeptAndColored; `NoteEditorCodeJourneyTest`: addCodeTypeItSaveAndReopen. iOS `NoteEditorCodeViewModelTests`: theCodeTileTakesTheCursorAndCanBeUndone; `NoteEditorCodeBlockTests`: addingABlockIsOneUndoStep | shipped app with real gestures and production ViewModel, domain or codec entry point | Finding 6: no test on either app fails a save of a code-only change, shows the error state and retries; the iOS tests named for this row only undo | Independently executed | REVISION REQUIRED |
| code-blocks#AC-025 | TC-US-1-25 | Same code on both platforms | Android `CodeBlocksTest`: storedBlocksReadAndWriteBackUnchanged. iOS `NoteEditorCodeViewModelTests`: typingInABlockChangesItAloneAndIsKeptInTheDraft; `NoteEditorCodeBlockTests`: storedBlocksAreReadAndWrittenBackAsTheyWere; `EditorCodeJourneyTests`: testTheCodeTileAddsABlockThatIsTypedInAndSaved, testACodeDraftSurvivesLeavingAndRestart | shipped app with real gestures and production ViewModel, domain or codec entry point | state, saved content or screen named by the scenario | Independently executed | PASS |
| code-blocks#AC-026 | TC-US-1-26 | Drafts and conflict recovery | Android `CodeBlocksTest`: aDraftKeepsItsBlocksAndOneWrittenWithoutThemOpensAsBefore. iOS `NoteEditorCodeBlockTests`: theRecoveryDraftKeepsBlocksAndRefusesRangesThatDoNotFit; `EditorCodeJourneyTests`: testACodeDraftSurvivesLeavingAndRestart, testAConflictingDraftShowsItsCodeWithCopyOnly | shipped app with real gestures and production ViewModel, domain or codec entry point | state, saved content or screen named by the scenario | Independently executed | PASS |
| code-blocks#AC-027 | TC-US-1-27 | Read-only note | Android `EditorViewModelCodeTest`: aReadOnlyNoteTakesNoCodeChange; `NoteEditorCodeJourneyTest`: aReadOnlyNoteCopiesItsCodeAndOffersNothingElse, aReadOnlyNoteOffersNoWayToChangeItsCode. iOS `EditorCodeJourneyTests`: testAConflictingDraftShowsItsCodeWithCopyOnly, testAReadOnlyNoteOffersOnlyCopy | shipped app with real gestures and production ViewModel, domain or codec entry point | state, saved content or screen named by the scenario | Independently executed | PASS |
| code-blocks#AC-028 | TC-US-1-28 | Code blocks stored earlier | Android `CodeBlocksTest`: storedBlocksReadAndWriteBackUnchanged. iOS `NoteEditorCodeBlockTests`: storedBlocksAreReadAndWrittenBackAsTheyWere | production ViewModel, domain or codec entry point | state, saved content or screen named by the scenario | Independently executed | PASS |
| code-blocks#AC-029 | TC-US-1-29, TC-US-1-62 | Code block that cannot be kept | Android `NoteContentCodecTest`: sharedContentClassificationCasesHold. iOS `NoteEditorDocumentCoverageTests`: contentThatStaysReadOnlyIsKeptByteForByte | production ViewModel, domain or codec entry point | state, saved content or screen named by the scenario | Independently executed | PASS |
| code-blocks#AC-030 | TC-US-1-30 | Notes without code | Android `CodeBlocksTest`: storedBlocksReadAndWriteBackUnchanged. iOS `NoteEditorCodeBlockTests`: storedBlocksAreReadAndWrittenBackAsTheyWere, theHomePreviewShowsCodeText | production ViewModel, domain or codec entry point | state, saved content or screen named by the scenario | Independently executed | PASS |
| code-blocks#AC-031 | TC-US-1-31 | Search and previews | Android `CodeBlocksTest`: aHomePreviewShowsTheCodeText. iOS `NoteEditorCodeBlockTests`: theHomePreviewShowsCodeText | production ViewModel, domain or codec entry point | state, saved content or screen named by the scenario | Independently executed | PASS |
| code-blocks#FR-010 | via its scenarios | Copy and paste code as plain text | Android tests of AC-032, AC-034, AC-035. iOS tests of AC-032, AC-034, AC-035 | as the scenarios below | see AC-035 | Independently executed | REVISION REQUIRED |
| code-blocks#AC-032 | TC-US-1-32 | Paste into note text | Android `NoteEditorCodeJourneyTest`: copyAndDeleteABlockFromItsOptions. iOS `CodeFieldTests`: theClipboardCarriesPlainTextAndStaysInItsBlock; `EditorCodeJourneyTests`: testOptionsCopyTheCodeAndDeleteTheBlock | shipped app with real gestures and production ViewModel, domain or codec entry point | state, saved content or screen named by the scenario | Independently executed | PASS |
| code-blocks#AC-034 | TC-US-1-33 | Paste outside the body | Android `NoteEditorCodeJourneyTest`: copyAndDeleteABlockFromItsOptions. iOS `CodeFieldTests`: theClipboardCarriesPlainTextAndStaysInItsBlock; `EditorCodeJourneyTests`: testCodeCopiedAndPastedIntoTheTitleIsPlainText | shipped app with real gestures and production ViewModel, domain or codec entry point | state, saved content or screen named by the scenario | Independently executed | PASS |
| code-blocks#AC-035 | TC-US-1-34 | Copy draft includes code | Android `EditorViewModelCodeTest`: copyDraftPutsTheCodeOnTheClipboardAsPlainTextWithNoBlock; `NoteEditorCodeJourneyTest`: theKeptDraftOffersCopyOnlyForItsCode. iOS `CodeFieldTests`: theClipboardCarriesPlainTextAndStaysInItsBlock | shipped app with real gestures and production ViewModel, domain or codec entry point | Finding 6: the iOS test copies from a code field; none uses Copy draft on a draft with code | Independently executed | REVISION REQUIRED |
| code-blocks#FR-011 | via its scenarios | Offer code block actions in an options sheet | Android tests of AC-052, AC-053, AC-054, AC-055. iOS tests of AC-052, AC-053, AC-054, AC-055 | as the scenarios below | each scenario below | Independently executed | PASS |
| code-blocks#AC-052 | TC-US-1-35 | Open the options | Android `NoteEditorCodeJourneyTest`: copyAndDeleteABlockFromItsOptions, copyingABlockSaysCopiedAndClosesTheSheet. iOS `NoteEditorCodeViewModelTests`: deletingClosesTheSheetAndReadOnlyNotesKeepTheirBlocks; `EditorCodeJourneyTests`: testOptionsCopyTheCodeAndDeleteTheBlock | shipped app with real gestures and production ViewModel, domain or codec entry point | state, saved content or screen named by the scenario | Independently executed | PASS |
| code-blocks#AC-053 | TC-US-1-36 | Options that cannot edit | Android `NoteEditorCodeJourneyTest`: aReadOnlyNoteCopiesItsCodeAndOffersNothingElse, theKeptDraftOffersCopyOnlyForItsCode. iOS `NoteEditorCodeViewModelTests`: deletingClosesTheSheetAndReadOnlyNotesKeepTheirBlocks; `EditorCodeJourneyTests`: testOptionsCopyTheCodeAndDeleteTheBlock, testAReadOnlyNoteOffersOnlyCopy | shipped app with real gestures and production ViewModel, domain or codec entry point | state, saved content or screen named by the scenario | Independently executed | PASS |
| code-blocks#AC-054 | TC-US-1-37 | Dismiss without a choice | Android `NoteEditorCodeJourneyTest`: copyAndDeleteABlockFromItsOptions. iOS `EditorCodeJourneyTests`: testDismissingTheOptionsChangesNothing | shipped app with real gestures | state, saved content or screen named by the scenario | Independently executed | PASS |
| code-blocks#AC-055 | TC-US-1-38 | Keyboard after the options sheet | Android `NoteEditorCodeJourneyTest`: copyAndDeleteABlockFromItsOptions. iOS `EditorCodeJourneyTests`: testOptionsCopyTheCodeAndDeleteTheBlock | shipped app with real gestures | state, saved content or screen named by the scenario | Independently executed | PASS |
| code-blocks#FR-001 | via its scenarios | Edit code in a dedicated block | Android tests of AC-001, AC-037, AC-038, AC-039, AC-040. iOS tests of AC-001, AC-037, AC-038, AC-039, AC-040 | as the scenarios below | each scenario below | Independently executed | PASS |
| code-blocks#AC-001 | TC-US-1-01 | Edit code in a dedicated block | Android `EditorBlocksPanelTest`: theCodeTileAsksForACodeBlock; `NoteEditorCodeJourneyTest`: addCodeTypeItSaveAndReopen, aNewCodeBlockIsEmptyFocusedAndNumbered. iOS `NoteEditorCodeViewModelTests`: theCodeTileTakesTheCursorAndCanBeUndone; `EditorCodeJourneyTests`: testTheCodeTileAddsABlockThatIsTypedInAndSaved | shipped app with real gestures and production ViewModel, domain or codec entry point | state, saved content or screen named by the scenario | Independently executed | PASS |
| code-blocks#AC-037 | TC-US-1-02 | Line with text | Android `EditorViewModelCodeTest`: theCodeTileAddsABlockThatTakesTheCursorAsOneHistoryStep; `CodeBlocksTest`: blockOperationsMatchTheSharedRows; `NoteEditorCodeJourneyTest`: addCodeTypeItSaveAndReopen. iOS `NoteEditorCodeBlockTests`: blockOperationsMatchTheSharedScenario | shipped app with real gestures and production ViewModel, domain or codec entry point | state, saved content or screen named by the scenario | Independently executed | PASS |
| code-blocks#AC-038 | TC-US-1-03 | Blank line | Android `CodeBlocksTest`: blockOperationsMatchTheSharedRows. iOS `NoteEditorCodeBlockTests`: blockOperationsMatchTheSharedScenario | production ViewModel, domain or codec entry point | state, saved content or screen named by the scenario | Independently executed | PASS |
| code-blocks#AC-039 | TC-US-1-04 | Selection | Android `CodeBlocksTest`: blockOperationsMatchTheSharedRows. iOS `NoteEditorCodeBlockTests`: blockOperationsMatchTheSharedScenario | production ViewModel, domain or codec entry point | state, saved content or screen named by the scenario | Independently executed | PASS |
| code-blocks#AC-040 | TC-US-1-05 | Closed toggle | Android `CodeBlocksTest`: codeTakesNoFormattingAndAClosedToggleOpensBeforeABlockIsAdded. iOS `NoteEditorCodeBlockTests`: codeFromAClosedToggleOpensItAndGoesBelowItsLine | production ViewModel, domain or codec entry point | state, saved content or screen named by the scenario | Independently executed | PASS |
| code-blocks#FR-002 | via its scenarios | Select syntax highlighting | Android tests of AC-002, AC-041, AC-042, AC-043, AC-044, AC-045, AC-056. iOS tests of AC-002, AC-041, AC-042, AC-043, AC-044, AC-045, AC-056 | as the scenarios below | see AC-044 | Independently executed | REVISION REQUIRED |
| code-blocks#AC-002 | TC-US-2-02 | Select syntax highlighting | Android `EditorViewModelHighlightTest`: choosingALanguageIsOneHistoryStepThatIsKeptAndColored; `NoteEditorCodeJourneyTest`: chooseALanguageSeeItColoredAndReopen. iOS `NoteEditorCodeHighlightTests`: choosingALanguageStoresItColorsTheCodeAndCanBeUndone, theCodeFieldDrawsKeywordsStringsAndCommentsInTheirColors; `EditorCodeReviewCaptureTests`: testEditorCodeEmpty; `EditorCodeLanguageJourneyTests`: testAChosenLanguageIsShownAfterSaveAndReopen, testTheRealEngineColorsCodeOnScreen | shipped app with real gestures and production ViewModel, domain or codec entry point | state, saved content or screen named by the scenario | iOS: executed here, except the classes outside the run list (Recorded) | PASS |
| code-blocks#AC-041 | TC-US-2-03 | Languages offered | Android `EditorViewModelHighlightTest`: choosingTheSameLanguageOrNoneChangesNothing, aReadOnlyNoteKeepsItsLanguage; `NoteEditorCodeJourneyTest`: chooseALanguageSeeItColoredAndReopen. iOS `NoteEditorCodeHighlightTests`: choosingALanguageStoresItColorsTheCodeAndCanBeUndone, aNoteThatCannotBeChangedOffersNoLanguages, theCodeFieldDrawsKeywordsStringsAndCommentsInTheirColors; `EditorCodeLanguageJourneyTests`: testAChosenLanguageIsShownAfterSaveAndReopen | shipped app with real gestures and production ViewModel, domain or codec entry point | state, saved content or screen named by the scenario | Independently executed | PASS |
| code-blocks#AC-042 | TC-US-2-04, TC-US-2-PLATFORM, TC-US-2-12 | Plain Text | Android `EditorViewModelHighlightTest`: aNewBlockIsPlainText; `NoteEditorCodeJourneyTest`: chooseALanguageSeeItColoredAndReopen; `CodeHighlighterPlatformTest`: everyLanguageColorsItsSampleOnTheRealEngine. iOS `CodeHighlighterPlatformTests`: everyLanguageColorsItsSampleOnTheRealEngine; `NoteEditorCodeHighlightTests`: aBlockWithALanguageIsColoredWhenItIsShown; `EditorCodeLanguageJourneyTests`: testAChosenLanguageIsShownAfterSaveAndReopen, testTheRealEngineColorsCodeOnScreen | shipped app with real gestures and production ViewModel, domain or codec entry point | state, saved content or screen named by the scenario | Independently executed | PASS |
| code-blocks#AC-043 | TC-US-2-05 | Highlighting follows typing | Android `EditorViewModelHighlightTest`: typingDoesNotWaitAndTheLatestCodeIsColoredAfterARunningPass, rangesFollowAnEditUntilNewOnesArrive; `NoteEditorCodeJourneyTest`: chooseALanguageSeeItColoredAndReopen; `CodeHighlighterPlatformTest`: codeIsPassedAsDataAndComesBackUnchangedInPlace, theLargestColoredBlockFinishesWithinTheRunLimit. iOS `CodeHighlighterPlatformTests`: codeIsPassedAsData, theLargestColoredBlockFinishesInTime; `NoteEditorCodeHighlightTests`: colorsFollowAnEditUntilNewOnesArrive, theCodeFieldDrawsKeywordsStringsAndCommentsInTheirColors; `EditorCodeLanguageJourneyTests`: testAChosenLanguageIsShownAfterSaveAndReopen | shipped app with real gestures and production ViewModel, domain or codec entry point | state, saved content or screen named by the scenario | Independently executed | PASS |
| code-blocks#AC-044 | TC-US-2-06 | Highlighting fails | Android `EditorViewModelHighlightTest`: codeThatCannotBeColoredStaysPlainAndEditable, aResultThatDoesNotFitTheCodeIsRefused; `CodeHighlighterPlatformTest`: anOversizedBlockIsLeftPlainAndTheEngineStaysUsable. iOS `CodeHighlighterPlatformTests`: anOversizedBlockIsLeftPlain, aMissingScriptLeavesCodePlain; `NoteEditorCodeHighlightTests`: codeThatCannotBeColoredStaysPlainAndEditable, rangesThatDoNotFitTheCodeAreRefused | shipped app with real gestures and production ViewModel, domain or codec entry point | Finding 5: no Android test for an unavailable, refused, dropped or slow engine | Independently executed | REVISION REQUIRED |
| code-blocks#AC-045 | TC-US-2-07 | Language of a new block | Android `EditorViewModelHighlightTest`: aNewBlockIsPlainText; `NoteEditorCodeJourneyTest`: chooseALanguageSeeItColoredAndReopen. iOS `NoteEditorCodeHighlightTests`: aBlockWithALanguageIsColoredWhenItIsShown; `EditorCodeLanguageJourneyTests`: testAChosenLanguageIsShownAfterSaveAndReopen | shipped app with real gestures and production ViewModel, domain or codec entry point | state, saved content or screen named by the scenario | Independently executed | PASS |
| code-blocks#AC-056 | TC-US-2-08 | Keyboard after the language choice | Android `NoteEditorCodeJourneyTest`: chooseALanguageSeeItColoredAndReopen. iOS `EditorCodeLanguageJourneyTests`: testAChosenLanguageIsShownAfterSaveAndReopen | shipped app with real gestures | state, saved content or screen named by the scenario | Independently executed | PASS |
| code-blocks#FR-003 | via its scenarios | Recover an unknown stored language | Android `EditorViewModelHighlightTest`: anUnknownLanguageShowsAsPlainTextAndIsKeptThroughAnEdit. iOS `NoteEditorCodeHighlightTests`: anUnknownLanguageShowsAsPlainTextAndIsKeptUntilAnotherIsChosen | production ViewModel, domain or codec entry point | state, saved content or screen named by the scenario | Independently executed | PASS |
| code-blocks#AC-003 | TC-US-2-10 | Recover an unknown stored language | Android `EditorViewModelHighlightTest`: anUnknownLanguageShowsAsPlainTextAndIsKeptThroughAnEdit; `CodeBlocksTest`: storedBlocksReadAndWriteBackUnchanged. iOS `NoteEditorCodeHighlightTests`: anUnknownLanguageShowsAsPlainTextAndIsKeptUntilAnotherIsChosen | production ViewModel, domain or codec entry point | state, saved content or screen named by the scenario | Independently executed | PASS |
| code-blocks#AC-046 | TC-US-2-11 | No stored language | Android `EditorViewModelHighlightTest`: aBlockWithoutALanguageIsPlainTextAndStaysWithoutOneUntilChosen. iOS `NoteEditorCodeHighlightTests`: choosingTheStoredLanguageChangesNothing | production ViewModel, domain or codec entry point | state, saved content or screen named by the scenario | Independently executed | PASS |
| code-blocks#FR-004 | via its scenarios | Copy a snippet | Android tests of AC-004, AC-047, AC-048, AC-049. iOS tests of AC-004, AC-047, AC-048, AC-049 | as the scenarios below | each scenario below | Independently executed | PASS |
| code-blocks#AC-004 | TC-US-1-39 | Copy a snippet | Android `EditorViewModelCodeTest`: aCopiedCardSaysSoForAMoment; `NoteEditorCodeJourneyTest`: copyAndDeleteABlockFromItsOptions. iOS `EditorCodeJourneyTests`: testOptionsCopyTheCodeAndDeleteTheBlock | shipped app with real gestures and production ViewModel, domain or codec entry point | state, saved content or screen named by the scenario | Independently executed | PASS |
| code-blocks#AC-047 | TC-US-1-40 | Exactly the code | Android `NoteEditorCodeJourneyTest`: copyAndDeleteABlockFromItsOptions, anEmptyBlocksOptionsOfferDeleteOnly. iOS `NoteEditorCodeViewModelTests`: copiedShowsForAMomentAndIsAnnouncedOnce; `EditorCodeJourneyTests`: testOptionsCopyTheCodeAndDeleteTheBlock | shipped app with real gestures and production ViewModel, domain or codec entry point | state, saved content or screen named by the scenario | Independently executed | PASS |
| code-blocks#AC-048 | TC-US-1-41 | Feedback is announced | Android `EditorViewModelCodeTest`: aCopiedCardSaysSoForAMoment; `NoteEditorCodeJourneyTest`: copyAndDeleteABlockFromItsOptions, anEmptyBlocksOptionsOfferDeleteOnly. iOS `NoteEditorCodeViewModelTests`: copiedShowsForAMomentAndIsAnnouncedOnce; `EditorCodeJourneyTests`: testCopyShowsItsFeedbackOnceAndKeepsFocusWhere | shipped app with real gestures and production ViewModel, domain or codec entry point | state, saved content or screen named by the scenario | Independently executed | PASS |
| code-blocks#AC-049 | TC-US-1-42 | Empty block | Android `NoteEditorCodeJourneyTest`: copyAndDeleteABlockFromItsOptions, copyingABlockSaysCopiedAndClosesTheSheet. iOS `EditorCodeJourneyTests`: testAReadOnlyNoteOffersOnlyCopy | shipped app with real gestures | state, saved content or screen named by the scenario | Independently executed | PASS |
| code-blocks#FR-005 | via its scenarios | Delete an editable code block | Android tests of AC-005, AC-050, AC-051. iOS tests of AC-005, AC-050, AC-051 | as the scenarios below | each scenario below | Independently executed | PASS |
| code-blocks#AC-005 | TC-US-1-43 | Delete an editable code block | Android `EditorViewModelCodeTest`: deletingABlockLeavesTheTextAndCanBeUndone; `CodeBlocksTest`: blockOperationsMatchTheSharedRows; `NoteEditorCodeJourneyTest`: copyAndDeleteABlockFromItsOptions. iOS `NoteEditorCodeViewModelTests`: deletingClosesTheSheetAndReadOnlyNotesKeepTheirBlocks; `NoteEditorCodeBlockTests`: blockOperationsMatchTheSharedScenario; `EditorCodeJourneyTests`: testOptionsCopyTheCodeAndDeleteTheBlock | shipped app with real gestures and production ViewModel, domain or codec entry point | state, saved content or screen named by the scenario | Independently executed | PASS |
| code-blocks#AC-050 | TC-US-1-44 | Delete and Undo | Android `CodeBlocksTest`: fieldEditsStayInOnePartAndUndoAndRedo, addingAndDeletingABlockAreOneUndoStepEach. iOS `EditorCodeJourneyTests`: testOptionsCopyTheCodeAndDeleteTheBlock | shipped app with real gestures and production ViewModel, domain or codec entry point | state, saved content or screen named by the scenario | Independently executed | PASS |
| code-blocks#AC-051 | TC-US-1-45 | No other way to delete | Android `CodeBlocksTest`: fieldEditsStayInOnePartAndUndoAndRedo. iOS `NoteEditorCodeBlockTests`: committedEditsKeepEveryBlockWhole | production ViewModel, domain or codec entry point | state, saved content or screen named by the scenario | Independently executed | PASS |
| document-blocks#FR-001 | via its scenarios | Offer the basic block catalog | Android tests of AC-001. iOS tests of AC-001 | as the scenarios below | each scenario below | Independently executed | PASS |
| document-blocks#AC-001 | TC-US-1-46 | Offer the basic block catalog | Android `EditorBlocksPanelTest`: eachBasicTileAsksForItsType, advancedBlocksButCodeAreShownDisabled; `NoteEditorCodeJourneyTest`: addCodeTypeItSaveAndReopen. iOS `EditorCodeJourneyTests`: testTheCodeTileAddsABlockThatIsTypedInAndSaved; `EditorBlocksJourneyTests`: testThePanelHasTwoColumnsOfTiles, testTheScrolledPanelShowsDisabledAdvancedBlocks | shipped app with real gestures and production ViewModel, domain or codec entry point | state, saved content or screen named by the scenario | Independently executed | PASS |
| note-editor#FR-017 | via its scenarios | Protect unsupported content and limit the toolbar actions | Android tests of AC-028, AC-029, AC-030, AC-040, AC-041. iOS tests of AC-028, AC-029, AC-030, AC-040, AC-041 | as the scenarios below | each scenario below | Independently executed | PASS |
| note-editor#AC-028 | TC-US-1-47 | Unsupported document | Android `NoteContentCodecTest`: sharedContentClassificationCasesHold; `NoteEditorJourneyTest`: unsupportedDocumentPreservesItsOriginalContent. iOS `NoteEditorDocumentCoverageTests`: contentThatStaysReadOnlyIsKeptByteForByte; `NoteEditorCodeBlockTests`: storedBlocksAreReadAndWrittenBackAsTheyWere; `EditorExistingNoteJourneyTests`: testUnsupportedDocumentRemainsUnchangedAndReadOnly | shipped app with real gestures and production ViewModel, domain or codec entry point | state, saved content or screen named by the scenario | Android: executed here, except the classes outside the run list (Recorded); iOS: executed here, except the classes outside the run list (Recorded) | PASS |
| note-editor#AC-029 | TC-US-1-48 | Toolbar actions | Android `NoteEditorCodeJourneyTest`: moveBetweenTextAndCodeAndSelectInsideOne; `NoteEditorJourneyTest`: addFormatChecklistAndLinkAreEnabledAndTheOtherToolsStayDisabled; `NoteEditorFormatRowTest`: onlyAddFormatChecklistAndLinkActOnAnEditableNoteAndTheOtherFiveToolsAreDisabledAndInert; `NoteChecklistJourneyTest`: makeAChecklistTickItSaveAndReopen. iOS `EditorExistingNoteJourneyTests`: testOnlyAddFormatChecklistAndLinkActAndTheOtherToolsStayDisabled; `EditorFormatJourneyTests`: testFormatRowOpensAboveKeyboardKeepingFocusAndCollapses; `EditorChecklistJourneyTests`: testMakeAChecklistTickItAndSave; `EditorCodeJourneyTests`: testTheCodeTileAddsABlockThatIsTypedInAndSaved | shipped app with real gestures | state, saved content or screen named by the scenario | Android: executed here, except the classes outside the run list (Recorded); iOS: executed here, except the classes outside the run list (Recorded) | PASS |
| note-editor#AC-030 | TC-US-1-49 | Keyboard | Android `NoteEditorCodeJourneyTest`: addCodeTypeItSaveAndReopen; `NoteEditorJourneyTest`: editorKeyboardKeepsTheToolbarDirectlyAboveItWhileTheBodyIsFocusedAndDismissesItForTheTitle, editorTitleKeyboardKeepsTitleStatusAndBackVisible, editorBodyKeyboardDismissRestoresToolbarGeometry, editorTitleKeyboardDismissRestoresTitleGeometry; `NoteEditorFormattingPlatformTest`: theFormatRowStaysAboveTheOpenKeyboardAndKeepsFocusAndSelectionThroughEveryControl. iOS `EditorChecklistReviewCaptureTests`: testEditorChecklistKeyboard; `EditorFormatJourneyTests`: testFormatRowOpensAboveKeyboardKeepingFocusAndCollapses; `EditorDraftJourneyTests`: testHomeDraftPersistsAcrossRestartWithSystemKeyboard, testBodyKeyboardOpenKeepsBackAboveKeyboardAndToolbarAboveIt; `EditorCodeJourneyTests`: testTheCodeTileAddsABlockThatIsTypedInAndSaved | shipped app with real gestures | state, saved content or screen named by the scenario | Android: executed here, except the classes outside the run list (Recorded); iOS: executed here, except the classes outside the run list (Recorded) | PASS |
| note-editor#AC-040 | TC-US-1-50 | Edit supported content | Android `NoteContentCodecTest`: sharedContentClassificationCasesHold; `NoteEditorSyncJourneyTest`: storedContentOpensEditableOrReadOnlyByClass. iOS `EditorStateLayoutTests`: storedContentOpensEditableOrReadOnlyAndSavesNothing; `NoteEditorDocumentCoverageTests`: storedContentClassificationMatchesTheSharedScenario, documentParagraphsCarryTheirIdentityAndTheirText, documentWithNoBlocksOpensWithNoParagraphs, anythingBeyondTheFiveMarksOrAmbiguousStaysReadOnly, missingContentFailsClosedAndOpeningNeverChangesRawContent; `NoteEditorFormattingViewModelTests`: aNoteOpensWithItsStoredFormatting; `NoteEditorCodeBlockTests`: storedBlocksAreReadAndWrittenBackAsTheyWere; `EditorSaveJourneyTests`: testFormulaSavedByProductionEditorReopensRenderedAndEditable, testStoredContentClassesOpenEditableOrReadOnly | shipped app with real gestures and production ViewModel, domain or codec entry point | state, saved content or screen named by the scenario | iOS: executed here, except the classes outside the run list (Recorded) | PASS |
| note-editor#AC-041 | TC-US-1-51 | Save supported content | Android `NoteContentCodecTest`: sharedContentClassificationCasesHold; `ChecklistModelTest`: aLineKeepsItsIdentityWhenItBecomesAnItem; `NoteEditorSyncJourneyTest`: versionOneSaveKeepsParagraphIdsAndOpenWithoutEditSendsNothing. iOS `NoteEditorDocumentCoverageTests`: savingKeepsTheIdentityOfUnchangedAndEditedParagraphs, savingGivesAddedParagraphsNewIdentityAndDropsRemovedOnes, plainTextSavesAsVersionOneWithoutEscapingSlashes; `StyledTextChecklistTests`: aLineKeepsItsIdentityWhenItBecomesAnItem; `NoteEditorCodeBlockTests`: storedBlocksAreReadAndWrittenBackAsTheyWere; `NoteEditorRepositoryCoverageTests`: saveSendsTheExpectedVersionAndReportsTheMergedRevision; `EditorSaveJourneyTests`: testVersionOneParagraphsSaveWithIDsAndOpeningWithoutEditSendsNothing | shipped app with real gestures and production ViewModel, domain or codec entry point | state, saved content or screen named by the scenario | iOS: executed here, except the classes outside the run list (Recorded) | PASS |
| note-editor#FR-035 | via its scenarios | Choose a line's block type | Android tests of AC-160, AC-161, AC-162, AC-187, AC-163. iOS tests of AC-160, AC-161, AC-162, AC-187, AC-163 | as the scenarios below | each scenario below | Independently executed | PASS |
| note-editor#AC-160 | TC-US-1-57 | Open the blocks panel | Android `EditorBlocksPanelTest`: addAsksForThePanel, eachBasicTileAsksForItsType; `NoteEditorCodeJourneyTest`: addCodeTypeItSaveAndReopen; `NoteChecklistJourneyTest`: backspaceFromTheOnScreenKeyboardEndsAHeadingOnTheFirstLine. iOS `EditorCodeJourneyTests`: testTheCodeTileAddsABlockThatIsTypedInAndSaved; `EditorBlocksReviewCaptureTests`: testEditorBlocksPanelAdvanced; `EditorBlocksJourneyTests`: testAddOpensThePanelAndATileChangesTheLine, testThePanelHasTwoColumnsOfTiles, testTheScrolledPanelShowsDisabledAdvancedBlocks | shipped app with real gestures and production ViewModel, domain or codec entry point | state, saved content or screen named by the scenario | Android: executed here, except the classes outside the run list (Recorded); iOS: executed here, except the classes outside the run list (Recorded) | PASS |
| note-editor#AC-161 | TC-US-1-58 | Apply a type | Android `EditorBlocksPanelTest`: eachBasicTileAsksForItsType; `EditorViewModelChecklistTest`: aPanelTileChangesTheTouchedLinesAndClosesThePanel; `NoteEditorCodeJourneyTest`: applyingABlockTypeChangesTheTouchedLineAndClosesThePanel. iOS `NoteEditorChecklistViewModelTests`: aPanelTileChangesTheTouchedLinesAndClosesThePanel; `EditorCodeJourneyTests`: testTheCodeTileAddsABlockThatIsTypedInAndSaved; `EditorBlocksJourneyTests`: testAddOpensThePanelAndATileChangesTheLine, testThePanelHasTwoColumnsOfTiles | shipped app with real gestures and production ViewModel, domain or codec entry point | state, saved content or screen named by the scenario | Independently executed | PASS |
| note-editor#AC-162 | TC-US-1-59 | Close the panel | Android `EditorBlocksPanelTest`: addAgainAndAnotherToolCloseThePanel; `EditorViewModelChecklistTest`: aPanelTileChangesTheTouchedLinesAndClosesThePanel; `NoteEditorCodeJourneyTest`: closingThePanelWithAddOrBackChangesNoBlock. iOS `NoteEditorChecklistViewModelTests`: aPanelTileChangesTheTouchedLinesAndClosesThePanel; `EditorCodeJourneyTests`: testTheCodeTileAddsABlockThatIsTypedInAndSaved; `EditorBlocksJourneyTests`: testAddOpensThePanelAndATileChangesTheLine | shipped app with real gestures and production ViewModel, domain or codec entry point | state, saved content or screen named by the scenario | Independently executed | PASS |
| note-editor#AC-187 | TC-US-1-60, TC-US-1-61 | Advanced blocks are not yet available | Android `EditorBlocksPanelTest`: advancedBlocksButCodeAreShownDisabled, theCodeTileAsksForACodeBlock; `BlockModelTest`: sharedBlockRowsHold; `NoteEditorCodeJourneyTest`: addCodeTypeItSaveAndReopen. iOS `StyledTextBlockTests`: sharedBlockRowsHold; `EditorCodeJourneyTests`: testTheCodeTileAddsABlockThatIsTypedInAndSaved; `EditorBlocksReviewCaptureTests`: testEditorBlocksPanelAdvanced; `EditorBlocksJourneyTests`: testAddOpensThePanelAndATileChangesTheLine, testTheScrolledPanelShowsDisabledAdvancedBlocks | shipped app with real gestures and production ViewModel, domain or codec entry point | state, saved content or screen named by the scenario | iOS: executed here, except the classes outside the run list (Recorded) | PASS |
| note-editor#AC-163 | TC-US-1-61, TC-US-1-60 | Add unavailable | Android `EditorBlocksPanelTest`: aReadOnlyNoteHasNoPanel; `EditorViewModelChecklistTest`: aReadOnlyNoteShowsNoPanelAndKeepsItsLines; `NoteEditorCodeJourneyTest`: moveBetweenTextAndCodeAndSelectInsideOne, aReadOnlyNoteCopiesItsCodeAndOffersNothingElse. iOS `NoteEditorChecklistViewModelTests`: aReadOnlyNoteShowsNoPanelAndKeepsItsLines; `EditorCodeJourneyTests`: testTheCodeTileAddsABlockThatIsTypedInAndSaved | shipped app with real gestures and production ViewModel, domain or codec entry point | state, saved content or screen named by the scenario | Independently executed | PASS |
| note-editor#FR-019 | via its scenarios | Open the text-format row | Android tests of AC-058, AC-059, AC-060, AC-061, AC-062. iOS tests of AC-058, AC-059, AC-060, AC-061, AC-062 | as the scenarios below | each scenario below | Independently executed | PASS |
| note-editor#AC-058 | TC-US-1-52 | Open the row | Android `NoteEditorCodeJourneyTest`: moveBetweenTextAndCodeAndSelectInsideOne; `NoteEditorFormatRowTest`: formatOpensTheRowInOrderAndTheRailReturnsOnCollapse; `NoteEditorFormattingPlatformTest`: theFormatRowStaysAboveTheOpenKeyboardAndKeepsFocusAndSelectionThroughEveryControl. iOS `NoteEditorFormattingViewModelTests`: theFormatRowOpensAndCollapsesWithoutTouchingTheText; `EditorFormulaLinkLayoutTests`: formatRowOffersFormulaOnAnEditableNote; `EditorFormatJourneyTests`: testFormatRowOpensAboveKeyboardKeepingFocusAndCollapses; `EditorCodeJourneyTests`: testDraggingAndTappingInAndAroundACodeCard | shipped app with real gestures and production ViewModel, domain or codec entry point | state, saved content or screen named by the scenario | Android: executed here, except the classes outside the run list (Recorded); iOS: executed here, except the classes outside the run list (Recorded) | PASS |
| note-editor#AC-059 | TC-US-1-53 | Link and formula in the row | Android `NoteEditorCodeJourneyTest`: moveBetweenTextAndCodeAndSelectInsideOne; `NoteEditorFormatRowTest`: linkOpensThePickerAndFormulaOpensTheEditor. iOS `EditorFormatJourneyTests`: testFormatRowOpensAboveKeyboardKeepingFocusAndCollapses | shipped app with real gestures | state, saved content or screen named by the scenario | Android: executed here, except the classes outside the run list (Recorded); iOS: executed here, except the classes outside the run list (Recorded) | PASS |
| note-editor#AC-060 | TC-US-1-54 | Controls keep focus | Android `NoteEditorCodeJourneyTest`: moveBetweenTextAndCodeAndSelectInsideOne; `NoteEditorFormatRowTest`: usingARowControlKeepsTheBodyFocusAndItsSelectionAndUpdatesTheActiveState; `NoteEditorFormattingPlatformTest`: theFormatRowStaysAboveTheOpenKeyboardAndKeepsFocusAndSelectionThroughEveryControl, aLongPressSelectsAWordWithItsHandlesAndTheFormatRowKeepsThatSelection. iOS `EditorFormatJourneyTests`: testFormatRowOpensAboveKeyboardKeepingFocusAndCollapses, testMarkControlsReportStateKeepSelectionAndSaveMarks; `EditorReviewCaptureTests`: testFormulaTitleKeyboard, testFormulaBodyKeyboard; `EditorFormulaReviewStructureTests`: testFormulaTitleKeyboard, testFormulaBodyKeyboard | shipped app with real gestures | state, saved content or screen named by the scenario | Android: executed here, except the classes outside the run list (Recorded); iOS: executed here, except the classes outside the run list (Recorded) | PASS |
| note-editor#AC-061 | TC-US-1-55 | Collapse | Android `NoteEditorCodeJourneyTest`: moveBetweenTextAndCodeAndSelectInsideOne; `NoteEditorFormattingPlatformTest`: theFormatRowStaysAboveTheOpenKeyboardAndKeepsFocusAndSelectionThroughEveryControl. iOS `NoteEditorFormattingViewModelTests`: theFormatRowOpensAndCollapsesWithoutTouchingTheText; `EditorFormatJourneyTests`: testFormatRowOpensAboveKeyboardKeepingFocusAndCollapses; `EditorReviewCaptureTests`: testFormulaBodyKeyboard; `EditorFormulaReviewStructureTests`: testFormulaBodyKeyboard | shipped app with real gestures and production ViewModel, domain or codec entry point | state, saved content or screen named by the scenario | Android: executed here, except the classes outside the run list (Recorded); iOS: executed here, except the classes outside the run list (Recorded) | PASS |
| note-editor#AC-062 | TC-US-1-56 | Row follows access | Android `EditorViewModelFormatGuardTest`: theFormatRowDisablesAndNothingChangesWhenConflictRecoveryBeginsWhileItIsOpen; `NoteEditorCodeJourneyTest`: aReadOnlyNoteCopiesItsCodeAndOffersNothingElse, aReadOnlyNoteOffersNoWayToChangeItsCode; `NoteEditorFormatRowTest`: everyRowControlIsDisabledAndInertWhenTheNoteTurnsReadOnlyWhileTheRowIsOpen. iOS `NoteEditorFormattingViewModelTests`: readOnlyAndUnsupportedNotesRefuseEveryFormattingControl, recoveryDisablesFormattingAndChangesNothing; `EditorCodeJourneyTests`: testDraggingAndTappingInAndAroundACodeCard; `EditorFormulaReviewStructureTests`: testFormulaReadonly | shipped app with real gestures and production ViewModel, domain or codec entry point | state, saved content or screen named by the scenario | Android: executed here, except the classes outside the run list (Recorded); iOS: executed here, except the classes outside the run list (Recorded) | PASS |
| app-navigation-and-settings#FR-005 | via its scenarios | Show the app in light or dark theme | Android `DarkThemeJourneyTest`: aDeviceThemeChangeKeepsTheScreenAndTypedText. iOS `DarkThemeJourneyTests`: testADeviceThemeChangeKeepsTheScreenAndTypedText | shipped app with real gestures | state, saved content or screen named by the scenario | Independently executed | PASS |
| app-navigation-and-settings#AC-008 | TC-US-3-08 | Dark theme in effect | Android `DarkThemeJourneyTest`: theTabsAndTheirSheetsAreDarkWhenTheDeviceIsDark, theEditorAndItsPanelsAreDarkWhenTheDeviceIsDark. iOS `DarkThemeJourneyTests`: testTheEditorAndItsPanelsAreDarkWhenTheDeviceIsDark, testEveryKindOfNoteContentIsDark; `DarkThemeSheetTests`: testTheTabsAndTheirSheetsAreDarkWhenTheDeviceIsDark, testItemSheetsAreDarkWhenTheDeviceIsDark | shipped app with real gestures | state, saved content or screen named by the scenario | Independently executed | PASS |
| app-navigation-and-settings#AC-009 | TC-US-3-09 | Light theme in effect | Android `AppColorsContrastTest`: theLightValuesAreTheOnesTheScreensHadBefore; `DarkThemeJourneyTest`: theLightThemeStaysLight, theAddNameSheetEndsTwelveAboveTheKeyboard, theRenameSheetEndsTwelveAboveTheKeyboard, theDescriptionSheetEndsTwelveAboveTheKeyboard. iOS `ThemeColorsTests`: theLightValuesAreTheOnesTheScreensHadBefore; `DarkThemeJourneyTests`: testTheLightThemeStaysLight; `DarkThemeSheetTests`: testTheAddNameSheetEndsTwelveAboveTheKeyboard, testTheRenameSheetEndsTwelveAboveTheKeyboard, testTheDescriptionSheetEndsTwelveAboveTheKeyboard | shipped app with real gestures and production ViewModel, domain or codec entry point | state, saved content or screen named by the scenario | Independently executed | PASS |
| app-navigation-and-settings#AC-010 | TC-US-3-10, TC-US-3-PLATFORM | Device setting changes while the app is open | Android `DarkThemeJourneyTest`: aDeviceThemeChangeKeepsTheScreenAndTypedText. iOS `DarkThemeJourneyTests`: testADeviceThemeChangeKeepsTheScreenAndTypedText | shipped app with real gestures | state, saved content or screen named by the scenario | Independently executed | PASS |
| app-navigation-and-settings#AC-011 | TC-US-3-11 | Readable in both themes | Android `AppColorsContrastTest`: textAndControlsMeetTheDesignSystemContrastInBothThemes. iOS `ThemeColorsTests`: textAndControlsMeetTheDesignSystemContrastInBothThemes | production ViewModel, domain or codec entry point | state, saved content or screen named by the scenario | Independently executed | PASS |
| app-navigation-and-settings#AC-012 | TC-US-3-12 | Note content in dark theme | Android `DarkThemeJourneyTest`: aDeviceThemeChangeKeepsTheScreenAndTypedText. iOS `DarkThemeJourneyTests`: testADeviceThemeChangeKeepsTheScreenAndTypedText, testEveryKindOfNoteContentIsDark | shipped app with real gestures | state, saved content or screen named by the scenario | Independently executed | PASS |
| app-navigation-and-settings#AC-013 | TC-US-3-13 | System bars | Android `DarkThemeJourneyTest`: aDeviceThemeChangeKeepsTheScreenAndTypedText. iOS `DarkThemeJourneyTests`: testADeviceThemeChangeKeepsTheScreenAndTypedText | shipped app with real gestures | state, saved content or screen named by the scenario | Independently executed | PASS |
| app-navigation-and-settings#AC-014 | TC-US-3-14 | Start in dark | Android `DarkThemeJourneyTest`: aDarkStartHasADarkWindowBeforeAndBehindTheFirstScreen. iOS `ThemeColorsTests`: theLaunchScreenFollowsTheTheme; `DarkThemeJourneyTests`: testADarkStartShowsADarkFirstScreen | shipped app with real gestures and production ViewModel, domain or codec entry point | state, saved content or screen named by the scenario | Independently executed | PASS |
| settings-tab#FR-007 | via its scenarios | Choose the app theme | Android `ThemeChoiceJourneyTest`: theThemeRowOffersTheThreeChoicesAndLeavingChangesNothing. iOS `ThemeChoiceJourneyTests`: testTheThemeRowOffersTheThreeChoicesAndLeavingChangesNothing | shipped app with real gestures | state, saved content or screen named by the scenario | Independently executed | PASS |
| settings-tab#AC-014 | TC-US-4-14 | Theme row | Android `ThemeChoiceJourneyTest`: theThemeRowOffersTheThreeChoicesAndLeavingChangesNothing. iOS `ThemeChoiceJourneyTests`: testTheThemeRowOffersTheThreeChoicesAndLeavingChangesNothing | shipped app with real gestures | state, saved content or screen named by the scenario | Independently executed | PASS |
| settings-tab#AC-015 | TC-US-4-15 | Offer the choices | Android `ThemeChoiceJourneyTest`: theThemeRowOffersTheThreeChoicesAndLeavingChangesNothing. iOS `ThemeChoiceJourneyTests`: testTheThemeRowOffersTheThreeChoicesAndLeavingChangesNothing | shipped app with real gestures | state, saved content or screen named by the scenario | Independently executed | PASS |
| settings-tab#AC-016 | TC-US-4-16 | Choice takes effect at once | Android `ThemeViewModelTest`: leavingTheChoicesKeepsTheChoiceAndPickingOneSavesIt; `ThemeChoiceJourneyTest`: aPickedThemeAppliesAtOnceAndHoldsAgainstTheDevice. iOS `ThemeChoiceTests`: leavingTheChoicesKeepsTheChoiceAndPickingOneSavesIt; `ThemeChoiceJourneyTests`: testAPickedThemeAppliesAtOnceAndHoldsAgainstTheDevice | shipped app with real gestures and production ViewModel, domain or codec entry point | state, saved content or screen named by the scenario | Independently executed | PASS |
| settings-tab#AC-017 | TC-US-4-17 | Leave without choosing | Android `ThemeViewModelTest`: leavingTheChoicesKeepsTheChoiceAndPickingOneSavesIt; `ThemeChoiceJourneyTest`: theThemeRowOffersTheThreeChoicesAndLeavingChangesNothing. iOS `ThemeChoiceTests`: leavingTheChoicesKeepsTheChoiceAndPickingOneSavesIt; `ThemeChoiceJourneyTests`: testTheThemeRowOffersTheThreeChoicesAndLeavingChangesNothing | shipped app with real gestures and production ViewModel, domain or codec entry point | state, saved content or screen named by the scenario | Independently executed | PASS |
| settings-tab#AC-018 | TC-US-4-18 | Default | Android `ThemeViewModelTest`: systemIsInEffectWhenNoChoiceIsSavedOrItCannotBeRead. iOS `ThemeChoiceTests`: systemIsInEffectWhenNoChoiceIsSavedOrItCannotBeRead | production ViewModel, domain or codec entry point | state, saved content or screen named by the scenario | Independently executed | PASS |
| settings-tab#AC-019 | TC-US-4-19, TC-US-4-PLATFORM | Light or Dark overrides the device | Android `ThemeViewModelTest`: lightAndDarkIgnoreTheDeviceSettingAndSystemFollowsIt; `ThemeChoiceJourneyTest`: aPickedThemeAppliesAtOnceAndHoldsAgainstTheDevice. iOS `ThemeChoiceTests`: theWindowIsHeldInLightOrDarkAndLeftToTheDeviceForSystem; `ThemeChoiceJourneyTests`: testAPickedThemeAppliesAtOnceAndHoldsAgainstTheDevice | shipped app with real gestures and production ViewModel, domain or codec entry point | state, saved content or screen named by the scenario | Independently executed | PASS |
| settings-tab#AC-020 | TC-US-4-20 | Kept after restart | Android `ThemeViewModelTest`: aSavedChoiceIsReadByTheNextStart; `ThemeChoiceJourneyTest`: theChosenThemeIsKeptAfterRestartAndSignOut. iOS `ThemeChoiceTests`: aSavedChoiceIsReadByTheNextStart; `ThemeChoiceJourneyTests`: testTheChosenThemeIsKeptAfterRestartAndSignOut | shipped app with real gestures and production ViewModel, domain or codec entry point | state, saved content or screen named by the scenario | Independently executed | PASS |
| settings-tab#AC-021 | TC-US-4-21 | Kept after sign-out | Android `ThemeChoiceJourneyTest`: theChosenThemeIsKeptAfterRestartAndSignOut. iOS `ThemeChoiceJourneyTests`: testTheChosenThemeIsKeptAfterRestartAndSignOut | shipped app with real gestures | state, saved content or screen named by the scenario | Independently executed | PASS |
| intent#SC-001 | via its scenarios | Same characters and language on both platforms | Android `CodeBlocksTest`: storedBlocksReadAndWriteBackUnchanged. iOS `NoteEditorCodeBlockTests`: storedBlocksAreReadAndWrittenBackAsTheyWere | production ViewModel, domain or codec entry point | state, saved content or screen named by the scenario | Independently executed | PASS |
| intent#SC-002 | via its scenarios | Copied code equals the code, plain, adds no block | Android `NoteEditorCodeJourneyTest`: copyAndDeleteABlockFromItsOptions. iOS `EditorCodeJourneyTests`: testOptionsCopyTheCodeAndDeleteTheBlock; `CodeFieldTests`: theClipboardCarriesPlainTextAndStaysInItsBlock | shipped app with real gestures and production ViewModel, domain or codec entry point | state, saved content or screen named by the scenario | Independently executed | PASS |
| intent#SC-003 | TC-US-2-PLATFORM, TC-US-2-12 | Fifteen languages color a sample | Android `CodeHighlighterPlatformTest`: everyLanguageColorsItsSampleOnTheRealEngine. iOS `CodeHighlighterPlatformTests`: everyLanguageColorsItsSampleOnTheRealEngine | shipped app with real gestures and production ViewModel, domain or codec entry point | state, saved content or screen named by the scenario | Independently executed | PASS |
| intent#SC-004 | via its scenarios | Notes without code stored exactly as before | Android `CodeBlocksTest`: storedBlocksReadAndWriteBackUnchanged. iOS `NoteEditorCodeBlockTests`: storedBlocksAreReadAndWrittenBackAsTheyWere | production ViewModel, domain or codec entry point | state, saved content or screen named by the scenario | Independently executed | PASS |
| intent#SC-005 | via its scenarios | No edit removes a block or changes its code from outside | Android `CodeBlocksTest`: fieldEditsStayInOnePartAndUndoAndRedo, blockOperationsMatchTheSharedRows. iOS `NoteEditorCodeBlockTests`: committedEditsKeepEveryBlockWhole, blockOperationsMatchTheSharedScenario | production ViewModel, domain or codec entry point | state, saved content or screen named by the scenario | Independently executed | PASS |
| intent#SC-006 | TC-US-3-08 | Every screen dark and in contrast | Android `DarkThemeJourneyTest`: theTabsAndTheirSheetsAreDarkWhenTheDeviceIsDark, theEditorAndItsPanelsAreDarkWhenTheDeviceIsDark. iOS `DarkThemeSheetTests`: testTheTabsAndTheirSheetsAreDarkWhenTheDeviceIsDark; `DarkThemeJourneyTests`: testTheEditorAndItsPanelsAreDarkWhenTheDeviceIsDark | shipped app with real gestures | state, saved content or screen named by the scenario | Independently executed | PASS |
| intent#SC-007 | TC-US-3-09 | Light screens look as before | Android `DarkThemeJourneyTest`: theLightThemeStaysLight; `AppColorsContrastTest`: theLightValuesAreTheOnesTheScreensHadBefore. iOS `DarkThemeJourneyTests`: testTheLightThemeStaysLight; `ThemeColorsTests`: theLightValuesAreTheOnesTheScreensHadBefore | shipped app with real gestures and production ViewModel, domain or codec entry point | state, saved content or screen named by the scenario | Independently executed | PASS |
| intent#SC-008 | TC-US-4-20, TC-US-4-21 | Theme kept after restart and sign-out | Android `ThemeChoiceJourneyTest`: theChosenThemeIsKeptAfterRestartAndSignOut. iOS `ThemeChoiceJourneyTests`: testTheChosenThemeIsKeptAfterRestartAndSignOut | shipped app with real gestures | state, saved content or screen named by the scenario | Independently executed | PASS |
| intent#SC-009 | TC-US-3-09 | Sheets end 12 above the keyboard | Android `DarkThemeJourneyTest`: theAddNameSheetEndsTwelveAboveTheKeyboard, theRenameSheetEndsTwelveAboveTheKeyboard, theDescriptionSheetEndsTwelveAboveTheKeyboard. iOS `DarkThemeSheetTests`: testTheAddNameSheetEndsTwelveAboveTheKeyboard, testTheRenameSheetEndsTwelveAboveTheKeyboard, testTheDescriptionSheetEndsTwelveAboveTheKeyboard | shipped app with real gestures | state, saved content or screen named by the scenario | Independently executed | PASS |
| code-blocks#AC-044 | derived | Android: engine not supported, or without a needed feature, leaves plain code | none | none | nothing asserted (Finding 5) | Not run | REVISION REQUIRED |
| code-blocks#AC-044 | derived | Android: refused or dropped engine connection leaves plain code | none; review probe `aRefusedServiceBindShowsPlain` fails | real highlighter with a refused bind | `RuntimeException` escapes `highlight` (Finding 1) | Independently executed, FAILED | REVISION REQUIRED |
| code-blocks#AC-043 | derived | Android: leaving while the engine connects keeps later highlighting working | none; review probe `leavingWhileConnectingKeepsHighlightingUsable` fails | real engine, caller cancelled | every later run returns no tokens (Finding 2) | Independently executed, FAILED | REVISION REQUIRED |
| code-blocks#AC-044 | derived | Android: a run over 2 s leaves plain code | none; `theLargestColoredBlockFinishesWithinTheRunLimit` proves only the run that finishes | none | nothing asserted (Finding 5) | Not run | REVISION REQUIRED |
| code-blocks#AC-044 | derived | Block over 20,000 characters is plain | `anOversizedBlockIsLeftPlainAndTheEngineStaysUsable` / `anOversizedBlockIsLeftPlain` | real highlighter | no tokens, next run works | Independently executed | PASS |
| code-blocks#AC-044 | derived | Result that does not fit the code is refused | `aResultThatDoesNotFitTheCodeIsRefused` / `rangesThatDoNotFitTheCodeAreRefused` | token parser | no tokens | Independently executed | PASS |
| code-blocks#AC-044 | derived | iOS: missing script leaves plain code | `aMissingScriptLeavesCodePlain` | real highlighter with an empty bundle | no tokens | Independently executed | PASS |
| code-blocks#AC-024 | derived | Failed save of a code-only change shows the error state and is retried | none on either app | none | nothing asserted (Finding 6) | Not run | REVISION REQUIRED |
| code-blocks#AC-035 | derived | iOS: Copy draft of a draft with code | none | none | nothing asserted (Finding 6) | Not run | REVISION REQUIRED |
| code-blocks#AC-011 | derived | iOS: numbers count from 1 and an empty block shows 1 | none; `testAReadOnlyNoteOffersOnlyCopy` measures heights | none | nothing asserted (Finding 6) | Not run | REVISION REQUIRED |
| code-blocks#AC-026 | derived | Draft written before this change opens as it did | `aDraftKeepsItsBlocksAndOneWrittenWithoutThemOpensAsBefore` / `draftTextKeepsItemsAndRefusesInvalidOnes` | draft decoder | body and no blocks | Independently executed | PASS |
| code-blocks#AC-029 | derived | Each kind of lossy content: mark, link, formula, unknown key, non-text language, checked, several runs, no run | `sharedContentClassificationCasesHold` / `contentThatStaysReadOnlyIsKeptByteForByte`, `storedContentClassificationMatchesTheSharedScenario` | codec with the shared scenario | read-only, content unchanged | Independently executed | PASS |
| code-blocks#AC-049 | derived | Copy disabled on an empty block | `anEmptyBlocksOptionsOfferDeleteOnly` / `testAReadOnlyNoteOffersOnlyCopy` | options sheet | Copy is not enabled | Independently executed | PASS |
| settings-tab#AC-018 | derived | Unreadable saved theme falls back to System | `systemIsInEffectWhenNoChoiceIsSavedOrItCannotBeRead` (both) | theme store | System | Independently executed | PASS |

## Test Quality Findings

- [x] Names describe the real Given / When / Then behavior.
- [x] Each mapped test drives a production trigger, not only a setter, reducer, helper, or preloaded final state.
- [ ] Each mapped test has a direct observable assertion of its own row: not for the iOS rows in Finding 6.
- [x] Test isolation fits its layer; shared JSON scenarios hold the editing rules, stored content and language samples.
- [x] Loopback-boundary tests drive the shipped client and record redacted request receipts.
- [x] Import hygiene passes.

| Conditional category | In scope? | Coverage / N/A reason | Result |
|---|---|---|---|
| Runtime permissions | No | The change asks for none | N/A |
| Asynchronous callbacks and animation | Yes | Highlighting order and late results covered; Android engine failure and cancellation are not (Findings 1, 2, 5) | REVISION REQUIRED |
| Lifecycle and navigation cleanup | Yes | Leave, restart, sign-out, theme change while open | PASS |
| Error, retry, and API/data error matrix | Yes | Failed save of a code-only change is not covered (Finding 6); no endpoint changed | REVISION REQUIRED |
| UI conformance review | Yes | 82 states: capture at the Viewport, structural check, user approval; no screenshot golden | PASS |

## Coverage and Regression

| Item | Evidence | Result |
|---|---|---|
| Overall project coverage | Android 85.05%, iOS 92.93% | PASS |
| New ViewModel / use case coverage | `ThemeViewModel` 100% on both apps | PASS |
| Reproduction test red before the fix, green after (bug fixes) | Not a bug fix | N/A |
| No uncontrolled timing or threading | Waits are on conditions; test dispatchers in unit tests | PASS |

## Optional Findings

- `ios/NotesTakingAppiOSTests/NoteEditorCodeViewModelTests.swift` — the unit tests tagged AC-014 test Undo, not the
  screen reader; the journey test proves the row.
- The iOS theme tests compare only the share of light pixels; when they fail they do not show whether the device or the
  app kept the light theme. Nine failed once here and passed after a simulator restart.

## Verdict
**Fix pass applied; routed to human review.** The rows left unverified on 2026-12-27 (code-blocks FR-002, FR-007,
FR-009, FR-010, AC-011, AC-024, AC-035, AC-043 and AC-044) now have the tests named below. Rule Applicability was
reconciled again: all ten decisions are unchanged.

## Fix Status Overlay

Fix pass 2026-12-28. Commits: android `e4b4da6`, ios `127d0b0` and `2fbaea8`. Column order is Source ID, Fix Status,
Acceptance Test ID, Note.

| Source ID | Fix Status | Acceptance Test ID | Note |
|---|---|---|---|
| code-blocks#FR-002 | Fixed ✅ | TC-US-2-06 | The engine failures behind AC-043 and AC-044 below |
| code-blocks#AC-043 | Fixed ✅ | derived | `leavingWhileTheEngineConnectsKeepsHighlightingUsable` |
| code-blocks#AC-044 | Fixed ✅ | TC-US-2-06 | `CodeHighlighterPlatformTest`: unsupported, refused, forbidden, dropped, over the time limit |
| code-blocks#AC-024 | Fixed ✅ | TC-US-1-24 | `aFailedSaveOfACodeOnlyChangeShowsAnErrorAndRetrySendsTheCode` on both apps |
| code-blocks#AC-035 | Fixed ✅ | TC-US-1-34 | iOS `copyDraftPutsTheTextAndTheCodeOnThePasteboard` |
| code-blocks#AC-011 | Fixed ✅ | TC-US-1-11 | iOS `linesAreNumberedFromOneAndAnEmptyBlockShowsOne` |
| code-blocks#AC-026, AC-029, AC-050 (iOS mapping) | Fixed ✅ | TC-US-1-26, -29, -44 | Rows and tags name the tests that prove them |

## Fix Pass Summary

7 overlay rows: 7 Fixed; 0 unresolved. Executed results are in `summary.md` `## Fix Pass`. Every other traceability row
is unchanged. The full UI suites were not run.
