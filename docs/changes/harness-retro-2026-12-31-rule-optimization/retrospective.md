# Harness retrospective — rule optimization

## Incident and classification

**HARNESS_ENVIRONMENT** — the remaining 12 rule IDs occupied 25 documents with duplicate platform
contracts, repeated mechanically enforceable checks, and procedural advice loaded as rules.
Review loaded all conditional rules despite L1/L2/L3 policy; TEST's TDD description conflicted
with fast/standard workflows; iOS architecture described ViewModels inside Views and elsewhere
prohibited that placement; OBS examples suggested unsafe response-body logging.

## Invariant

Each invariant has one authoritative owner; applicable common and platform rule files are resolved
by ID (common first), while stage order, mechanical enforcement, and procedures are owned by
workflows, existing checks, and skills respectively. No gate or required evidence is waived by
shortening its instructions.

## Changes

- ARCH, SUI and SEC changed from platform-only to split contracts; shared responsibilities and
  trust-boundary requirements are in the common files, with platform APIs and differences retained.
- All twelve rule definitions shortened, including IMPL (existing Detekt/SwiftLint owns mechanical
  checks), TEST and TEST-PRACTICES (semantic test requirements), L10N, NAV, API, ANL, OBS and
  RUNTIME-EVIDENCE. The ten applicability IDs and load categories remain unchanged.
- OBS debugging procedures moved into the on-demand runtime-debugging skill; no raw response or
  private-data logging guidance. Platform keyboard differences remain explicit: Android's approved
  toolbar-visible exception is supported; iOS retains its established dismissal policy.
- Fast and standard workflows retain their RED/GREEN requirements, and their coverage instructions
  now explicitly require the existing --min-file=90 threshold for each new ViewModel/use case.
  Rigorous Testing uses the same rule, but automatic discovery of new class coverage targets is
  not added in this refactor.
- Review and UI-layer skills load conditional rules only when applicable. iOS manual stub grep
  replaced by existing SwiftLint plus semantic IMPL review. Templates refer to rule scope and
  registry rather than hard-coded document names. Registry, context-index, and budget fixtures
  now assert split resolution and count both common/platform L1 parts.

## Verification

Executed using available local Python 3.12. All named contract tests below exited 0:

- `rule-registry-contract-test.sh`, `context-index-contract-test.sh`, `instruction-budget-contract-test.sh`
  (includes description routing), `rule-applicability-contract-test.sh`
- `standard-change-contract-test.sh`, both platform `quick-change-contract-test.sh`
- `shared-ui-contract-test.py`, `visual-evidence-contract-test.sh`
- Both platforms' `coverage-contract-test.sh` and `ai-security-rules-contract-test.sh`
  (negative fixtures rejected), iOS `lint-stubs-contract-test.sh`
- `git diff --check` in consumer and core, rule resolution on both platforms.

Android `./gradlew :detekt-rules:test --offline --console=plain` could not start: Gradle wrapper
cache lock was denied by the environment. The Skill Creator validator could not import PyYAML;
the new skill's name/frontmatter/description were checked directly and repo description-routing
test passed. Neither blocked check is represented as passing.

Before: 2,633 rule lines / 15,053 words across 25 files. After: approximately 670 lines / 5,200
words across 28 files; the shared files remove much repeated material. Android and iOS L1 rule
bytes are reduced by approximately 46–47%, excluding indexes. Line counts are formatting-dependent;
word counts and measured rule bytes are better proxies for context savings than line count alone.

## Pending and handoff

Keep the ten applicability rows and all existing gate thresholds; no app source, product
requirements, tracker state or runtime evidence changed. App build/UI tests are not required for
this documentation/context refactor. Core changes are on harness-core branch
`feat/rule-optimization`.

## Review follow-up (approved by user, 2026-12-31)

A review ran all 122 contract tests, not only the subset listed above. Five failures came from this change: both
apps' `full-source-rules` and `visual-comparison` tests and `agent-skills-registration`. Fixes:

- `full-source-rules` expects `SEC` to resolve to the common file, then the app file. `visual-comparison` checks the
  screenshot-golden policy in the common runtime rule, which now owns it. The `runtime-debugging` skill is linked and
  listed in `AGENTS.md`.
- `TEST-PRACTICES` takes the version already on harness-core `main` (`dc14298`). That commit's checks are
  merged into this branch.
- Skill `product-documentation` is split into `product-docs-start` and `product-docs-close`; all callers are updated.
- The six callers that named app rule files now use rule IDs.
- `IMPL` says what Android lint does not catch; `RUNTIME-EVIDENCE` has the affected-journey command again; app `SEC`
  files keep app specifics only; paths and commands are formatted as code.
- `sliced-lane-generator` asks for the 90% per-file coverage check for new classes. The stage hook does not run it.
