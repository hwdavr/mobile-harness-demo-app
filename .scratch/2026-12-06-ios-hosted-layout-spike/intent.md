# ios-hosted-layout-spike — Hosted Home layout test that sets its own screen size

**Mode**: fast
**Kind**: test-only
**Platforms**: ios
**Status**: Dropped — 2026-12-06 (user: too complicated; the test change was reverted)
**Input**: "Ok, try to use UIHostingController, so I don't need to capture and store the elements image, right?"

## Intent

The iOS structure tests are XCUITests that take the simulator's screen, so they fail on a 393 pt iPhone 16. Trial one
unit test that hosts `HomeContent` in a `UIHostingController` in a 390 x 844 window and reads element frames as numbers,
to learn whether this works before reworking the others. No image is captured or stored.

## Entry Check

- [x] Layers: test code only; no production file changes
- [x] No new screen or route, deep link, start-destination, auth-gating, or back-stack change, entity or migration, DTO/API, permission, platform service, dependency, or new analytics event
- [x] UI: not applicable — no view change
- [x] The kind's scenario rule holds (test-only: no acceptance criteria)
- [x] Bug fixes: not applicable
- [x] Production source files: none

## Acceptance Criteria

None — test-only

## Verification

| AC / Rule | iOS | Level |
|---|---|---|
| Hosted layout | `HomeHostedLayoutSpikeTests` (in `TabSelectionViewModelTests.swift`, an already registered file; a new file would need a project edit the test-only scope gate rejects) | unit |

## Result

Trial run 2026-12-06 (not a closed change; the test is still uncommitted and sits in `TabSelectionViewModelTests.swift`).

- `HomeHostedLayoutSpikeTests.testHomeFolderStripFramesAtDesignSize` passes on iPhone 16 (393 pt, `A0CE9DA0-…`) and on the
  390 pt "Sample Tabs Review 16e" (`D3D6FFF4-…`) with identical frames: the window is 390 x 844 on both, so the simulator's
  screen no longer matters. Logs: `spike-A0CE9DA0-9E30-4299-8002-48390788FA06.log`, `spike-D3D6FFF4-004C-4541-BB09-1391776102CB.log`.
- Without extra setup the hosted view exposed no accessibility elements (`spike-393.log`). Calling the private
  `_AXSSetAutomationEnabled` / `_AXSApplicationAccessibilitySetEnabled` from `libAccessibility` before hosting makes SwiftUI
  build its tree: every element then reports `accessibilityIdentifier` and a frame in points (`spike-393-ax.log`).
- All Notes card: x 16, 96 x 103, asserted to the same tolerances as the XCUITest bounds checks. No image is captured.
- Open: private API in a test, no safe-area insets in a window without a scene, taps not covered, one screen only.
