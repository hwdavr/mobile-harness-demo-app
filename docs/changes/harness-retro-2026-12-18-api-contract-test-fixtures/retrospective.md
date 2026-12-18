# Harness Retrospective — API contract test runs on frozen fixture clients

## Incident

- **Trigger**: `api-contract-contract-test.py` failed on `main` (2026-12-18) after note-editor US-2.
- **Observed evidence**: five failures.
  - The shipped-client test asserted `9 call(s)`; both apps now make 10.
  - Three iOS broken-client cases failed with `the fixture text must occur once`, because US-2
    rewrote `NotesService.swift`.
  - One case expected a line number (`NotesService.swift:211`) that had moved.
- **Affected stage**: harness CI contract tests, not an app gate. `check-api-contract.py` itself
  passed on both apps (0 mismatches, 0 unresolved).

## Classification

`HARNESS_ENVIRONMENT`. The test edited live app source by exact text and pinned a live call count,
so every legitimate app change to the API client broke it.

## Invariant

The API contract check's own tests run on frozen inputs. Live app code is checked only for matching
the contract, so adding or moving an app call never breaks the harness test, while a reader that
finds fewer calls still fails it.

## Harness change

| Area | Change |
|---|---|
| Fixtures | New `harness/scripts/tests/fixtures/api-contract/{android,ios}/…/NotesService.*`. Each is the single file that holds every call and DTO, frozen at the app commits the test was written against (android `21b962d`, ios `f414587`). Both pass the check with `9 call(s)`. |
| Test | `harness/scripts/tests/api-contract-contract-test.py`. Broken-client, risk and contract-change cases run on the fixtures. The new `test_the_readers_find_every_call_in_the_frozen_clients` pins `9 call(s)` on the fixtures. `test_the_shipped_clients_match_the_contract` asserts `0 mismatch(es), 0 unresolved` on the live apps, with no count. |

## Verification

- `python3 harness/scripts/tests/api-contract-contract-test.py`: 7 tests, OK. Before the change,
  5 failures.
- Negative check: with `POST` removed from the Kotlin reader's `_HTTP` pattern,
  `test_the_readers_find_every_call_in_the_frozen_clients` fails. The reader was restored afterwards
  and the `android` submodule is clean.
- `python3 harness/scripts/check-api-contract.py --platform android|ios` on the shipped apps: PASS,
  10 calls each.

No app source changed.

## Remaining risk

- The fixtures do not follow new client syntax that a future app change introduces. When an app
  starts using a construct the readers do not know, the live-app test reports it as `UNRESOLVED`;
  add that construct to a fixture together with the reader change.
