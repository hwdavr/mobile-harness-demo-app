# Platform capability and runtime evidence — note-editor-formulas

Checked: 2026-12-23. Formula editing crosses the OS text-input, selection, accessibility, and native-rendering boundaries on both platforms. The project uses simulator/emulator runtimes where available, as required by `RUNTIME-EVIDENCE`.

| Platform | Minimum API | Target API | Runtime tested | Boundary and resource owner | Evidence | Status |
|---|---:|---:|---|---|---|---|
| Android | API 29 | API 34 | Android Emulators API 34 (`Harness_API_34`) and API 29 (`Harness_API_29`) | Shipped editor, AndroidMath parsing and bounded native bitmap rendering; `NativeFormulaValidator` owns parse/render resources and runs native calls one at a time. The production editor tests use the software keyboard, selection gestures, draft storage and renderer. | `NoteEditorFormatRowTest`, `NoteEditorFormattingPlatformTest`, `NoteEditorSyncJourneyTest` and `NoteEditorJourneyTest`: 66/66 on API 34; 65/66 on API 29, where the undo/redo journey fails intermittently. | Pass |
| iOS | iOS 18.0 | Xcode/iOS Simulator 26.5 | iPhone 16e simulator, iOS 26.5 | Shipped editor, iosMath parsing, TextKit 2 attachment, horizontal scroll, accessibility and system keyboard; `FormattedTextView` owns the native attachment and viewport. | `test-results/ios/formula-review-fixes-r2-20261223.xcresult`, 73 UI and 287 unit tests, 0 failed. | Pass |

The formula paths have no runtime-version conditional branch, so the matrix includes each platform's target runtime only. The declared minimums remain API 29 and iOS 18.0. No minimum-runtime-only behavior is claimed. The available simulator and emulator satisfy the platform runtime requirement; a physical-device run was not required by the platform rule while those runtimes were available.

## Unsupported environment policy

- Policy: `fail_loudly`. A missing emulator, simulator, OS runtime, keyboard, parser dependency, or renderer result blocks the boundary row; no skip or warning is treated as a pass.
- Explicit unsupported-formula fallback: keep the original source as an editable atomic note element, show its source when the native renderer cannot display it, and preserve surrounding note editing. Covered by the formula unavailable and native renderer tests on both platforms.
- Excluded whole control words `\\ll` and `\\gg` remain rejected on both platforms, in accordance with the approved scope.
