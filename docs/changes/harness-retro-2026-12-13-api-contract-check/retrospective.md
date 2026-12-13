# Checking app code against the API contract

**Incident.** Rule `API` is triggered by new calls and DTO changes, but `.agents/project-rules.yml` listed its `contract-validation` check as `status: missing`: no script compared either app with `sharedContracts/openapi.yaml`. The backend and contract already exist, so the likely defect is an app that does not match them. Shared JSON scenarios can repeat the same wrong assumption.

**Classification.** `TEST_EVIDENCE_GAP`.

**Invariant.** An app call or DTO that contradicts the contract, or that the check cannot read, fails the check.

## Change

- `harness/scripts/check-api-contract.py --platform <android|ios>` with `lib/openapi_contract.py` (contract reader and comparison) and `lib/source_text.py`.
- `android/harness/scripts/kotlin_api_client.py` reads Retrofit interfaces and Moshi DTOs. `ios/harness/scripts/swift_api_client.py` reads `makeRequest`/`performJSON` calls and Codable DTOs, expanding paths built by a `switch` or ternary. Each is exposed as `api_client_model` in the app's `harness/platform_adapter.py`.
- `contract-validation` in the registry now names the script.
- Tests: `harness/scripts/tests/api-contract-contract-test.py` breaks copies of the shipped clients in 22 ways and expects each specific finding.

No gate calls the check yet. No app source, workflow, rule, or skill changed.

## Result on the current code

| App | Calls | DTOs | Mismatches | Unresolved | Risks |
|---|---|---|---|---|---|
| Android | 9 | 9 | 0 | 0 | 0 |
| iOS | 9 | 8 | 0 | 0 | 2 |

Both iOS risks come from `CreateItemRequestDTO.content`, one optional field shared by `POST /v1/folders` (the contract has no `content`) and `POST /v1/notes` (the contract requires it). The only caller, `DefaultCollectionsRepository.createItem`, passes `isFolder ? nil : ""`, so today's requests are correct. The type does not enforce it. Android uses two DTOs.

## Limits

- It reads source. It does not prove what the backend returns, or how the app handles error statuses.
- Enum values, string formats, and response `required` fields that the app decodes as optional are not checked.
- The readers follow the current client style. Another style, such as `allOf` in the contract or a request built outside `makeRequest`, is reported as `UNRESOLVED` and fails.

## Verification

- `api-contract-contract-test.py` (6 tests), `required-checks-contract-test.py` (9 tests), and the `rule-registry`, `rule-applicability`, `context-index`, `standard-change`, `claude-hooks`, and `instruction-change-approval` contract tests: PASS.
- The YAML reader's output equals Ruby Psych's for `openapi.yaml`, apart from trailing newlines on `|` text.
- `run-platform-gate-tests.sh`: 37 passed, 1 failed (`android journey-registry-contract-test.sh`), as on `main`.
- No app source changed, so app builds and device tests were not run.
