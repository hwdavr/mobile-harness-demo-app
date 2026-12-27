# Harness retrospective — no check for committed secrets or vulnerable packages (2026-12-27)

**Status**: Merged 2026-12-27 as https://github.com/hwdavr/mobile-harness-engineering/pull/9. `harness-core` is
at `147aa55`.

## Incident

The security rules and review checklists ask for no secrets and no known vulnerabilities, but no script checked
either. Two skills named `npm audit`, which does nothing for these apps. This was the second part of the security
proposal; the first is the
[release settings check](../harness-retro-2026-12-27-evidence-and-release-settings/retrospective.md).

## Classification and root cause

`WORKFLOW_GAP`: the requirement existed only as a checklist line, with no command that could prove it.

## Invariant

A secret that a push could publish, or a high, critical or unrated published vulnerability in a shipped package,
never passes unless the user accepted it. A check that cannot run does not pass.

## Harness change

The 15 files approved by the user on 2026-12-27:

- **Checks**: `check-secrets.py` (gitleaks) and `check-dependencies.py` (osv.dev), each with a contract test.
- **Package lists**: `release_dependencies` in both platform adapters.
- **When they run**: `lib/stage_gates.py` and its test. Code Quality Fix scans for secrets, and checks packages when
  a dependency file changed. `ci-checks.md` and `release-checklist.md` cover pushes and releases.
- **Instructions**: both security rules, `project-rules.yml`, and the `npm audit` lines of two skills.

Exceptions are accepted only by the user, with a reason and an expiry date, in a repository's
`security-exceptions.json`.

## Decisions

- `osv-scanner` was not used: it does not read Swift's `Package.resolved`. The script asks the same database.
- Android dependency locking was not needed: Gradle lists the resolved release packages.
- `gitleaks` gets security patches only. It was chosen over `betterleaks` because it works offline.

## Verification

- The new cases failed before the change and pass after it. They also showed that gitleaks obeys an ignore file in
  the scanned folder; the check now scans the git directory, where there is none.
- 117 of 121 contract tests pass, four of them run outside the sandbox. `android-instrumented-runner`,
  `auto-harness-generator`, `project-setup`, and `run-evals` also fail on earlier `main`; their cause was not
  investigated.
- Real repositories: the unpushed work of all four is clean. The full history has two distinct findings: one is
  instruction text, the other needs the user's check.
- Real packages: none of the 4 iOS packages has a known vulnerability. 2 of 192 Android packages have a high one,
  GHSA-xxph-c9ww-hj94 (guava) and GHSA-735f-pc8j-v9w8 (protobuf-javalite).
- No app source changed, so no app build, test, or device run.

## Remaining risk

- An Android slice that changes a Gradle file, and any release, is blocked until the findings are fixed or accepted.
- Libraries copied into source or assets are not packages and are not checked.
- osv.dev knows only published vulnerabilities; it covers Swift packages less well than Maven ones.
- The secret scan recognizes patterns. It runs on a push only when the agent or a person runs it.

## Routed elsewhere

App work: update or remove the two Android packages.
