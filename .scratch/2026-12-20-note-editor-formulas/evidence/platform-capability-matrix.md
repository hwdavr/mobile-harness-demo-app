# Platform capability and runtime evidence — note-editor-formulas

Checked: 2026-12-21. Formula editing crosses the OS text-input, selection, accessibility, and native-rendering boundaries on both platforms. The project uses simulator/emulator runtimes where available, as required by `RUNTIME-EVIDENCE`.

| Platform | Minimum API | Target API | Runtime tested | Boundary and resource owner | Evidence | Status |
|---|---:|---:|---|---|---|---|
| Android | API 29 | API 34 | Android Emulator API 34 (`Harness_API_34`, emulator-5556) | Shipped editor, AndroidMath parsing and bounded native bitmap rendering; `NativeFormulaRenderer` owns parse/render resources. The production editor tests use the software keyboard, selection gestures, draft storage and renderer. | `NoteEditorFormatRowTest` and `NoteEditorFormattingPlatformTest`, 23 instrumented tests; direct runner result on the API 34 emulator. | Pass |
| iOS | iOS 18.0 | Xcode/iOS Simulator 26.5 | iPhone 16e simulator, iOS 26.5 | Shipped editor, iosMath parsing, TextKit 2 attachment, horizontal scroll, accessibility and system keyboard; `FormattedTextView` owns the native attachment and viewport. | `Formula-UI-PostFallbackFix-20261221.xcresult`, 19 selected UI tests, 0 failed or skipped. | Pass |

The formula paths have no runtime-version conditional branch, so the matrix includes each platform's target runtime only. The declared minimums remain API 29 and iOS 18.0. No minimum-runtime-only behavior is claimed. The available simulator and emulator satisfy the platform runtime requirement; a physical-device run was not required by the platform rule while those runtimes were available.

## Unsupported environment policy

- Policy: `fail_loudly`. A missing emulator, simulator, OS runtime, keyboard, parser dependency, or renderer result blocks the boundary row; no skip or warning is treated as a pass.
- Explicit unsupported-formula fallback: keep the original source as an editable atomic note element, show its source when the native renderer cannot display it, and preserve surrounding note editing. Covered by the formula unavailable and native renderer tests on both platforms.
- Excluded whole control words `\\ll` and `\\gg` remain rejected on both platforms, in accordance with the approved scope.
