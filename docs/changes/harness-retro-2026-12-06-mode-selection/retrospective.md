# Harness retrospective — mode selection follows risk (2026-12-06)

## Incident

A review of `harness-router` "Choose the mode" against the adaptive-execution guidance
(`simplify-agent-execution.md`, §4) found that routine work was pushed into heavier modes than its risk
warrants:

- A changed-file cap (≤5 / ≤12 / ≤15 production files, `check-quick-change.sh`) disqualified fast changes
  by size, although the router said modes are never chosen by file count.
- Any defect needing a device to reproduce went to `bug-fixing` (7 stages, 2 approvals) before risk was
  judged, so a padding bug seen only on a device could not use fast mode.
- "Two or more user stories" made an ordinary feature Rigorous.
- Dependency and configuration changes were always Standard, and "dependency" (Standard) overlapped with
  "an SDK" (Rigorous `SEC`).
- Existing test coverage and reversibility were not selection factors.
- "New navigation host" and "start destination" were Rigorous without a risk basis in the guidance.

## Classification

`WORKFLOW_GAP` — the selection rules existed but encoded size proxies instead of risk.

## Invariant

Fast mode is bounded by kind, layers, scenario counts, and risk triggers, never by a changed-file count;
every request, defects included, is routed by the same risk checks.

## Harness change

| Layer | Change |
|---|---|
| Router | `.agents/skills/harness-router/SKILL.md` — Rigorous first (adds a reversibility trigger, new-SDK definition, ordered-slice wording; keeps auth-gating navigation and deep links); unknown-cause defects → `bug-fixing`; Standard takes new nav hosts, start destinations, other dependencies, multi-story features delivered together, known-cause device bugs, and refactors of untested code; Fast adds `config` and visual defects as `appearance`; one dependency definition; no file limits. |
| Workflows | `quick-change.md` — Kinds table without a file column, new `config` kind, entry check without a file limit and with a refactor-coverage item. `standard-change.md` — a bug fix records its root cause and a RED/GREEN reproduction test at the lowest layer. |
| Index | `AGENTS.md` — bugs route through `harness-router` first. |
| Gate | `harness/scripts/check-quick-change.sh` — `MAX_PROD_KT*` removed (file count is reported, never enforced); `ENTRY_ITEMS` 6 → 5; `config` kind: only the adapter's `QUICK_CHANGE.CONFIG_FILES`, every changed line must match the file's version/value patterns, the same keys before and after (no new dependency, plugin, pin, or setting), no production code, no new config file. |
| Adapters | `android/harness/platform_adapter.py` (build.gradle.kts dependency/plugin/app-version lines, `gradle.properties`, wrapper properties) and `ios/harness/platform_adapter.py` (app `Package.resolved`, pbxproj version lines, `Config/*.xcconfig` except secrets). |
| Template | `harness/templates/quick-change-intent-template.md` — `config` kind, five entry items, reversibility and coverage wording. |
| Regression tests | `tests/platform/{android,ios}/quick-change-contract-test.sh` — former file-cap failures now pass; new `config` cases (bump passes; new dependency or key, non-version line, new file, production code, missing config file, cited AC fail). `tests/description-routing-contract-test.sh` — pins the new routing rules and the absence of file limits. |

## Verification

- `bash harness/scripts/tests/platform/android/quick-change-contract-test.sh` → PASS
- `bash harness/scripts/tests/platform/ios/quick-change-contract-test.sh` → PASS
- `bash harness/scripts/tests/description-routing-contract-test.sh` → PASS
- `bash harness/scripts/tests/instruction-budget-contract-test.sh` → PASS
- All other `harness/scripts/tests/` contract tests → PASS, except
  `tests/platform/android/journey-registry-contract-test.sh`, which fails identically with this change
  reverted (missing `output-metadata.json` from its fake build) — pre-existing, not addressed here.
- `bash harness/scripts/check-feature-lifecycle.sh` → valid; `git diff --check` clean in all three repos.
- No app source changed; app build, unit, and lint gates were not relevant.

## Routed items / remaining risk

- `bug-fixing` itself is unchanged: an unknown-cause defect still runs its full pipeline after the cause
  is found. Re-routing by mode after Stage 1 would need a `bug-fixing` edit.
- "Patch or minor" for `config` is judged in the entry check; the gate does not compare semantic versions.
- No representative agent run of the new routing was performed.
