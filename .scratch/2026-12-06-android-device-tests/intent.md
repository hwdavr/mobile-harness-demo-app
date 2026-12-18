# android-device-tests — Repair the Android device tests and the suite crash

**Mode**: standard
**Status**: Archived — 2026-12-06
**Platforms**: android
**Input**: "Fix the android issues"

## Intent

Four instrumented tests still expected the `sample_home_title` header that commit `1d67f21` removed from Home.
Instrumented tests without a Notes fixture used the Notes host from local configuration, so on a configured machine they
called the real service, got 401, asked the fixture renewer to renew without a fixture, and crashed the app process.
The tests no longer depend on local configuration.

## Mode Reason

Raised from fast `test-only`: its scope gate allows only JVM tests under `src/test`, and these are instrumented tests
(`quick-change-gate.log`). The edits were already made under the fast record before that gate was run; approval is
therefore being asked after implementation.

## Scope

- In: `AccountJourneyTest`, `AppTabsJourneyTest`, `NotesFixtureSupport` under `app/src/androidTest`.
- Non-goals: production code, other tests, iOS.

## Acceptance Criteria

- Existing behavior, now tested against the shipped identifiers: `home-tab.md#AC-017`, `home-tab.md#AC-028`.

## Rule Applicability

Vocabulary and triggers: `harness/templates/rule-applicability-template.md`.

| Rule ID | Decision | Trigger / reason and planned evidence |
|---|---|---|
| ARCH | Required | Test composition only; full-source rules. |
| IMPL | Required | The optional fixture rule starts a real fixture or none; no stubs. |
| TEST | Required | Full device suite, before and after. |
| SUI | Not applicable — no view change | |
| L10N | Not applicable — no copy change | |
| NAV | Not applicable — no route change | |
| API | Not applicable — no endpoint, DTO or schema change | |
| OBS | Not applicable — no production logging or error handling change | |
| ANL | Not applicable — no analytics | |
| SEC | Not applicable — no auth, storage or transport change in the app; tests stop contacting the configured service | |

## Decisions

- Test composition: tests without a Notes fixture get a blank Notes host on every machine, so the shipped
  `createNotesService` fails the request loudly. Alternative (a fixture for every test) was not needed.
- `OptionalNotesFixtureRule` serves classes that mix tests with and without Notes data; `NotesFixtureRule` is unchanged.
- The removed header is replaced by `home_notes_heading` (with the `home-preview-items` fixture) or
  `sample_home_content`.

## Verification

| AC / Rule | Android | Level |
|---|---|---|
| AC-017 | `AccountJourneyTest.testAppTabsRemoveIllustrativeHomeNotes`; `AppTabsJourneyTest.sampleContentIsVisible` | device |
| AC-028 | `AccountJourneyTest.testAppTabsRemoveIllustrativeHomeNotes` | device |
| Stale header | also `AccountJourneyTest.testAuthenticationRestoreASavedSession`, `AppTabsJourneyTest.secondaryContentIsNotInteractive` | device |
| Suite crash | full `connectedDebugAndroidTest` in the working folder and in a copy without local configuration | device |

- Runtime evidence: none — no app change.
- Triggered gates: none.
- Independent review: no — no trigger.

## Open Questions

None.

## Result

Run on 2026-12-06, on `b036a1d` plus the uncommitted lint fixes and these test edits, `emulator-5554`.

- Before: the four tests fail on unchanged code, and in the working folder the process crashes with "Renewal requested
  without an active Notes fixture" (`../2026-12-06-home-selected-folder-border-title/evidence/android-device-all-isolated-baseline.log`,
  `android-account-changed-1.log`).
- After: full `connectedDebugAndroidTest` 56/56 in the working folder (`device-all.log`) and in a copy without local
  configuration (`device-all-clean-copy.log`).
- `testDebugUnitTest ktlintCheck detekt assembleDebug lintDebug` exit 0; unit tests 156, 0 failed;
  full-source rules exit 0 (`rules.log`). A first version that added a parameter to `NotesFixtureRule` failed the
  HTTP-boundary rule and was replaced by the separate optional rule.
- `installDebug` on `emulator-5554`.
- Approved by the user, 2026-12-06, after the edits; tracker row added then.
- Review: self-review — 0 blocking, 3 non-blocking: the `sample_home_note` absence assertion can never fail, since no
  view has that tag; no dedicated test asserts that an unannotated test makes no network call (the evidence is the full
  suite passing on a configured machine, where it crashed before); `testAuthenticationRestoreASavedSession` now checks
  only the Home content container and the selected tab.
- Self-check: pass
- Archive: no `specs/` delta; `archive-change.py` first refused the workspace, and archived it after the harness fix (`docs/changes/harness-retro-2026-12-06-archive-no-delta/`).
