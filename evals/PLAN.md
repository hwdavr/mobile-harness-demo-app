# Implementation plan

Acceptance comes from externally executed criteria, with required gates failing closed. This tool changes no app code, hooks, instruction files, or lifecycle state.

## Repository inspection

The parent pins Android, iOS, and harness-core as separate Git submodules. Common skills, workflows, rules, and tools come from harness-core. App-level links add platform skills, rule files, and gate adapters. The setup scripts `link-project.py` and `sync-agent-skills.py` wire these paths and Claude's manifests. Codex discovers repository skills and its project hooks, rules, and roles. Claude Code uses the corresponding `.claude` configuration. The launcher scripts also include Antigravity. This checkout supplies no equivalent headless Copilot adapter to reuse.

The router uses the rule registry via `resolve-rules.py`. Stage gates depend on approved workspaces, platform adapters, and receipt/state files. Claude and Codex share `claude_hooks.py` for source approval, shell approval, and stop checks. There is no separate policy service. Evaluation and repair depend on workflow and role instructions. Persistent state lives in `.scratch/`, the tracker, and stage receipts. Graphify is opt-in. `run-evals.py`, the session-log parser, and contract tests remain useful for harness behavioral verification. The existing runner shares Git history, uses the real session home, and can grade the harness's own gates.

## Hidden tests

The tests that grade each task are not in this repo, because it is public. They live in a private folder with one directory per bundle (`historical-android-v1`, `mobile-v1`). Pass it with `python3 -m evals --private <folder> ...`. Without it, `compare` stops before any model is called.

## Phase 1

Define versioned JSON contracts and build exact-commit export, private evidence capture, a mock adapter, command checks, and independent run records. Prove gate authority, timeout handling, and reporting with a synthetic Git fixture.

## Phase 2

Implement Codex JSONL collection, an isolated container executor and an external isolated-executor interface, and independent rubric sessions. Pin a pilot dataset against both real apps. Check that the same source and requirements reach native and full and that results and private inputs remain outside the generator.

## Phase 3

Add skills-only and adaptive overlays, dependency-checked ablations, skill and stage runs, repeated paired comparisons, and resumable schedules. Test both budget modes and document inseparable harness components.
