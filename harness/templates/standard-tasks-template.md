# Standard-Change Tasks Template

Optional `tasks.md` for a [`standard-change`](../../.agents/workflows/standard-change.md) too large for
one pass. The agent writes it after `intent.md` is approved; it needs no approval of its own (task
breakdown is routine). `intent.md` stays the approved contract; this file only records progress, so a
new session resumes at the first unchecked task.

Not the rigorous [`tasks-template.md`](tasks-template.md): no file paths, rule tags, slices, or
`feature_list.json`. Each task is an outcome that delivers one or more `AC-###` from `intent.md`.

`harness/scripts/check-quick-change.sh --complete` rejects a standard record whose `tasks.md` has an
unchecked task or a checked task without a commit.

Rules:

- `T###` IDs in execution order; never renumber a checked task. Unchecked tasks may be re-split,
  merged, or reordered while the scope stays the approved one.
- Every `AC-###` under the intent's Acceptance Criteria belongs to exactly one task.
- A task is checked only when its tests and the build, unit-test, and lint gates are green on each
  affected app and its work is committed; then record the short commit hash. The tree is never left
  failing between tasks.
- The completion checklist (review, parity, product docs, install) runs once, after the last task.
- A finding that changes agreed behavior or scope stops the work for the user; it never becomes a task.

---

```markdown
# Tasks — <change-id>

Approved scope: [intent.md](intent.md) · Resume at the first unchecked task.

- [x] T001 <outcome the user can observe> (AC-001, AC-002) — commit `a1b2c3d` · gates green
- [ ] T002 <outcome> (AC-003)
- [ ] T003 <outcome> (AC-004, AC-005)
```
