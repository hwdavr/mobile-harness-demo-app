# ios-xcresult-slim — Smaller iOS test result bundles

**Mode**: standard
**Status**: Cancelled — user, 2026-12-14 (no measurable size saving; scheme change reverted)
**Platforms**: ios
**Input**: "Yes, slim the scheme" (follow-up to "How to reduce the xcresult file size also")

## Intent

Every full iOS test run writes a 50–100 MB `.xcresult`; `ios/Build` holds 32 of them (1.7 GB with build
products). Most of the bulk is Xcode's automatic UI-test screenshots/recordings kept for passing
tests and coverage instrumentation of every target, including Swift packages the coverage gate
discards anyway. Outcome: the shared `NotesTakingAppiOS` scheme keeps automatic captures only for
failing tests and gathers coverage only for the app target, so result bundles shrink while gate
results and UI evidence stay the same. Affects developers and agents running the iOS gates.

## Mode Reason

Standard: a new test-action setting in the shared scheme. Fast `config` does not fit — its adapter
allows only existing values in `Package.resolved`, `project.pbxproj` version lines, and
`Config/*.xcconfig`, and this adds attributes to `.xcscheme`. No Rigorous trigger: no security,
data, contract, navigation, or architecture impact; a plain revert undoes it.

## Scope

- In: `NotesTakingAppiOS.xcscheme` `TestAction` — `systemAttachmentLifetime="deleteOnSuccess"`;
  `codeCoverageEnabled="YES"` with `onlyGenerateCoverageForSpecifiedTargets="YES"` and
  `CodeCoverageTargets` = `NotesTakingAppiOS` app target.
- Non-goals: user attachments (`XCTAttachment` with `.keepAlways` are UI-verification evidence and
  stay untouched); test selection, parallelism, timeouts; splitting UI and unit runs; deleting old
  bundles in `ios/Build`; Android.

## Impact

- **Anchors**: shared scheme `NotesTakingAppiOS` (Test action only); no screens, routes, strings, APIs, or events.
- **Code**: ios: scheme file only — used by every `xcodebuild … test` gate (`stage_gates.py` coverage
  step, `AGENTS.md` test command, `ui-verification` capture runs). No production or test source.
- **Related requirements (must not regress)**: none — test configuration only; every existing test must keep passing.
- **Contracts**: none — no openapi, journey, analytics, component, or string change.
- **Existing tests**: unchanged. `check-coverage.sh` already excludes `.xctest` targets and
  `SourcePackages/checkouts` paths, so app-only coverage gives the same percentage.
  `ui-verification` exports explicit `.keepAlways` attachments, which `systemAttachmentLifetime` does not touch.
- **Platform differences**: Android has no equivalent; not affected.
- **Knowledge**: none found.

## Acceptance Criteria

- With no behavior change, `home-tab.md#AC-004` and every other scenario covered by the existing iOS
  unit and UI tests must keep passing, and the iOS coverage gate keeps the same app-target coverage.

## Rule Applicability

Vocabulary and triggers: `harness/templates/rule-applicability-template.md`.

| Rule ID | Decision | Trigger / reason and planned evidence |
|---|---|---|
| ARCH | Required | No layer touched; scheme-only change, confirmed in self-check of the diff. |
| IMPL | Required | No production code; nothing to stub. Self-check of the diff. |
| TEST | Required | Full `xcodebuild … test` with coverage + `check-coverage.sh`, non-zero executed count. |
| SUI | Not applicable — no UI view, state, or copy change | |
| L10N | Not applicable — no user-visible copy | |
| NAV | Not applicable — no route or navigation change | |
| API | Not applicable — no endpoint or DTO change | |
| OBS | Not applicable — no runtime boundary or logging change | |
| ANL | Not applicable — analytics: none | |
| SEC | Not applicable — test-run configuration only; no auth, storage, network, or SDK change | |

## Decisions

- Automatic captures: `deleteOnSuccess` → keeps failure screenshots for debugging, drops passing
  ones; `keepNever` rejected (loses failure evidence).
- Coverage scope: app target only → matches what `check-coverage.sh` measures already.
- Timing: applied after the running `jscpd-refactor` iOS gate finishes, so its run is not affected.

## Verification

| AC / Rule | What is checked | Level |
|---|---|---|
| AC-004 | Existing Home unit and UI tests still pass in the full iOS run | unit / UI |
| No behavior change | Full iOS test run passes; app-target coverage percentage equals the previous run's | integration (gate) |
| Size | New coverage `.xcresult` size compared with the previous 100 MB bundle | gate evidence |
| UI evidence | `xcresulttool export attachments` still exports the explicit `.keepAlways` captures | UI |

- Runtime evidence: none — no runtime change.
- Triggered gates: iOS coverage gate.
- Independent review: no — no trigger.

## Open Questions

None.

## Result

Measured 2026-12-14, full `xcodebuild … test -enableCodeCoverage YES`, iPhone 16e, before and after the
scheme change. Decision 2026-12-14: reverted and cancelled. Nothing was delivered, so the tracker row was removed (there is
no cancelled status) and nothing was archived.

| Check | Before | After |
|---|---|---|
| Tests | 162 executed, 0 failures | 162 executed, 0 failures |
| App coverage (gate) | 94.07% (1966/2090), pass | 94.02% (1965/2090), pass |
| `.xcresult` size (`du -sk`) | 17088 KB | 17056 KB |
| Exported attachments | 5 PNG + manifest | 5 PNG + manifest |
| XCTest suite time | 1414 s | 1894 s (one run each) |

- Size: 32 KB (0.2%) smaller. The 50–100 MB premise did not reproduce; the baseline bundle was already 17 MB.
- Coverage: the gate's app-target figure differs by one line, `DefaultNoteTitleRepository.loadHome(for:)`
  (25/25 before, 24/25 after). Likely run-to-run variation; not confirmed.
- Bundles `ios/Build/xcresult-slim-before.xcresult` and `-after.xcresult` are kept as evidence.
- Not run: swiftlint, source rules, jscpd (no Swift file changed), self-review, archive.
