# Root Cause & Runtime Reproduction — 2026-12-05

## User report

The attached `Screenshot_1796428336.png` shows unequal Recent Folders card heights and note bodies displaying serialized JSON instead of readable note text.

## Runtime reproduction

`agent-device` is not exposed in this session. I used the connected Maestro runtime for a read-only screen inspection and screenshot; no account data or app settings were changed.

| Platform | Runtime | Steps and result |
|---|---|---|
| Android | `emulator-5554`, `Notion_API_33`; app build/version metadata is not exposed by Maestro | Opened the already-running Home tab, waited for its content, then inspected the hierarchy. `Business` and `My Family` occupy multiple title lines while `Report` and `Health` occupy one, producing different card bounds. Note-preview accessibility text begins with a serialized `version` / `blocks` document rather than its text children. |
| iOS | Simulator `D3D6FFF4-004C-4541-BB09-1391776102CB`, iPhone 16e, iOS 26.5; app build/version metadata is not exposed by Maestro | Inspected the already-running Home tab. `My Family` occupies two title lines while the first three folder titles use one. Note-preview accessibility text contains the same serialized `version` / `blocks` document. |

The Android screen tree reported a 1080 × 2400 px viewport. The iOS screen tree reported 390 × 844 pt. Both showed the same representative account content as the attached screenshot. The full user note text was not copied into this report.

## Fault localization

1. **API/data**: the existing item API carries `content` as a string. Both `DefaultNoteTitleRepository` implementations assign that string directly to `NoteTitle.body`.
2. **UI**: Android's folder title has no line limit. iOS uses `.lineLimit(2)`. Both cards have a 103 dp/pt minimum, not a uniform maximum/fixed layout; wrapping increases only some card heights.
3. **Expected correction**: convert supported versioned document blocks to paragraph-separated plain text before creating the domain preview; preserve legacy plain text. Constrain displayed folder titles and localized counts to one line with tail ellipsis, preserving full accessibility text and the approved 96 × 103 card geometry.

## Source fingerprints

- Android Home: `49f7302d6a02a17f5ae32622e6c7b6a4063f1ad9b57eae7360243940f950a59b`
- Android repository: `abcccad7ffe28a078f0b46c4a3a826b6001c994b43ea742f81128bb1d28a906b`
- iOS Home: `5561d0a2742e62b56b7466a60c69dfdc341ac4c445e0b2cf8ce9f45dfdbd86d8`
- iOS repository: `58242794473d40e2b6833a5f8cf99bf428bde5401a4324c0811d1d1a80cf4a8f`
