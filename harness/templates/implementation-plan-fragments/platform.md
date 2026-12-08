# Implementation-plan fragment — Platform-bound change

Add this when the change crosses an Android or iOS device or platform boundary: a runtime, device,
model, locale, permission, or system service. It goes under `## Platform Capability & Environment
Contract` in `implementation-plan.md`. Keep the headings and field names exactly as written, because
`check-platform-evidence.sh` reads them through `harness/scripts/lib/slice_plan.py`.

The real-boundary test runs against the OS boundary that ships on each platform. A fake recognizer,
a fake device callback, or an intent test that runs off-device is supplementary evidence only; it
never satisfies this requirement alone. Each test's file and method are written in the owning
slice's `summary.md` `### Tests` table.

```markdown
- **Platform-bound**: Yes — <boundary>
- **Real boundary tests**: TC-US-1-PLATFORM
- **Real boundary test files**: android: app/src/androidTest/.../<Class>Test.kt; ios: NotesTakingAppiOSUITests/<Class>Tests.swift
- **Real boundary signal**: <grep -E pattern of identifiers in the real-boundary test source, e.g. MainActivity|GLOBAL_ACTION_BACK>

### Platform Capability Matrix

One block per affected platform.

- Platform: <Android | iOS>; boundary: <OS API, device, SDK, or hardware capability>
- Minimum API: <minSdk | iOS deployment target>; Target API: <targetSdk | iOS SDK>
- Single resource owner: <component that owns the device resource>

#### Runtime Matrix

List every required runtime boundary as a row.

- `Unsupported (explicit fallback)` is valid only when the fallback is implemented and tested.
- `Pending`, `Unavailable`, `Blocked`, and `Skipped` are never passing results.

| Runtime/API | Capability under test | Required behavior | Test ID | Status |
|---|---|---|---|---|
| API <minSdk> | <capability> | <supported behavior or explicit fallback> | TC-US-1-PLATFORM | Planned |
| API <targetSdk> | <capability> | <supported behavior or explicit fallback> | TC-US-1-PLATFORM | Planned |

#### Unsupported Environment Policy

- Policy: `fail_loudly`. A missing emulator, device, model, locale, permission, or service gives a
  non-zero result and marks the slice `Blocked`. It is never turned into a pass by a skip, a
  warning, or a note about missing evidence.
- Explicit fallback for an API that is genuinely unsupported: <fallback behavior and test ID>
```
