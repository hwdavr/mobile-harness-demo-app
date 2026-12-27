# Research — note-editor-code-blocks

Read on 2026-12-26 from primary sources (project pages, package metadata and platform documentation). Nothing was
downloaded into the repository or built; "not verified" below means exactly that.

## Highlighting library

Needs: the sixteen languages of `code-blocks.md#AC-041`, on the device with no network or telemetry (A8), a licence
that allows shipping, and token ranges the app can color with design tokens without changing a character (AC-006).

| Candidate | Licence | Fit | Verdict |
|---|---|---|---|
| highlight.js 11.13.0, common build | BSD-3-Clause, no dependencies | All fifteen highlighted languages built in (`shell` maps to `bash`, `html` to `xml`); `highlight.min.js` is 137,589 bytes, licence 1,514 bytes; published 2026-12-15; only 11.x is supported | **Chosen for both apps** |
| dev.snipme:highlights 1.2.0 (Kotlin) | Apache-2.0 | No JSON, HTML, CSS or SQL | Rejected |
| dev.hossain:compose-highlight | MIT | Runs highlight.js in a hidden WebView; needs Kotlin 2.3 (project is 2.0.0) | Rejected |
| Prism4j | Apache-2.0 | Archived 2023; no Shell, TypeScript or Rust | Rejected |
| io.github.rosemoe language-textmate | LGPL-2.1 | Needs Kotlin 2.4; grammar files per language | Rejected |
| HighlighterSwift 4.0.0 (iOS) | MIT | Wraps highlight.js and returns themed attributed text that would be translated back into tokens; one maintainer | Rejected |
| Highlightr (iOS) | MIT | No longer maintained | Rejected |

Sources: `github.com/highlightjs/highlight.js` (LICENSE, SUPPORTED_LANGUAGES, SECURITY.md),
`data.jsdelivr.com/v1/packages/npm/@highlightjs/cdn-assets@11.13.0`, the registry and repository pages of the rejected
candidates.

highlight.js's security policy says nothing about catastrophic regular expressions on untrusted input, so the apps bound
the input size and, where the engine allows, the run time.

## JavaScript engine

| Candidate | Licence | Notes | Verdict |
|---|---|---|---|
| Android `androidx.javascriptengine` 1.1.1 | Apache-2.0, Google Jetpack | Runs in an isolated sandbox process on the system WebView's engine, with no WebView instance and no access to app data beyond what is passed; data is passed with `provideNamedData`, never concatenated into script; heap limit and termination are optional features to query; one sandbox per process; supported on API 26+ only "if the WebView implementation supports it" | **Chosen** |
| `wang.harlon.quickjs` wrapper-android 3.2.3 | Apache-2.0 | Bundled native engine in the app process; one maintainer; works on every device | Fallback if the sandbox is unusable (needs user approval) |
| `io.github.dokar3:quickjs-kt`, `app.cash.zipline` | Apache-2.0 | Need Kotlin 2.4 | Rejected |
| `app.cash.quickjs` 0.9.2 | Apache-2.0 | No release since 2021 | Rejected |
| iOS `JavaScriptCore` (system) | Apple SDK | No dependency; no public execution time limit | **Chosen** |

Not verified: the lowest WebView version that supports the sandbox and its features, including on the project's API 34
emulator image; whether the 1.1.1 AAR accepts `compileSdk` 34. Both are the first checks of US-2.

Sources: `developer.android.com/jetpack/androidx/releases/javascriptengine`,
`developer.android.com/develop/ui/views/layout/webapps/jsengine`, the `JavaScriptSandbox` API reference.

## Editor body: text segments and code cards

Both apps edit the body in one native text field (`BasicTextField`; one TextKit 2 `UITextView`). A field wraps every
line at one width, so one field cannot hold a block that scrolls sideways. The specification keeps a selection inside
one code block or one run of text lines (`code-blocks.md#AC-017`), so separate fields can use native selection.

| Option | Result |
|---|---|
| One field, cards painted behind the code lines | No sideways scroll per block without replacing line layout, caret and selection geometry. Rejected |
| One app-owned editor view per platform (own layout, `InputConnection` / `UITextInput`) | Rewrites every delivered editor feature: marks, formulas, links, checklists, toggles, accessibility, input methods. Rejected |
| One native field per text run and per code block; one flat document; each field with its own native selection | Keeps native typing, input methods, handles and menus, and the existing single-field path for every other note. **Chosen** |

To check early on both platforms (first task of US-1): focus and keyboard when moving between fields, Backspace at the
start of a field, and sideways scroll with a composing input method.

Read in the current source: iOS `PlainTextView` already copies, cuts and pastes plain text only; Android can report a
Backspace before the first character (`EditorBackspaceInput`); the Android conflict draft view has one
`SelectionContainer` around the whole draft, which a draft with code must split.

## Theme

- Android: `UiModeManager.setApplicationNightMode` (API 31+) offers no "follow the device" value (`MODE_NIGHT_AUTO`
  switches by location and sensors), and `AppCompatDelegate` night mode recreates activities and does not cover a plain
  `ComponentActivity`. The app therefore resolves the theme itself from the saved choice and the device setting, on
  every supported API level. A `uiMode` change recreates the activity unless the manifest declares it.
  Sources: `developer.android.com/develop/ui/views/theming/darktheme`, `UiModeManager` API reference.
- iOS: a window's `overrideUserInterfaceStyle` reaches its sheets, alerts, keyboard and UIKit views; `.unspecified`
  follows the device.
