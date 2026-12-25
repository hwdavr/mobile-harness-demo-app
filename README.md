# Mobile Harness Engineering

**Want to build a production-grade Android and iOS app without manual testing?**

This repository is a harness for AI coding agents: workflows, rules, skills, and mechanical gates
that sit around the agent and decide when its work is done. You approve a clear spec. The agent
implements it, writes the tests, and runs every gate. When the gates pass, the result is what the
spec asked for, and the proof is on disk: every acceptance criterion traced to a test that passed,
build, lint, and coverage receipts tied to the exact commit, each UI state rendered beside its
approved design, and real device runs for anything that touches the platform. Nobody has to read
the diff or tap through the app.

**Starting your own app?** One script creates a new project with this harness and your names:
[set up a new project](#use-it-in-your-own-project).

The agent writes and runs these tests for every change, picking the lowest layer that proves each
requirement:

| Test | What it proves | Runs on |
|---|---|---|
| **Unit** | Business rules, use cases, ViewModel state, mappers | JVM / Mac, in seconds |
| **Integration** | Repository → use case → ViewModel data flow, API parsing, errors, retry, cache — against shared JSON API scenarios used by both apps | JVM / Mac |
| **UI conformance** | Every UI state looks like its approved design and has all its test IDs in place | Robolectric / Swiftshot, no device |
| **On-device UI** | Rendering, gestures, navigation, and lifecycle on a real runtime | Emulator / simulator |
| **Journey** | A subset of on-device UI tests: critical user journeys, registered in `journey-registry.yaml`, launched from the real app entry with real gestures, then rerun as the regression suite | Emulator / simulator |
| **Platform boundary** | Real OS behavior: permissions, SDKs, locales, device capabilities | Real emulator / simulator / device |
| **Exploration** | The installed QA build meets its acceptance criteria, then the agent probes edge cases and recovery within a time budget | Installed app, driven by the agent |

Coverage must stay at 80% overall and 90% for new ViewModels and use cases.

It ships with a working example: a notes app built natively for both platforms
([Android](https://github.com/hwdavr/NoteEditorAndroid) in Kotlin + Jetpack Compose,
[iOS](https://github.com/hwdavr/NoteEditorIOS) in Swift + SwiftUI), developed entirely through
this harness.

```text
 you                      agent                                  gates
 ───                      ─────                                  ─────
 describe the change ──▶  route by risk ─▶ write the spec
 approve the spec    ◀──  (intent.md + acceptance criteria)
                          implement ─▶ test ─▶ fix ────────────▶ build · tests · coverage · lint
                                                                 architecture · UI rules · L10N
                                                                 traceability · device evidence
                          independent AI review (high risk) ──▶ blocking findings = 0
 approve the UI      ◀──  side-by-side captures vs. design
 merge               ◀──  Complete: every gate passed, evidence on disk
```

> **What you still do.** The harness removes line-by-line code review and manual test passes, not
> judgment. You approve the spec before work starts, approve how each new screen looks against its
> design, and make the final merge call. Everything between those points is the agent's job, and
> the gates decide whether it is done.

---

## Why a harness

An AI agent writes code quickly, and it also says "done" quickly. Without a harness you
compensate with review and manual QA. This project moves that checking into the repository:

| Without a harness | With this harness |
|---|---|
| "Tests pass" is a claim in a chat message | Every gate writes a receipt; a stage advances only on exit code 0 |
| Reviewers catch layer violations, hardcoded strings, missing test IDs | Source-rule checkers reject them on the full tree, every time |
| UI drift is found by eye | Each UI state is captured at its design viewport and compared structurally |
| Acceptance criteria and tests drift apart | Every `AC-###` must map to a real test method with passing evidence |
| A missing simulator quietly skips a test | Missing devices, models, or services fail loudly — never PASS |
| Instructions grow until the agent ignores them | Instruction budgets and behavioral evals are themselves tested |

The principle: **a check that is not executed does not count.** A confidence statement, an
unexecuted plan, or a screenshot without assertions satisfies nothing.

---

## What keeps the code correct

### Harness: what the agent is told

| Part | Where | What it does |
|---|---|---|
| **Index** | [`AGENTS.md`](AGENTS.md), `android/AGENTS.md`, `ios/AGENTS.md` | Non-negotiable rules and routing; loaded every session within a tested size budget |
| **Workflows** | [`.agents/workflows/`](.agents/workflows/) | Stage order, approvals, and gates for each kind of work |
| **Rules** | [`.agents/rules/`](.agents/rules/) + each app's `.agents/rules/` | Architecture, testing, UI framework, localization, navigation, API, analytics, observability, security — loaded only when triggered |
| **Skills** | [`.agents/skills/`](.agents/skills/) + each app's `.agents/skills/` | Reusable procedures: impact analysis, spec writing, implementation, testing, review, UI verification, bug fixing |
| **Roles** | [`.agents/agents/`](.agents/agents/) | Planner, designer, implementer, tester, evaluator — an evaluator never reviews its own work |
| **Templates** | [`harness/templates/`](harness/templates/) | The exact shape of specs, plans, reviews, and summaries, so gates can read them |

Every change has a **Rule Applicability** table with all ten rules — `ARCH`, `IMPL`, `TEST`, `SUI`,
`L10N`, `NAV`, `API`, `OBS`, `ANL`, `SEC` — each `Required`, `Not applicable — <reason>`, or an
approved exception. Reviews reconcile the table against the actual diff.

### Gates: what is checked

**Platform gates** (each app, [`ci-checks.md`](.agents/gates/ci-checks.md)):

| Gate | Android | iOS |
|---|---|---|
| Build | `./gradlew assembleDebug` | `xcodebuild … build` |
| Unit + integration tests | `./gradlew testDebugUnitTest` | `xcodebuild … test` |
| Coverage | ≥ 80% overall, ≥ 90% new ViewModels / use cases (Kover) | same (`.xcresult`) |
| Lint and static analysis | ktlint, detekt, Android Lint | SwiftLint |
| Source rules (full tree) | architecture layers, Compose rules, localization, navigation, test-assertion quality, AI/security | the same rules for SwiftUI |
| On-device UI tests | instrumented tests on an emulator or device | XCUITest on a simulator |

**Workflow gates** ([`harness/scripts/`](harness/scripts/), run with `--platform android|ios`):

- **Spec ↔ plan consistency** — the plan matches the approved spec's SHA-256.
- **Acceptance traceability** — every acceptance criterion maps to a test method, a command, and
  successful evidence.
- **Platform evidence** — features that touch OS APIs carry a capability matrix and a real
  on-device boundary test; fake-only evidence is rejected.
- **UI conformance** — every UI state is captured at its design viewport, passes a structural
  check, reuses registered design-system components, and has recorded approval. No screenshot
  goldens.
- **Production journeys** — every registered route has a journey test.
- **Evaluation and fix contract** — a review verdict, its blocking findings, and the tracker status
  must agree.
- **Duplication** — reuse is looked up before coding, and no new copy-pasted code may land after
  it (see [below](#code-duplication-graphify-before-jscpd-after)).
- **Lifecycle** — the feature tracker in [`docs/product/product.md`](docs/product/product.md) stays
  consistent.

### Code duplication: Graphify before, jscpd after

Duplication is handled at both ends of the implementation:

**Before implementation — find what already exists ([Graphify](harness/tools/harness-tools.md#graphify)).**
During [impact analysis](.agents/skills/impact-analysis/SKILL.md), before the spec is approved,
the agent queries a local code graph of each app (`code-intelligence.py`) for existing
implementations, their callers, and their dependencies, so the plan reuses a component, use case,
or helper instead of writing a second one. Graph results are leads: each is confirmed in source,
and a missing or stale index falls back to plain text search. Graphify is opt-in
(`enabled: true` in the [tool registry](harness/tools/registry.yaml)).

```sh
python3 harness/scripts/code-intelligence.py --scope android --refresh --mode callers TreeSearch
```

**After implementation — prove nothing was copied ([jscpd](harness/tools/harness-tools.md#jscpd)).**
jscpd runs locally on each app's production sources, in three roles:

| Role | Command | Blocks? |
|---|---|---|
| **New-clone gate** — fails only on clones *added* since the slice's Verify Baseline commit, so existing duplication never blocks. Catches renamed copies too (identifiers, literals, and annotations ignored), and skips clones made only of `import` lines. | `run-stage-gate.py … --stage Implement` (sliced lane), or `--stage 'Code Quality Fix' --jscpd-gate` | Yes |
| **Report** — exact clones (JSON + Markdown), functions with a similar structure, near-miss clones with a few changed lines, and the ten most complex files. | `duplication.py --platform android\|ios` | No |
| **Android ↔ iOS compare** — pairs each Android function with its closest iOS function by meaning (a local embedding model; nothing leaves the machine) and lists the ones without a counterpart. Used in the [migration workflow](.agents/workflows/android-to-ios-migration.md). | `duplication.py --compare` | No |

```text
FAIL jscpd gate (android): 5 clone(s) added since HEAD (.scratch/jscpd/android/jscpd-new.json)
  renamed, 12 lines: android/…/FoldersSheets.kt:142-153 <-> android/…/ItemActions.kt:306-317
  …
```

**Enforced by hooks**, not by the agent's memory ([`.claude/settings.json`](.claude/settings.json),
`.codex/hooks.json`): edits to instruction files and source edits without an approved spec need your
confirmation, edited files are rule-checked on save, stage progress is generated from gate receipts, and a session
cannot stop with a dirty tree that fails the lifecycle, approval, or stage gates.

**The harness tests itself.** 50+ contract tests in [`harness/scripts/tests/`](harness/scripts/tests/)
prove each gate rejects what it should, and [behavioral evals](harness/evals/) run real agent
sessions to check that the agent follows the workflows — run before every rule change and model
upgrade.

---

## UI: from intent to verified screens

UI work is designed and approved **before** any code is written, and the approved design becomes
the yardstick the implementation is measured against.

```text
intent.md          UI_contract.md               design tool              app code             ui_verification.json
(UI scope)   ──▶   every state of every   ──▶   one frame per     ──▶   implement    ──▶     capture each state
                   screen, exact copy,          state, design-           to the               beside its design,
                   controls, test IDs           system tokens            contract             structural check,
                                                ⛔ you approve                                ⛔ you approve
```

**1. The contract lists every state.** The [`ux-design`](.agents/skills/ux-design/SKILL.md) skill
writes `UI_contract.md` from the approved spec: one row per screen state — success, empty,
loading, failure, typing, and any other — with its design frame, viewport, enabled and disabled
controls, exact copy, test identifiers, accessibility, and the deterministic fixture that renders
it. A real excerpt (Home search):

| State ID | Viewport | State controls |
|---|---|---|
| `home-search-results` | 390x844 | field with query "plan"; clear button enabled; folder cards and note options enabled |
| `home-search-no-matches` | 390x844 | field with query; clear button enabled; search empty message |
| `home-search-loading` | 390x844 | field enabled with query; shared Home loading indicator; no cards |
| `home-search-failed` | 390x844 | field enabled with query; one shared error with one Retry |

**2. The agent drives the design tool.** The [`ui-design-tool`](.agents/skills/ui-design-tool/SKILL.md)
skill reads [`UX/design-tool.json`](UX/design-tool.json) — OpenPencil (`.fig`), pen.dev (`.pen`),
or Claude Design (screens copied into `UX/claude-design/`) — and draws one frame per state using the tokens and registered components in
`UX/design-system/README.md`. An off-system value needs your approval. The frames are exported
as review images:

<table>
  <tr>
    <td align="center"><img src="docs/assets/readme/design-home-search-results.png" width="190" alt="Search results"><br><sub>Success: results</sub></td>
    <td align="center"><img src="docs/assets/readme/design-home-search-no-matches.png" width="190" alt="No matches"><br><sub>Empty: no matches</sub></td>
    <td align="center"><img src="docs/assets/readme/design-home-search-loading.png" width="190" alt="Loading"><br><sub>Loading</sub></td>
    <td align="center"><img src="docs/assets/readme/design-home-search-failed.png" width="190" alt="Load failed"><br><sub>Failure: retry</sub></td>
  </tr>
</table>

You approve the frames. From then on they are the reference; changing behavior or the state list
goes back to the spec, not into the design.

**3. The implementation is compared with the approved design.** The
[`ui-verification`](.agents/skills/ui-verification/SKILL.md) skill renders each state at its
viewport with its fixture and places it beside its design. Neither platform needs a running
emulator, simulator, or device for this, so a full set of states renders in seconds to minutes
rather than one screen at a time:

| Platform | Renderer | How it runs |
|---|---|---|
| Android | [Robolectric](https://robolectric.org) | The real Compose screen, rendered on the JVM inside a unit test, at the design viewport (390x844 dp) |
| iOS | Swiftshot (`brew install lukasanda/tap/swiftshot`) | Each state is a named SwiftUI `#Preview` of the production screen; Swiftshot renders it on the Mac at the device size without booting a simulator |

States the renderers cannot draw — the open software keyboard, for example — still get an
on-device capture. Each state must also pass a structural test (every test identifier present, in
order, within its bounds) and use the registered components. You approve each state side by side:

<p align="center">
  <img src="docs/assets/readme/compare-ios-home-search-failed.png" width="560" alt="Design (left) and the iOS implementation (right) of the search failure state">
  <br><sub>Design (left) and the shipped iOS screen (right) for <code>home-search-failed</code></sub>
</p>

The result is recorded per state and gated by `check-visual-evidence-contract.sh`:

```json
{
  "state_id": "home-search-failed",
  "design_image": "design/mockup_home-search-failed.png",
  "review_capture": "evidence/ios/ui/home-search-failed.png",
  "comparison_image": "evidence/ios/ui/compare/home-search-failed.png",
  "capture_sha256": "a678f77f…",
  "review_decision": "approved",
  "review_notes": "'Couldn't load your previews.' and Retry match the design.",
  "result": "PASS"
}
```

There are deliberately **no screenshot goldens**: a golden recorded from the implementation only
freezes what was built. The reference is always the approved design.

---

## Three modes, chosen by risk

Use [Product Explore](.agents/skills/product-explore/SKILL.md) to shape a new product or revisit
product-wide scope, priorities, or architecture. Approve the proposed specification and roadmap
before they are recorded in `docs/product/product.md`; [Starting a new product](#starting-a-new-product)
shows the whole path from idea to features. When you select a roadmap item for delivery,
the router uses that context and starts the existing feature workflow.

The [`harness-router`](.agents/skills/harness-router/SKILL.md) picks the mode from risk and
uncertainty — never from file count or the word "small". When unsure, it picks the higher one, and
a mode only rises after approval.

| | **Fast** | **Standard** | **Rigorous** |
|---|---|---|---|
| **For** | One bounded change: a refactor, a logic bug a unit test reproduces, a visual fix, a small screen, a config bump | New or changed behavior: a new screen or route, an API integration, an additive DB change, a new dependency, a multi-story feature | Anything a revert cannot undo or that touches trust: auth, tokens, sensitive storage, network/TLS, WebView, AI, destructive migrations, breaking API changes, deep links, complex concurrency |
| **Workflow** | [`quick-change`](.agents/workflows/quick-change.md) | [`standard-change`](.agents/workflows/standard-change.md) | [`harness-planning`](.agents/workflows/harness-planning.md) → [`sliced-lane-generator`](.agents/workflows/sliced-lane-generator.md) |
| **Spec** | One `intent.md` record | `intent.md` + requirement deltas (+ UI contract) | `intent.md` + deltas + approved `implementation-plan.md`, hashed |
| **Your approval** | Only for behavior and screen changes | Once, on the spec | Spec and plan |
| **How the agent works** | Single agent, one record, gates | Any order; done = completion checklist | One slice per user story, each with stage gates and receipts |
| **Review** | Gates + self-check | Self-review; independent AI review for database migrations, public API changes, or overridden security triggers | Independent AI evaluator; blocking findings go to [`harness-fix`](.agents/workflows/harness-fix.md) |

**Bugs** with an unknown cause go through [`bug-fixing`](.agents/skills/bug-fixing/SKILL.md):
reproduce with a failing test first (RED), get the fix plan approved, then fix and prove it GREEN.

**Porting** Android behavior to iOS uses
[`android-to-ios-migration`](.agents/workflows/android-to-ios-migration.md): Android is the behavior
authority, every class is mapped, and parity tests prove the port.

---

## After merge: AI-driven feature acceptance

The modes above end at "development verified". Before a release, the
[`feature-acceptance`](.agents/workflows/feature-acceptance.md) workflow has the agent test the
**installed QA build** on a real emulator, simulator, or device — the way a QA engineer would, but
with every step recorded.

| Phase | What the agent does |
|---|---|
| **0. Bootstrap** | Proves the installed app is the CI artifact built from the merged commit (package or bundle ID, version, signing); picks disposable QA accounts and synthetic data. Unknown build identity makes the run inconclusive. |
| **1. Planned acceptance** ⛔ | [`test-design`](.agents/skills/test-design/SKILL.md) turns the approved acceptance criteria into a versioned test plan. **You approve the plan.** Then [`exploratory-qa`](.agents/skills/exploratory-qa/SKILL.md) drives the app through [agent-device](https://github.com/callstack/agent-device) — tapping, typing, reading the screen — and records evidence and a replay for every case. |
| **2. Exploratory QA** | Within a fixed budget (for example 20 minutes or 60 actions), the agent probes risk targets the plan does not cover: edge inputs, interruptions, recovery. Findings stay separate from the planned results. |
| **3. Consolidate and gate** | Each acceptance criterion is covered only when all its cases pass. The verdict is **BLOCKED** (a critical failure), **INCONCLUSIVE** (critical proof missing), or **READY FOR HUMAN SIGN-OFF**. |
| **4. Cleanup** | Restores every setting, mock, and account it touched, and verifies the restoration. |

Backend responses can be controlled with [WireMock](.agents/skills/api-mocking/SKILL.md) to reach
states a real server will not produce on demand (timeouts, conflicts, empty lists).

A confirmed defect does not end at a report: it goes to `bug-fixing` with its replay, gets a
reproduction test, and — once fixed and passing — its replay is promoted into a **QA regression
registry** that every later plan replays. The agent writes the report; release sign-off stays
with you.

---

## Quick start

**Prerequisites:** JDK 17 and the Android SDK, Xcode 16+ (iOS 18 simulator), Python 3, git,
and an agent that reads `AGENTS.md` ([Claude Code](https://claude.com/claude-code) and Codex have
hooks configured here).

```sh
git clone --recurse-submodules https://github.com/hwdavr/mobile-harness-engineering.git
cd mobile-harness-engineering
bash harness/scripts/check-feature-lifecycle.sh
```

Add your secrets to the untracked files (`android/local.properties`,
`ios/Config/Secrets.xcconfig`), then start your agent in the repository root and describe a change:

> Add a "Duplicate note" action to the note's action sheet on both apps.

The agent routes it, asks the product questions it cannot answer from the code, writes the spec,
and stops for your approval. After that it works until every gate passes, then reports the
evidence.

---

## Use it in your own project

The harness lives in its own repository, [mobile-harness-engineering](https://github.com/hwdavr/mobile-harness-engineering),
and this example notes app uses it as the `harness-core` submodule. `harness/`, `.agents/` and the apps' harness scripts
are links into it. The setup script creates a separate project that uses the same submodule, with your names.

```sh
python3 harness/scripts/init-project.py --output ../acme-tasks --name "Acme Tasks" \
  --android-package com.acme.tasks --ios-target AcmeTasks
```

| You get | Left behind |
|---|---|
| The shared rules, skills, workflows, gates, hooks, and templates, through links | `.scratch/` workspaces and `docs/changes/` |
| The platform harness in `android/` and `ios/`, with your package and Xcode target | The notes app's source code |
| An empty feature tracker, journey registry, design system, and API contract | Its requirements, designs, API, and test scenarios |

Then follow **Finish the setup** in the new project's `README.md`: add your apps as submodules, check the app facts,
tune the platform rules to your architecture, and define the product with `product-explore`.

**App facts live in one file per app**, `harness/app.json`: package or Xcode target, simulator, routes, and the paths
each feature owns. `harness/platform_adapter.py` reads it, and the common gates read the adapter. A contract test
(`harness/scripts/tests/project-setup-contract-test.py`) fails if the example app's names return to the harness code.

Projects share harness fixes: change the harness in its own repository, then update the submodule in each project
(`git submodule update --remote harness-core`). For an existing project, see the harness's README. The harness is built for an app on
both platforms; a single-platform setup has not been tested.

---

## Starting a new product

Learn with a quick prototype first, then use the harness for the product you ship. Steps 1–6 happen once;
step 7 repeats for every feature.

| Step | What you do | Move on when |
|---|---|---|
| **1. Product** | Run [`product-explore`](.agents/skills/product-explore/SKILL.md) for the goals, users, first release, and roadmap | You approve the scope in `docs/product/product.md` |
| **2. Main screens** | List the 3–5 most important tasks and design only the 3–5 screens they need, not the whole app | You know which screens matter most |
| **3. Style** | Try 2–3 clearly different styles on the **same three screens**: a list, an editor, and a form or sheet | You pick one style |
| **4. Prototype** | Have an agent build those screens on **one platform**, straight from the design, without the harness | You have used it and know what to keep, change, or drop |
| **5. Small design system** | Extract only what worked into the four layers under [`UX/design-system/`](UX/design-system/README.md): visual rules, 5–8 components, assets, and the **business rules** the screens must follow, such as limits, permissions, and wording | Light, dark, and contrast are checked |
| **6. First real feature** | [Set up the project](#use-it-in-your-own-project), then specify, design, and build one complete feature on Android and iOS, with every state | It works on real devices, and you have corrected the design system from what you learned |
| **7. Each later feature** | Specify → design the states → approve → build → review, through the [three modes](#three-modes-chosen-by-risk) | Its gates pass and you approve each screen |

**Keep the prototype separate.** Build it in its own folder or repository, with sample data and no real
accounts or secrets. It is there to learn from: rebuild what you keep through step 6 instead of copying its
code into the product. Start step 6 as soon as you need sign-in, saved user data, sync, payments, or the
second platform.

Don't treat the design system as settled before step 6. A prototype mostly shows ideal screens; long text,
empty lists, errors, the keyboard, and dark mode are what test it.

While adding features:

- **Specify before you draw.** Decide the behavior and the list of states first, so the picture never
  decides the product.
- **Reuse before creating.** Give the design tool the design system every time, and have it list
  anything new it needed.
- **Add a component when it repeats.** A one-off stays in its feature; on its second use, register it.
- **Change the system on purpose.** Fine-tuning one screen must not change shared colors or components.
  Approve a shared change separately, then update the design system and both apps together.

**Design tool.** Use any tool for steps 2–4, including Claude Design: an agent can read its screens directly
to build the prototype. From step 6 on, screens go through
[`ui-design-tool`](.agents/skills/ui-design-tool/SKILL.md), which supports OpenPencil, pen.dev, and
[Claude Design](.agents/skills/ui-design-tool/references/claude-design.md). This repo draws new screens in OpenPencil
(`UX/NotesApp.fig`); the screens already drawn in Claude Design stay in `UX/claude-design/`. With Claude Design you draft on the
canvas; the agent then copies each finished screen into `UX/claude-design/`, you approve that copy, and automatic
checks compare the design against it. This support is new: it has not yet taken a full feature through both apps.

---

## Repository layout

```text
AGENTS.md                  index for agents (CLAUDE.md imports it)
.agents/
  workflows/               fast, standard, rigorous, fix, acceptance, migration
  rules/  skills/  agents/ platform-neutral rules, procedures, and roles
  gates/                   CI, review, and release checklists
  project-rules.yml        rule ID → file registry
harness/
  scripts/                 workflow gates, hooks, and their contract tests
  templates/               spec, plan, review, and summary formats
  evals/                   behavioral evals for the agent
  tools/                   optional tool registry and guides
docs/
  product/                 capabilities, feature tracker, requirements
  changes/                 audit trail: one directory per delivered change
UX/                        design files, design tool choice, and the four-layer design system
sharedContracts/           OpenAPI contract and shared JSON test scenarios
android/   ios/            the apps (submodules), each with its platform harness
.scratch/                  per-change workspaces (not versioned)
```

---

## Optional tools

The [tool registry](harness/tools/registry.yaml) lists four tools you can set up for mobile QA,
API mocking, code search, and quality reports.

### agent-device

Install the CLI for exploratory testing on an Android emulator, iOS simulator, or connected device.
The harness requires agent-device 0.14.0 or newer. See the
[upstream prerequisites](https://github.com/callstack/agent-device/blob/main/website/docs/docs/installation.md).

```sh
npm install -g agent-device@0.21.15
agent-device --version
agent-device help dogfood
```

Start the emulator or simulator you want to test and make sure the app is installed.

### WireMock

For local API mocking, use Java 17+, the `hlens` CLI from HarnessLens, and the
[WireMock 3.13.1 standalone JAR](https://github.com/wiremock/wiremock/releases/tag/3.13.1), the
harness's tested baseline. If `hlens` is missing, install it from your HarnessLens checkout with
`uv tool install /path/to/HarnessLens`. Point the CLI to the JAR and start a session-owned server:

```sh
export HLS_WIREMOCK_JAR="/path/to/wiremock-standalone-3.13.1.jar"
hlens mock --url http://127.0.0.1:8080 --session local-qa --exclusive start
```

The server runs in the foreground. See the
[API mocking guide](.agents/skills/api-mocking/references/usage.md) for fixtures, device routing,
and cleanup.

### Graphify

Install the CLI, then set `enabled: true` under `tools.graphify` in the
[tool registry](harness/tools/registry.yaml). The harness reads the registry with Ruby's standard
YAML library.

```sh
uv tool install graphifyy
graphify --version
python3 harness/scripts/code-intelligence.py --refresh
```

See [Graphify usage](harness/tools/harness-tools.md#graphify) for scoped lookups and source
fallback.

### jscpd

Install the local duplication scanner to check Android Kotlin or iOS Swift.

```sh
npm install -g jscpd@5
jscpd --version
python3 harness/scripts/lib/duplication.py --platform android
python3 harness/scripts/lib/duplication.py --platform ios
```

See the [jscpd guide](harness/tools/harness-tools.md#jscpd) for the new-clone gate, the report
locations, and the Android-to-iOS function comparison (`--compare`).
