{
  "slice": "US-1",
  "authority": {
    "implementation_plan": ".scratch/2026-12-12-jscpd-refactor/implementation-plan.md",
    "tasks": ".scratch/2026-12-12-jscpd-refactor/tasks.md",
    "implementation_plan_sha256": "230a344d37a73c20736ec2ec8bc00a2e635df3df709b4da6b2060f4754387d7a",
    "tasks_sha256": "1f15144f15cf86f3151a6a8b3989c8146d9da633228404cf4f83f254ac760dac"
  },
  "rule_context": {
    "required": [
      "ARCH",
      "IMPL",
      "TEST",
      "SUI",
      "API",
      "OBS",
      "SEC"
    ],
    "exceptions": [],
    "not_applicable": [
      "L10N",
      "NAV",
      "ANL"
    ],
    "files": [
      "android/.agents/rules/android-architecture.md",
      ".agents/rules/implementation-rules.md",
      ".agents/rules/testing-strategy.md",
      "android/.agents/rules/testing-strategy.md",
      "android/.agents/rules/compose-rules.md",
      ".agents/rules/api-contract-rules.md",
      ".agents/rules/observability.md",
      "android/.agents/rules/observability.md",
      "android/.agents/rules/android-security.md"
    ]
  },
  "stage_context": {
    "testing": [
      ".agents/rules/testing-practices.md"
    ]
  },
  "execution_flags": {
    "affects_ui": false,
    "requires_visual_verification": false,
    "platform_validation_required": false,
    "production_journey_required": false
  },
  "status": "not_started",
  "acceptance_test_ids": [],
  "source_pointers": {
    "rule_applicability": "implementation-plan.md#rule-applicability",
    "slice": "implementation-plan.md#slices",
    "verification": "implementation-plan.md#verification-strategy",
    "tasks": "tasks.md#us-1",
    "slice_record": "summary.md#slice-us-1",
    "load_summary": "only the ## Slice US-1 section of .scratch/2026-12-12-jscpd-refactor/summary.md"
  }
}
