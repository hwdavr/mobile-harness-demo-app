# Code Review — Home Preview Rendering Corrections

## Review Summary

**Reviewer:** independent evaluator; **Date:** 2026-12-05. **Verdict: REVISION REQUIRED.**

### Finding — legacy text can disappear on both platforms

[Android mapper](../../android/app/src/main/java/com/example/notesapp/data/notes/mapper/HomePreviewContentMapper.kt#L6) and [iOS mapper](../../ios/NotesTakingAppiOS/Data/Notes/HomePreviewContentMapper.swift#L4) identify an editor document using a regex matching either `"version":` or `"blocks":` anywhere in text beginning with `{`. For example, the legitimate legacy plain-text body `{"version":"draft"}` matches, but fails the version check and returns an empty preview (Android lines 12–17; iOS lines 10–17). A JSON example in a note, or even a nested matching field, can therefore vanish from Home. This violates the approved plan's requirement to preserve legacy plain text and FR-008/AC-017's actual body excerpt. Establish a reliable envelope discriminator and preserve non-envelope plain text, while retaining the approved metadata-safe behavior for recognized malformed/unsupported documents; cover the distinction on both platforms.

## Review Scope and Evidence Provenance

| Item | Value |
|---|---|
| Current commits / baseline | Android `706f9871b5fa7b04d8ebb6000459e1d5a716eabd`, iOS `d74a9f55b2d67f42ce06aedded237f46f814c1a4`; both dirty. Parent feature and fix are uncommitted, so scope is identified from the approved plan, initial source hashes in summary and implementation report, not a clean commit diff. |
| Baselines | Summary, approved fix and test plans, test review, living Home FR-001/AC-001, parent approved Home FR-007/008 delta, copied UI contract and approval evidence. Bug-fixing explicitly says a behavior-restoring fix adds no intent/spec; the fix plan references existing requirements and the approved parent design. Feature-review's contrary generic baseline wording is recorded as a workflow mismatch, not a source defect. |
| Production scope | Both repository mappings and new mappers; both Home screens and count resources; iOS AppComponents, AppColors and project registration. Existing parent Home behavior outside this fix is not attributed to the fix. |
| Tests | Both integration and authenticated journey tests, Android structure and boundary tests, iOS structure tests and shared scenarios; Stage 2 test-review findings preserved separately. |
| Invocation | `android-code-review`, `ios-code-review`, common code review and quality-check skills were read manually. Skill invocation interface unavailable; no tool invocation claimed. |
| Fresh checks | Android and iOS full-source bundles; Android Gradle build/tests/coverage task; iOS Xcode test/build; lifecycle validator. Logs in `evidence/review-{android-source,ios-source,android-build-test,ios-test}.log`. |

## Rule Applicability Reconciliation

| Rule ID | Approved decision / rationale | Trigger observed | Evidence checked | Result |
|---|---|---|---|---|
| ARCH | Required: data mapping | Repository transforms content; UI renders values | Mapper/repository call sites; Android full-source pass; iOS checker blocked | PASS semantic review; iOS gate non-passing |
| IMPL | Required: structured and legacy bodies | New detection/fallback | Finding above | REVISION REQUIRED |
| TEST | Required: integration and layout | Mapping and native geometry | Approved test plan, Stage 2 report, fresh command outcomes below | REVISION REQUIRED: legacy discriminator case missing; fresh platform execution blocked |
| SUI | Required: UI layout | Both folder screens changed | Card geometry source and recorded approved UI states | PASS scoped source; independent runtime pending |
| L10N | Required: localized counts | Compact visible, exact accessible counts | Resources and Home screens; recorded English boundary | PASS scoped source; full locale/runtime proof pending |
| NAV | N/A: no route change | No fix-scope route change | Approved file scope | N/A |
| API | Required: existing response mapping | Content transformed after GET | Repository and shared integration scenario | PASS contract unchanged; mapper defect under IMPL |
| OBS | N/A: no new recovery/logging | Synchronous transformation only | Mapper and repository source | N/A |
| ANL | N/A: analytics none | No changed event | Fix scope | N/A |
| SEC | N/A: no changed security boundary | User content parsed locally; no added content logging | Mapper/repository inspection | N/A |

## Requirement-to-Production Traceability

| Source / case | Production path and completion | Evidence | Result |
|---|---|---|---|
| FR-001/AC-001, FR-008/AC-017 structured excerpts | GET → repository mapper → Home state → card text | Both repository call sites and shared TC-01; runtime recorded in testing report | PASS for documented fixture; independent execution blocked |
| Legacy plain text | Same path; non-envelope input should survive unchanged | Both mapper regex guards and returns | REVISION REQUIRED, finding above |
| Null, empty, unsupported/malformed envelope | Mapper returns null/empty or suppresses recognized metadata | TC-01 recorded, mapper source | PASS for fixture; independent execution blocked |
| FR-007/AC-013, AC-024/025; UI-02 folder cards | Folder data → count label and fixed Home card bounds | Both Home screens; recorded boundary and user-approved visual artifacts | PASS scoped rendering source; independent runtime pending |
| AC-021 empty body | Mapper produces empty body; Home conditionally renders excerpt | Both screens and mapper | PASS scoped source |
| UI-01–06 / iOS shared-header colors | Home state branches and shared components | `ui_verification.android.json`, `ui_verification.ios.json`; recorded user approval | Recorded approval only; independent runtime review belongs to Stage 4 |

Parent feature AC-012/014–016, AC-018–020, AC-022/023 and arbitrary-depth count computation are not changed by the approved fix. Test review discusses additional parent-feature evidence gaps; these are not findings against this fix's source.

## State Completion and Reachability Audit

| State / entry | Production completion | Test-only substitute | Result |
|---|---|---|---|
| Repository successful GET → body mapping | Android `mapPreview`/`toNoteTitle`; iOS `mapHome` called by repository | No | REVISION REQUIRED for legacy input above |
| Folder count → visible and accessibility labels | Both Home card production rendering paths | No | PASS scoped source; runtime pending |
| Loading, error, retry and session transitions | Existing parent paths unchanged by fix | Not assessed as new fix behavior | N/A to source finding |

## Build & Test Results

Fresh attempts 2026-12-05 13:35 +0800, commits above; logs are not successful receipts.

| Check | Exit / provenance | Result / detail |
|---|---|---|
| Android `./gradlew assembleDebug testDebugUnitTest :app:koverXmlReportDebug` | 1; independently executed | FAIL to start: sandbox denied `~/.gradle/...zip.lck`; no build, tests or coverage generated. |
| iOS `xcodebuild ... -destination 'platform=iOS Simulator,name=iPhone 16' -derivedDataPath Build-review test -enableCodeCoverage YES` | 74; independently executed | FAIL to start: CoreSimulatorService unavailable and network package resolution denied. No tests or coverage generated. |
| Full-source rules, Android | 0; independently executed | PASS; `evidence/review-android-source.log`. |
| Full-source rules, iOS | 1; independently executed | FAIL: Swift package manifest compilation unavailable in sandbox; architecture, SwiftUI, localization and navigation checks could not run. Fixture failures in AI security contract are expected negative cases; its contract passed. |
| Lint / formatting / static lint | Not run | Explicit user instruction to ignore lint; previously attempted Android gate failed, iOS skipped (`evidence/code-quality-exception.md`). Neither is a pass. |
| Coverage overall / mapper | Not freshly run | Testing report records Android 83.12% / 100%, iOS 87.71% / 100%; no receipt validated for reuse here. Not an independent pass. |
| On-device UI / visual | Not run in this stage | Stage 4 owns runtime verification; recorded approvals and boundary results are not fresh evidence. |
| Suppression audit | Source inspection | No fix-scope suppression introduced in inspected files; global dirty changes outside fix scope not attributed to this fix. |
| Lifecycle validator | 0; independently executed | Tracker valid. |

## Rule Detail Findings

Architecture: transformation belongs to Data and DTOs remain there. UI localization and semantics reviewed in source; platform-specific full-source and runtime gates remain non-passing as above. The mapper implements supported document extraction, but its legacy detection violates the approved compatibility contract. No fix-scope new logging or secrets identified. No fix-scope layer violation identified. Broader uncommitted parent/harness changes are outside the approved fix scope and are not asserted to be unrelated defects.

## UI Verification

The user-approved twelve recorded state comparisons and boundary artifacts exist; they were not independently rerun in this code-review stage. Stage 4 must independently run runtime and conformance checks. No screenshot golden was used as approval evidence in this review.

## Security and Release Risk

No changed authentication, storage, transport or other security boundary was identified; mapper source adds no sensitive-content logging. Release risk is **medium** because valid existing note previews can disappear. No server or storage migration, feature flag, force update or backend deployment is planned; compatibility is incomplete until the finding is resolved.

## Recommendation

**Do not merge.** Return the mapper finding to Implementation; rerun the relevant regression tests and independently required gates in an environment with Gradle cache, simulator and dependency access. The user's lint instruction remains in effect and lint is not represented as passing. Resolve the Skill-interface/workflow mismatch through the owning workflow rather than silently asserting an invocation.


## Post-review Fix Pass — 2026-12-05

The user authorized a targeted correction for the legacy-text finding above. The Android and iOS mappers now preserve the shared-fixture bodies `{"version":"draft"}` and `{"blocks":"draft"}` while keeping supported extraction and malformed/unsupported-envelope suppression. Both cases reproduced RED on both platforms and passed GREEN after the correction. See [`evidence/json-like-legacy-fix.md`](evidence/json-like-legacy-fix.md) for commands, test counts, coverage, and result paths.

**Follow-up status for the legacy-text finding: Fixed ✅** — verified by Android TC-01 (1 test, exit 0), iOS TC-01 integration class (6 tests, exit 0), both full-source rule bundles, both builds, and mapper coverage at 100% on both platforms. This is an uncommitted working-tree fix; no commit hash is claimed. The original report verdict is a pre-fix assessment. The broader Test Review findings and Stage 1 handoff conflict remain open and require separate disposition.
