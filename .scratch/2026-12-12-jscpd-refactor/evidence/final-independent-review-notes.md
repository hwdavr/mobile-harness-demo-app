# Independent review commands and provenance — 2026-12-13

- Lifecycle exit 0; US-1 and US-2 passing. Acceptance traceability exits 0 (Android 23, iOS 14). Platform and visual evidence validators exit 0 on both platforms. Product docs (`--change-dir` plus `--summary`) exit 0.
- Initial attempt supplied `--evaluate` instead of `--evaluation` to the evaluation-fix contract on both platforms: exit 1, `FAIL: mode must be --evaluation or --fix`. Corrected evaluation commands exit 0; see final-independent-*-evaluation.log.
- Android and iOS `--fix` exit 1: tracker remains `To be fixed`; see final-independent-*-fix.log. No tracker transition was authorized in this review assignment.
- Android and iOS full-source rules independently exit 0; elevated logs retained. Android forced `testDebugUnitTest --rerun-tasks` exits 0. Android independent IME device method exits 0, one test. Earlier sandbox failures are retained in the pre-existing runtime-review and fix-reverify evidence.
- Initial xcresulttool inventory read failed exit 1: `You don’t have permission to save the file ... in the folder TestReport`. Elevated retry exits 0 and inventory is `final-independent-ios-test-inventory.json`.
- Independent SHA-256 audit: all 18 approved captures match. `duplication._check_exception_manifest` validates exactly four new iOS clones and the canonical report content hash `1149ede2fa2f96fad970497d1dccacb11bf15113ff6280ec2a62c3fc52145a06`, returning no error.
- The Skill invocation interface was unavailable; review skill files were read manually. Prior testing-stage Stage 4 receipts are source-current but do not carry all four generic reusable-evidence fingerprints; independent checks are identified separately.

- Independent iOS full-scheme `xcodebuild ... test -enableCodeCoverage YES`: exit 0; 127 Swift Testing cases, 162 UI XCTest cases, zero failures; complete log `final-independent-ios-test.log`. Android build/lint/coverage and iOS SwiftLint independently pass; iOS coverage check against prior current-source xcresult passes 94.02%.
