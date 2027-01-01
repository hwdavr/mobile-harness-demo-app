"""Framework tests. No model is called and no container is started."""

import json
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path
from types import SimpleNamespace

from evals.ablation import compare, conclusion, paths, read_parts, rules, without
from evals.adapters import Claude, Mock, claude_events, limit_state, turn_usage
from evals.device import judge, parse
from evals.grading import blind_patch, evaluate, gate_status, parse_review
from evals.metrics import raw_metrics
from evals.modes import mode_costs, run_modes, session_work
from evals.profiles import resolve
from evals.registry import ROOT, Invalid, Registry
from evals.reuse import measure, shared_code
from evals.review import record_verdict, review_saved
from evals.screens import differences, ui_check
from evals.standards import findings, parse as parse_standards, standards_review, statuses
from evals.runner import APPROVAL, UNATTENDED, ask, handover, make_plan, run_agent, session_prompt, task_prompt, wait_for_allowance
from evals.workspace import add_design, catalog, check_effective, history, prepare, process_file

REPO = ROOT.parent


class Scripted(Mock):
    """Mock that also records what it was asked."""

    def __init__(self, responses):
        super().__init__(responses)
        self.prompts = []

    def execute(self, **options):
        self.prompts.append(options["prompt"])
        return super().execute(**options)


class Approvals(unittest.TestCase):
    def run_with(self, responses):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "work").mkdir()
            adapter = Scripted(responses)
            result = run_agent(adapter, "task", root / "agent.jsonl", time.monotonic() + 60, None, None,
                               workspace=root / "work", home=root / "home", model="m", effort=None, profile={})
            return adapter, result

    def test_a_request_is_approved_and_counted(self):
        adapter, result = self.run_with([{"message": "Plan ready.\n**DECISION NEEDED: approve intent.md?**"},
                                         {"message": "Done."}])
        self.assertEqual(adapter.prompts, ["task", APPROVAL])
        self.assertEqual(result["decisions"], ["approve intent.md?"])
        self.assertEqual((result["usage"]["human_interventions"], result["status"]), (1, "completed"))

    def test_no_request_means_one_turn(self):
        adapter, result = self.run_with([{"message": "Done. No decision needed."}])
        self.assertEqual((len(adapter.prompts), result["usage"]["human_interventions"]), (1, 0))

    def test_endless_requests_do_not_count_as_completed(self):
        _, result = self.run_with([{"message": "DECISION NEEDED: again?"}])
        self.assertEqual(result["status"], "approval-limit")

    def test_only_the_last_line_asks(self):
        self.assertIsNone(ask("DECISION NEEDED: x?\nI chose x and finished."))
        self.assertIsNone(ask(None))


class Sessions(unittest.TestCase):
    """Planning and each slice run in their own session, as the workflow says."""

    def run_with(self, messages):
        calls = []

        class Agent:
            supports_resume = True

            def execute(self, *, prompt, session, **options):
                calls.append((prompt, session))
                usage = dict.fromkeys(("cost_usd", "human_interventions"), 1)
                return {"status": "completed", "seconds": 1, "usage": usage, "session": session or f"s{len(calls)}",
                        "message": messages[min(len(calls), len(messages)) - 1]}

        result = run_agent(Agent(), "task", Path("agent.jsonl"), time.monotonic() + 60, None, None,
                           start=lambda message: "start: " + message)
        return calls, result

    def test_an_approval_stays_in_the_session_and_a_handover_opens_a_new_one(self):
        calls, result = self.run_with(["DECISION NEEDED: plan?", "Planned.\n`NEW SESSION NEEDED: Continue x with y`",
                                       "DECISION NEEDED: screens?", "NEW SESSION NEEDED: Continue x with y", "Done."])
        self.assertEqual(calls, [("task", None), (APPROVAL, "s1"), ("start: Continue x with y", None), (APPROVAL, "s3"),
                                 ("start: Continue x with y", None)])
        self.assertEqual((result["sessions"], result["usage"]["human_interventions"], result["usage"]["cost_usd"],
                          result["status"]), (3, 2, 5, "completed"))

    def test_endless_sessions_do_not_count_as_completed(self):
        self.assertEqual(self.run_with(["NEW SESSION NEEDED: again"])[1]["status"], "session-limit")

    def test_the_workflows_own_closing_words_are_enough(self):
        closing = "Next: open a new session with `Continue search with sliced-lane-generator`."
        self.assertEqual(handover(closing), "Continue search with sliced-lane-generator")
        self.assertIsNone(handover(closing + "\nDECISION NEEDED: approve?"))
        self.assertIsNone(handover("The choice resets in a new session."))
        self.assertIsNone(handover(None))

    def test_a_new_session_gets_the_standing_facts_but_not_the_task(self):
        registry = Registry()
        task, profile = registry.tasks["android-notes-search"], registry.profiles["full"]
        prompt = session_prompt("Continue x with y", task, profile)
        self.assertTrue(prompt.startswith("Continue x with y"))
        self.assertIn(UNATTENDED, prompt)
        self.assertIn(task["environment"]["setup"][0], prompt)
        self.assertNotIn(task["requirements"][0], prompt)

    def test_work_is_listed_by_session(self):
        def used(session, name, **given):
            return json.dumps({"type": "assistant", "session_id": session,
                               "message": {"content": [{"type": "tool_use", "name": name, "input": given}]}})

        index = "bash harness/scripts/print-context-index.sh --platform android --slice "
        logs = [used("a", "Write", file_path="/w/implementation-plan.md"), used("a", "Read", file_path="/w/US-1.md"),
                used("b", "Bash", command=index + "US-1"), used("b", "Bash", command=index + "US-2")]
        with tempfile.TemporaryDirectory() as directory:
            attempt = Path(directory) / "attempt-1"
            attempt.mkdir()
            for number, line in enumerate(logs, 1):
                (attempt / ("agent.jsonl" if number == 1 else f"agent-{number}.jsonl")).write_text(line)
            self.assertEqual(session_work(Path(directory)), [["plan"], ["US-1", "US-2"]])


def stand_in(folder):
    """A private folder with stand-ins for the hidden tests, which are not in this repo."""
    for bundle, script in (("historical-android-v1", "check.py"), ("mobile-v1", "pilot.py")):
        (folder / "private" / bundle).mkdir(parents=True)
        (folder / "private" / bundle / script).write_text("raise SystemExit(1)\n")
    return folder / "private"


class HiddenTests(unittest.TestCase):
    def test_a_run_without_its_hidden_tests_is_refused_before_it_starts(self):
        settings = {"mode": "equal-target", "budget_override": {}, "harness_revision": None}
        with tempfile.TemporaryDirectory() as directory:
            private = Path(directory)
            registry = Registry(private=private)
            task = registry.tasks["android-notes-search"]
            plan = [[task], [registry.profiles["full"]], 1, 1, REPO, settings, registry]
            with self.assertRaisesRegex(Invalid, "--private"):
                make_plan(*plan)
            (private / "historical-android-v1").mkdir()
            (private / "historical-android-v1/check.py").write_text("")
            bundles = make_plan(*plan)["runs"][0]["evaluator"]["private_bundles"]
            self.assertEqual(list(bundles["behaviour"]), ["check.py"])

    def test_no_hidden_test_is_tracked_here(self):
        tracked = subprocess.run(["git", "ls-files", "evals/evaluators"], cwd=REPO, capture_output=True, text=True, check=True)
        self.assertEqual([name for name in tracked.stdout.split() if not name.endswith(".json")], [])


class ClaudeLog(unittest.TestCase):
    def parse(self, *events):
        with tempfile.TemporaryDirectory() as directory:
            log = Path(directory) / "log"
            log.write_text("noise\n" + "\n".join(map(json.dumps, events)))
            return claude_events(log)

    def test_usage_includes_every_model(self):
        model = {"inputTokens": 1, "cacheReadInputTokens": 10, "cacheCreationInputTokens": 100, "outputTokens": 5}
        call = {"type": "assistant", "message": {"id": "m1", "content": [{"type": "tool_use", "id": "t1"}]}}
        session, message, usage, status = self.parse(call, call, {
            "type": "result", "subtype": "success", "is_error": False, "session_id": "s", "result": "ok",
            "total_cost_usd": 0.5, "modelUsage": {"a": model, "b": model}})
        self.assertEqual((session, message, status), ("s", "ok", "completed"))
        self.assertEqual((usage["input_tokens"], usage["cached_tokens"], usage["output_tokens"]), (222, 20, 10))
        self.assertEqual((usage["cost_usd"], usage["tool_calls"], usage["model_requests"]), (0.5, 1, 1))

    def test_missing_result_is_an_error_with_unknown_usage(self):
        _, _, usage, status = self.parse({"type": "system", "session_id": "s"})
        self.assertEqual((status, usage["cost_usd"]), ("error", None))

    def test_budget_stop_is_reported(self):
        self.assertEqual(self.parse({"type": "result", "subtype": "error_max_budget_usd"})[3], "budget")


class UsageLimits(unittest.TestCase):
    def log(self, folder, share, resets, hit=False):
        folder.mkdir(parents=True)
        events = [{"type": "rate_limit_event", "written_at": "2027-01-01T00:00:00Z", "rate_limit_info": {
            "unifiedWindows": {"five_hour": {"utilization": share, "resetsAt": resets}}}},
            {"type": "result", "subtype": "success", "is_error": hit,
             **({"api_error": "usage_limit_reached"} if hit else {})}]
        path = folder / "agent.jsonl"
        path.write_text("\n".join(map(json.dumps, events)))
        return path

    def test_a_run_cut_off_by_the_limit_is_recognised(self):
        with tempfile.TemporaryDirectory() as directory:
            self.assertEqual(limit_state(self.log(Path(directory) / "a", 1, 500, hit=True))[1:], (1, 500, True))
            self.assertFalse(limit_state(self.log(Path(directory) / "b", 1, 500))[3])

    def waited(self, share, now):
        with tempfile.TemporaryDirectory() as directory:
            self.log(Path(directory) / "runs/r/attempt-1", share, 1000)
            clock = [now]
            wait_for_allowance(Path(directory), lambda seconds: clock.__setitem__(0, clock[0] + seconds), lambda: clock[0])
            return clock[0] - now

    def test_waits_only_when_too_little_is_left(self):
        self.assertGreaterEqual(self.waited(0.6, 900), 160)
        self.assertEqual(self.waited(0.2, 900), 0)
        self.assertEqual(self.waited(1, 2000), 0)


class SingleModel(unittest.TestCase):
    def command(self, single):
        seen = []

        def execute(argv, workspace, home, seconds, log, **options):
            seen.extend(argv)
            log.write_text("")
            return SimpleNamespace(status="completed", exit_code=0, seconds=1)

        with tempfile.TemporaryDirectory() as directory:
            Claude(SimpleNamespace(execute=execute), single).execute(
                prompt="p", workspace=None, home=None, model="m1", effort=None, seconds=1,
                log=Path(directory) / "log", profile={})
        return seen

    def test_forces_every_agent_onto_the_main_model_only_when_asked(self):
        forced = {"CLAUDE_CODE_SUBAGENT_MODEL=m1", "CLAUDE_CODE_SUBAGENT_MODEL_FORCE=1"}
        self.assertLessEqual(forced, set(self.command(True)))
        self.assertFalse(forced & set(self.command(False)))


class ResumedSessions(unittest.TestCase):
    def test_a_resumed_turn_counts_only_its_own_share(self):
        keys = ("input_tokens", "cached_tokens", "output_tokens", "cost_usd", "tool_calls")
        first, second = dict(zip(keys, (100, 80, 10, 0.25, 5))), dict(zip(keys, (300, 200, 25, 0.75, 3)))
        self.assertEqual(turn_usage(first, None), first)
        self.assertEqual(turn_usage(second, first), dict(zip(keys, (200, 120, 15, 0.5, 3))))
        unknown = {**first, "cost_usd": None}
        self.assertIsNone(turn_usage(second, unknown)["cost_usd"])


class Prompt(unittest.TestCase):
    def test_every_implementation_prompt_names_its_app(self):
        registry = Registry()
        profile = resolve(registry.profiles["native"], registry.components)
        for task in registry.tasks.values():
            app, other = ("Android", "iOS") if task["platform"] == "android" else ("iOS", "Android")
            self.assertIn(f"{app} only, in `{task['platform']}/`. Leave the {other} app unchanged.",
                          task_prompt(task, profile))


class Grading(unittest.TestCase):
    def scope(self, *changed):
        check = {"id": "scope", "metric": "scope-control", "kind": "diff", "mandatory": True,
                 "visibility": "public", "allowed": ["android/app/A.kt"], "required": ["android/app/A.kt"]}
        with tempfile.TemporaryDirectory() as directory:
            return gate_status(evaluate({}, [check], "public", None, {"changed_files": list(changed)},
                                        None, Path(directory) / "out", None))

    def test_harness_records_do_not_break_scope(self):
        self.assertEqual(self.scope("android/app/A.kt", ".scratch/x/intent.md", "docs/changes/x.md",
                                    "docs/product/requirements/notes.md"), "pass")

    def test_unrelated_app_change_still_fails(self):
        self.assertEqual(self.scope("android/app/A.kt", "android/app/B.kt"), "fail")
        self.assertEqual(self.scope(".scratch/x/intent.md"), "fail")

    def test_app_files_are_not_process_files(self):
        for path in ("android/app/src/main/A.kt", "sharedContracts/openapi.yaml", "delivery.md"):
            self.assertFalse(process_file(path), path)

    def test_delivery_time_excludes_sealed_grading(self):
        usage = dict.fromkeys(("input_tokens", "output_tokens", "cached_tokens", "cost_usd", "tool_calls",
                               "model_requests", "human_interventions", "internal_retries", "internal_repairs"))
        row = {"metric": "m", "status": "pass", "evaluator_type": "x"}
        attempt = {"agent": {"seconds": 10, "usage": usage}, "accepted": True, "candidate_seconds": 1,
                   "checks": [{**row, "visibility": "public", "seconds": 2}, {**row, "visibility": "sealed", "seconds": 500}]}
        metrics = raw_metrics([attempt, attempt], [], 1100, [], {}, "equal-target")
        self.assertEqual(metrics["delivery_seconds"], 22)


class Modes(unittest.TestCase):
    def modes(self, turns, record):
        with tempfile.TemporaryDirectory() as directory:
            attempt = Path(directory) / "attempt-1"
            attempt.mkdir()
            for index, writes in enumerate(turns, 1):
                events = [{"type": "user", "message": {"content": [{"type": "tool_result", "content": "**Mode**: rigorous"}]}}]
                events += [{"type": "assistant", "message": {"content": [{"type": "tool_use", "input": {"content": text}}]}}
                           for text in writes]
                name = "agent.jsonl" if index == 1 else f"agent-{index}.jsonl"
                (attempt / name).write_text("\n".join(map(json.dumps, events)))
            patch = "".join(f"diff --git a/{path} b/{path}\n+++ b/{path}\n" + "".join(f"+{line}\n" for line in text.splitlines())
                            for path, text in record.items())
            (Path(directory) / "candidate.diff").write_text(patch)
            return tuple(run_modes(Path(directory)).values())

    def test_modes_come_from_the_change_record(self):
        intent, plan = ".scratch/2026-01-01-a/intent.md", ".scratch/2026-01-01-a/implementation-plan.md"
        fast, standard, bug = "# A\n\n**Mode**: fast\n", "# A\n\n**Mode**: standard\n", "# A\n\n**Workflow**: bug-fixing\n"
        self.assertEqual(self.modes([[fast]], {intent: fast}), ("fast", "fast"))
        self.assertEqual(self.modes([[], [fast], [standard]], {intent: standard}), ("fast", "standard"))
        self.assertEqual(self.modes([[bug]], {plan: bug}), ("rigorous", "rigorous"))
        self.assertEqual(self.modes([[fast], [bug]], {intent: fast, plan: bug}), ("fast", "rigorous"))
        # Reading or searching for a mode is not choosing one, and other documents do not count.
        self.assertEqual(self.modes([["grep '**Mode**: fast' intent.md"]], {"docs/a.md": standard}), (None, None))


    def test_cost_is_split_where_the_mode_changes(self):
        def request(name, text, read):
            return {"type": "assistant", "message": {"id": name, "usage": {"cache_read_input_tokens": read},
                                                     "content": [{"type": "tool_use", "input": {"content": text}}]}}

        def end(total):
            return {"type": "result", "session_id": "s", "total_cost_usd": total}

        turns = [[request("a", "look", 100), request("b", "**Mode**: fast", 100), end(1.0)],
                 [request("c", "work", 300), request("d", "**Mode**: standard", 100), end(3.0)]]
        with tempfile.TemporaryDirectory() as directory:
            attempt = Path(directory) / "attempt-1"
            attempt.mkdir()
            for name, events in zip(("agent.jsonl", "agent-2.jsonl"), turns):
                (attempt / name).write_text("\n".join(map(json.dumps, events)))
            costs = mode_costs(Path(directory))
            self.assertEqual({mode: round(cost, 6) for mode, cost in costs["by_mode"].items()}, {"fast": 2.5, "standard": 0.5})
            self.assertEqual((costs["first_turn"], costs["estimated"]), (1.0, True))
            (attempt / "agent-3.jsonl").write_text(json.dumps(request("e", "cut off", 1)))
            self.assertIsNone(mode_costs(Path(directory)))


class BlindReview(unittest.TestCase):
    PATCH = "".join(f"diff --git a/{path} b/{path}\n--- /dev/null\n+++ b/{path}\n@@ -0,0 +1 @@\n{body}" for path, body in (
        ("android/app/src/test/A.kt", '+// home-tab#AC-026\n+val dir = "../.scratch/2026-01-01-a/evidence/ui"\n+val kept = 1\n'),
        (".scratch/2026-01-01-a/intent.md", "+**Mode**: fast\n"), ("docs/product/product.md", "+row\n"),
        ("ios/harness/__pycache__/a.pyc", "GIT binary patch\nliteral 9\nabc\n"),
        ("android/app/src/main/res/a.png", "GIT binary patch\nliteral 9\nabc\n")))

    def test_the_reviewer_sees_the_code_but_not_who_wrote_it(self):
        seen = blind_patch(self.PATCH)
        self.assertIn("+val kept = 1", seen)
        self.assertIn("a.png", seen)
        for trace in ("AC-026", "scratch", "harness", "intent.md", "product.md", "literal"):
            self.assertNotIn(trace, seen)

    def test_reviews_are_added_to_a_copy_and_an_incomplete_set_is_not_presented(self):
        registry = Registry()
        rubric = registry.rubrics[registry.tasks["ios-plan-saved-searches"]["rubric"]]
        metric = next(iter(rubric["metrics"]))
        answer = json.dumps({name: {"score": 80, "evidence": ["A.kt"], "reasoning": "Clear.", "confidence": "verified"}
                             for name in rubric["metrics"]})
        self.assertEqual(parse_review(f"```json\n{answer}\n```", rubric["metrics"])[metric]["score"], 80)
        with tempfile.TemporaryDirectory() as directory:
            results = Path(directory)
            responses = results / "mock.json"
            responses.write_text(json.dumps([{"files": {"android/app/src/main/a.txt": "a"}}]))
            command = [sys.executable, "-B", "-m", "evals", "--private", str(stand_in(results)), "--results", directory, "run", "--task", "ios-plan-saved-searches",
                       "--experiment", "saved", "--mock-responses", str(responses)]
            subprocess.run(command, cwd=REPO, check=True, capture_output=True)
            before = {path: path.read_bytes() for path in (results / "saved").rglob("*") if path.is_file()}
            with self.assertRaises(Invalid):
                review_saved(registry, results / "saved", results / "bad", Mock([{"message": "no"}]), "m", 2, 5, None)
            self.assertFalse((results / "bad").exists())
            review_saved(registry, results / "saved", results / "good", Mock([{"message": answer}]), "m", 2, 5, None)
            run = json.loads(next((results / "good/runs").glob("*/run.json")).read_text())
            self.assertEqual(len(run["reviews"]), 2)
            opinion = next(name for name, item in run["quality"]["metrics"].items() if item["source"] == "independent-ai")
            self.assertEqual(run["quality"]["metrics"][opinion]["score"], 80)
            self.assertIn(f"| {opinion} | 80.000 | 80, 80 |", (results / "good/report.md").read_text())
            self.assertEqual(before, {path: path.read_bytes() for path in (results / "saved").rglob("*") if path.is_file()})
            # The user's own verdict overrules passing checks and leaves the measured record alone.
            path = next((results / "good/runs").glob("*/run.json"))
            measured = {**json.loads(path.read_text()), "accepted": True}
            path.write_text(json.dumps(measured))
            for result, accepted in (("pass", True), ("withdrawn", True), ("fail", False)):
                record_verdict(results / "good", path.parent.name, result, "The icon changed.")
                row = json.loads((results / "good/report.json").read_text())["runs"][0]
                self.assertEqual((row["checks_accepted"], row["accepted"]), (True, accepted))
            self.assertIn("The icon changed.", (results / "good/report.md").read_text())
            self.assertEqual(json.loads(path.read_text()), measured)


class Screens(unittest.TestCase):
    TASK = "android-home-folder-filter"

    def test_differences_are_readable_and_a_crash_is_not_hidden(self):
        with tempfile.TemporaryDirectory() as directory:
            log = Path(directory) / "log"
            log.write_text("7 tests, not passed: ['x']\n"
                           "- opens: ['org.junit.ComparisonFailure: expected:<[]> but was:<[A is 1 dp, the design has 2 dp; B is 3 dp, the design has 4 dp]>']\n"
                           "- icons: ['java.lang.AssertionError: expected:<[ic_star]> but was:<[ic_heart]>']\n")
            self.assertEqual(differences(log), ["A is 1 dp, the design has 2 dp", "B is 3 dp, the design has 4 dp",
                                                "java.lang.AssertionError: expected:<[ic_star]> but was:<[ic_heart]>"])

    def test_saved_screens_are_pictured_beside_the_design_without_a_name(self):
        from PIL import Image
        with tempfile.TemporaryDirectory() as directory:
            results, given = Path(directory), []
            private = stand_in(results)
            registry = Registry(private=private)
            responses = results / "mock.json"
            responses.write_text(json.dumps([{"files": {"android/app/src/main/java/com/example/notesapp/New.kt": "val a = 1\n",
                "UX/home-folder-filter/mockup_folder-filter-populated.layout.json": "{}\n"}}]))
            subprocess.run([sys.executable, "-B", "-m", "evals", "--private", str(private), "--results", directory, "compare", "--task", self.TASK, "--profiles",
                            "native,full", "--experiment", "saved", "--mock-responses", str(responses)], cwd=REPO, check=True, capture_output=True)
            assets = ROOT / "assets" / self.TASK

            class Renderer:
                def execute(self, argv, workspace, home, seconds, log, **options):
                    given.append({path.name: path.read_bytes() for path in (workspace / ".benchmark-private/design").iterdir()})
                    screens = workspace / "android/app/build/benchmark-design/screens"
                    screens.mkdir(parents=True)
                    for design in assets.glob("*.png"):
                        Image.new("RGB", (780, 1688), "red").save(screens / design.name)
                    log.write_text("- opens: ['expected:<[]> but was:<[A is 1 dp, the design has 2 dp]>']\n")
                    return SimpleNamespace(status="completed", exit_code=1, seconds=1)

            saved = results / "saved"
            made = ui_check(registry, saved, Renderer())
            self.assertEqual(len(made["pictures"]), 3)
            self.assertFalse([text for text in made["pictures"] if "native" in Path(text).name or "full" in Path(text).name])
            # The grader measures against its own copy of the design, whatever the candidate did to the one it was given.
            self.assertEqual(given, [{path.name: path.read_bytes() for path in assets.iterdir()}] * 2)
            key = json.loads((saved / "ui-review/key.json").read_text())
            self.assertEqual(sorted(row["letter"] for row in key.values()), ["A", "B"])
            self.assertTrue(all(row["status"] == "fail" and row["differences"] == ["A is 1 dp, the design has 2 dp"] for row in key.values()))
            self.assertNotIn("A is 1 dp", (saved / "report.md").read_text())
            record_verdict(saved, next(iter(key)), "pass", "Looks right")
            self.assertEqual((saved / "report.md").read_text().count("A is 1 dp"), 1)
            with self.assertRaisesRegex(Invalid, "already exists"):
                ui_check(registry, saved, Renderer())


class StandardsReview(unittest.TestCase):
    PLACE = "android/app/src/main/java/com/example/notesapp/MainActivity.kt"

    def finding(self, **changes):
        return {"severity": "blocking", "kind": "defect", "rule": None, "file": self.PLACE, "line": 1,
                "finding": "It crashes.", **changes}

    def answer(self, *items, verdict="revision-required"):
        return json.dumps({"verdict": verdict, "findings": list(items)})

    def test_only_a_consistent_review_counts_and_a_made_up_place_is_marked(self):
        with tempfile.TemporaryDirectory() as directory:
            tree = Path(directory)
            (tree / "A.kt").write_text("one\n")
            places = [("A.kt", 1), ("A.kt", 2), ("../A.kt", 1), (None, None)]
            review = parse_standards(self.answer(*[self.finding(file=file, line=line) for file, line in places]), tree)
            self.assertEqual([item["place_exists"] for item in review["findings"]], [True, False, False, False])
            for bad in (self.answer(verdict="revision-required"), self.answer(self.finding(), verdict="approved"),
                        self.answer(self.finding(kind="style")), "[]"):
                with self.subTest(bad), self.assertRaises(ValueError):
                    parse_standards(bad, tree)

    def test_checks_tell_new_findings_from_moved_ones(self):
        with tempfile.TemporaryDirectory() as directory:
            tree, log = Path(directory), Path(directory) / "log"
            log.write_text("> Task :app:assembleDebug\n> Task :app:testDebugUnitTest FAILED\n> Task :app:ktlintMainSourceSetCheck UP-TO-DATE\n"
                           "> Task :app:detekt FAILED\n> Task :app:lintDebug\n/workspace/android/A.kt:7:1: Too long\nsource-rules-exit 1\n")
            before = findings(tree, log)
            self.assertEqual(statuses(log), {"build": "pass", "unit tests": "fail", "ktlint": "pass", "detekt": "fail",
                                             "android lint": "pass", "source rules": "fail"})
            log.write_text("/workspace/android/A.kt:90:1: Too long\n/workspace/android/A.kt:95:1: Too long\n")
            (tree / "log.stderr").write_text("FAIL X /tmp/rules.a1/Unsafe.kt:1 An example\nFAIL X app/src/main/AndroidManifest.xml:3 Cleartext\n")
            self.assertEqual(sorted((findings(tree, log) - before).elements()),
                             ["FAIL X app/src/main/AndroidManifest.xml Cleartext", "android/A.kt: Too long"])

    def test_every_run_gets_the_same_guide_and_no_trace_of_its_author(self):
        registry = Registry()
        with tempfile.TemporaryDirectory() as directory:
            results, seen = Path(directory), []
            responses = results / "mock.json"
            responses.write_text(json.dumps([{"files": {
                "android/app/src/main/java/com/example/notesapp/New.kt": "// home-tab#AC-026\nval dir = \".scratch/2026-01-01-a/x\"\n",
                "docs/product/requirements/new.md": "A changed document\n",
                ".scratch/2026-01-01-a/intent.md": "# Mode fast\n"}}]))
            subprocess.run([sys.executable, "-B", "-m", "evals", "--private", str(stand_in(results)), "--results", directory, "run", "--task", "android-home-folder-filter",
                            "--experiment", "saved", "--mock-responses", str(responses)], cwd=REPO, check=True, capture_output=True)
            saved = results / "saved"
            path = next((saved / "runs").glob("*/run.json"))
            run = json.loads(path.read_text())

            class Reader(Mock):
                def execute(self, **options):
                    tree = options["workspace"]
                    seen.append((options["tools"], options["prompt"], {str(p.relative_to(tree)): p for p in tree.rglob("*")},
                                 (tree / "review-input/change.diff").read_text(),
                                 (tree / "android/app/src/main/java/com/example/notesapp/New.kt").read_text()))
                    return super().execute(**options)

            review = [registry, saved, results / "done", Reader([{"message": self.answer(self.finding(kind="house-rule", rule="ARCH"))}]),
                      "m", 2, 5, None]
            with self.assertRaisesRegex(Invalid, "checks first"):
                standards_review(*review)
            checks = {path.parent.name: {"patch_sha256": run["attempts"][-1]["evidence"]["patch_sha256"], "results": {},
                                         "starting_version_results": {}, "new_findings": []}}
            (saved / "standards-checks.json").write_text(json.dumps(checks))
            before = {file: file.read_bytes() for file in saved.rglob("*") if file.is_file()}
            standards_review(*review)
            tools, prompt, files, change, code = seen[0]
            self.assertEqual(tools, "Read,Grep,Glob")
            self.assertIn("review-guide/platforms/android/.agents/skills/android-code-review/SKILL.md", files)
            self.assertFalse([name for name in files if name.startswith((".scratch", ".claude", "harness-core", "evals"))])
            self.assertIn("New.kt", change)
            # Document changes are not shown, so the reviewer must neither see that rule nor judge it.
            self.assertNotIn("docs/product/requirements/new.md", files)
            self.assertNotIn("review-guide/.agents/rules/product-documentation.md", files)
            self.assertIn("Never report\n  a missing or outdated document", prompt)
            for text in (change, code):
                for trace in ("AC-026", ".scratch", "intent.md"):
                    self.assertNotIn(trace, text)
            report = (results / "done/report.md").read_text()
            self.assertIn("| 0/2 | 0, 0 | 0, 0 | 0, 0 | 1, 1 | 0, 0 |", report)
            self.assertIn("rule ARCH", report)
            self.assertEqual(before, {file: file.read_bytes() for file in saved.rglob("*") if file.is_file()})
            # A run of an older task text is refused: it would be judged by requirements it never saw.
            path.write_text(json.dumps({**run, "task_digest": "0"}))
            with self.assertRaisesRegex(Invalid, "older version"):
                standards_review(*review[:2], results / "again", *review[3:])


class Reuse(unittest.TestCase):
    CARD = "\n".join(["fun NAME(title: String, total: Int): String {", "    val words = title.trim().split(\" \")",
                      "    val first = words.firstOrNull() ?: return \"\"", "    val rest = words.drop(1).joinToString(\"-\")",
                      "    val label = if (total > 10) \"many\" else \"few\"", "    val size = first.length + rest.length + total",
                      "    println(first + rest + label + size)", "    return listOf(first, rest, label, size).toString()", "}", ""])

    def trees(self, root, added):
        for name, text in (("base", ""), ("candidate", added)):
            folder = root / name / "android/app/src/main/java"
            folder.mkdir(parents=True)
            (folder / "A.kt").write_text("package a\n\nimport b.C\n\n" + self.CARD.replace("NAME", "card") + text)
        return root / "base", root / "candidate"

    def test_a_renamed_copy_is_counted_and_a_call_is_not(self):
        copy = self.CARD.replace("NAME", "other").replace("words", "parts").replace("title", "name")
        for added, copied in ((copy, True), ("fun other(name: String) = card(name, 1)\n", False)):
            with self.subTest(copied=copied), tempfile.TemporaryDirectory() as directory:
                base, candidate = self.trees(Path(directory), added)
                result = measure(base, candidate, "android")
                self.assertEqual(result["status"], "measured", result)
                self.assertEqual(result["app"]["repeated_lines"] >= 8, copied, result)
                self.assertEqual(result["app"]["repeated_lines"] == 0, not copied, result)
                self.assertIn("fun card(title: String, total: Int): String", shared_code(base, "android"))


class DeviceTests(unittest.TestCase):
    def log(self, *rows):
        lines = []
        for name, code in rows:
            block = f"INSTRUMENTATION_STATUS: class=A\nINSTRUMENTATION_STATUS: test={name}\nINSTRUMENTATION_STATUS_CODE: "
            lines += [block + "1"] + ([block + str(code)] if code is not None else [])
        return "\n".join(lines)

    def test_outcomes_come_from_the_runner_log(self):
        outcomes = parse(self.log(("ok", 0), ("bad", -2), ("ignored", -3), ("crashed", None)))
        self.assertEqual(outcomes, {"A#ok": "passed", "A#bad": "failed", "A#ignored": "skipped", "A#crashed": "failed"})

    def test_only_a_complete_run_without_new_failures_passes(self):
        config = {"minimum": 2, "known_failures": ["A#old"]}
        good = {"A#a": "passed", "A#b": "passed", "A#old": "failed"}
        self.assertTrue(judge(good, True, [], config)[0])
        self.assertEqual(judge(good, True, ["A#a", "A#old"], config)[1]["flaky"], ["A#a"])
        outdated = {**good, "A#c": "failed"}
        passed, details = judge(outdated, True, [], {**config, "advisory": ["A#c"]})
        self.assertTrue(passed)
        self.assertEqual(details["advisory_failed"], ["A#c"])
        for outcomes, finished in ((good, False), ({**good, "A#c": "failed"}, True), ({**good, "A#c": "skipped"}, True),
                                   ({"A#a": "passed", "A#old": "passed"}, True), ({}, True)):
            self.assertFalse(judge(outcomes, finished, [], config)[0])


class Workspaces(unittest.TestCase):
    """Exports from this repository, checked for what each profile must and must not contain."""

    @classmethod
    def setUpClass(cls):
        cls.registry = Registry()
        cls.task = cls.registry.tasks["android-search-unicode"]
        cls.temp = tempfile.TemporaryDirectory()
        cls.projects = {}
        commits = catalog(REPO, cls.task["base_commit"])
        for name in ("native", "full"):
            profile = resolve(cls.registry.profiles[name], cls.registry.components)
            project = Path(cls.temp.name) / name
            prepare(REPO, commits, project, profile)
            check_effective(project, profile, True)
            cls.projects[name] = project

    @classmethod
    def tearDownClass(cls):
        cls.temp.cleanup()

    def test_native_has_instructions_but_no_harness(self):
        native = self.projects["native"]
        for folder in (".", "android", "ios"):
            self.assertEqual((native / folder / "CLAUDE.md").read_text(), "@AGENTS.md\n")
            text = (native / folder / "AGENTS.md").read_text()
            self.assertTrue(len(text) > 100)
            self.assertNotIn("harness", text.lower())
        self.assertNotIn("harness", (native / "README.md").read_text().lower())
        for path in (".agents", ".claude", ".codex", "harness", "harness-core", ".scratch", "docs/harness",
                     "docs/changes", "docs/knowledge", "android/harness", "android/.agents"):
            self.assertFalse((native / path).exists(), path)

    def test_full_has_a_working_harness_and_no_history(self):
        full = self.projects["full"]
        for path in (".claude/settings.json", ".claude/skills/harness-router/SKILL.md", "CLAUDE.md",
                     "harness/scripts/claude_hooks.py", "android/harness/scripts"):
            self.assertTrue((full / path).exists(), path)
        self.assertEqual([p.name for p in (full / ".scratch").iterdir()], ["2000-01-01-benchmark-baseline"])

    def test_neither_profile_sees_evaluation_files_or_git_history(self):
        for project in self.projects.values():
            self.assertFalse((project / "evals").exists())
            for repo in (project, project / "android"):
                log = subprocess.check_output(["git", "-C", str(repo), "log", "--oneline"], text=True)
                self.assertEqual(len(log.splitlines()), 1)

    def test_app_source_is_identical(self):
        subprocess.run(["diff", "-r", *(str(p / "android/app") for p in self.projects.values())], check=True)

    def test_every_profile_gets_the_same_decision_rule(self):
        for name in ("native", "full"):
            self.assertIn(UNATTENDED, task_prompt(self.task, self.registry.profiles[name]))


class Profiles(unittest.TestCase):
    def test_coupled_ablation_is_rejected(self):
        registry = Registry()
        with self.assertRaises(Invalid):
            resolve(registry.profiles["full"], registry.components, disable=["repair-loop"])



class Ablation(unittest.TestCase):
    """Single skills and rules taken out of the full harness."""

    def test_only_the_named_parts_change_and_their_files_stay_in_place(self):
        registry = Registry()
        task = registry.tasks["android-editor-unfinished-word"]
        commits = catalog(REPO, task["base_commit"], harness_commit=task["harness_commit"])
        full = resolve(registry.profiles["full"], registry.components)
        arm = without(full, "sample=skill:ui-verification,skill:ux-design,rule:TEST")
        with tempfile.TemporaryDirectory() as directory:
            for name, profile in (("full", full), ("arm", arm)):
                prepare(REPO, commits, Path(directory) / name, profile, grading=True, harness_commit=task["harness_commit"])
            check_effective(Path(directory) / "arm", arm, True)
            found = subprocess.run(["diff", "-rq", "--no-dereference", "full", "arm"], cwd=directory, text=True, capture_output=True).stdout
            self.assertEqual(sorted(line.split(" ")[1].removeprefix("full/harness-core/") for line in found.splitlines()
                                    if line.startswith("Files")), [
                ".agents/rules/testing-strategy.md", ".agents/skills/ui-verification/SKILL.md", ".agents/skills/ux-design/SKILL.md",
                *(f"platforms/{name}/.agents/{path}" for name in ("android", "ios")
                  for path in ("rules/testing-strategy.md", "skills/ui-verification/SKILL.md"))])
            self.assertEqual([line for line in found.splitlines() if not line.startswith("Files")],
                             [f"Only in full/harness-core/.agents/skills/ux-design/references: {name}.md" for name in ("pro-rules", "quick-reference")])
            text = (Path(directory) / "arm/.claude/skills/ux-design/SKILL.md").read_text()
            self.assertIn("name: ux-design", text)
            self.assertIn("retired", text)

    def test_a_wrong_name_or_the_wrong_profile_is_refused(self):
        registry = Registry()
        commit = catalog(REPO, registry.tasks["android-editor-unfinished-word"]["harness_commit"])["harness-core"]
        self.assertEqual(len(rules(REPO / "harness-core", commit)["L10N"]), 3)
        for part in ("skill:nothing", "rule:NONE", "ui-verification", "skill:../rules"):
            with self.subTest(part=part), self.assertRaises(Invalid):
                paths(REPO / "harness-core", commit, part)
        for arm in ("skill:ux-design", "x=", "x=rule:TEST,rule:TEST"):
            with self.subTest(arm=arm), self.assertRaises(Invalid):
                without(registry.profiles["full"], arm)
        with self.assertRaises(Invalid):
            without(registry.profiles["native"], "x=rule:TEST")

    def test_a_part_counts_as_read_by_its_text_or_by_opening_the_skill(self):
        lines = [f"This distinct line number {n} is long enough to belong to one file only." for n in range(4)]
        parts = {"rule:A": {"lines": set(lines)}, "rule:B": {"lines": {lines[0] + " Not shown."}}, "skill:c": {"lines": {"x" * 80}}}
        events = [{"type": "user", "message": {"content": [{"type": "tool_result", "content": "\n".join(lines[:3])}]}},
                  # What the agent wrote itself is not something it read.
                  {"type": "assistant", "message": {"content": [{"type": "text", "text": lines[3]},
                                                                 {"type": "tool_use", "name": "Skill", "input": {"skill": "android:c"}}]}}]
        with tempfile.TemporaryDirectory() as directory:
            (Path(directory) / "attempt-1").mkdir()
            (Path(directory) / "attempt-1/agent.jsonl").write_text("\n".join(map(json.dumps, events)))
            self.assertEqual(read_parts(Path(directory), parts), {"rule:A": 0.75, "rule:B": 0.0, "skill:c": 1.0})

    def test_the_result_says_when_nothing_was_tested(self):
        def run(accepted, checks=(), gate=None):
            return {"accepted": accepted, "mandatory_gate": gate or ("pass" if accepted else "fail"),
                    "attempts": [{"checks": [{"id": name, "status": "fail"} for name in checks]}]}

        good, bad = run(True), run(False, ["regression"])
        used, unused = {"rule:TEST": 1}, {"rule:TEST": 0}
        self.assertEqual(conclusion([good], [good], used), "no difference seen")
        self.assertEqual(conclusion([good, good], [good, bad], used), "worse")
        self.assertEqual(conclusion([bad], [good], used), "better")
        # The same acceptance, but it now misses a check that was met before.
        self.assertEqual(conclusion([run(False, ["a"])], [run(False, ["b"])], used), "worse")
        self.assertTrue(conclusion([good], [bad], unused).startswith("not tested"))
        self.assertTrue(conclusion([good], [run(False, gate="inconclusive")], used).startswith("undecided"))
        self.assertTrue(conclusion([], [good], used).startswith("no unchanged run"))
        self.assertEqual(compare([]), [])


class ApprovedDesign(unittest.TestCase):
    def test_both_profiles_get_the_same_design_and_a_changed_file_is_refused(self):
        registry = Registry()
        task = registry.tasks["android-home-folder-filter"]
        commits = catalog(REPO, task["base_commit"], harness_commit=task["harness_commit"])
        seen = []
        with tempfile.TemporaryDirectory() as directory:
            for name in ("native", "full"):
                project = Path(directory) / name
                prepare(REPO, commits, project, resolve(registry.profiles[name], registry.components), grading=True, **history(task))
                paths = [project / "UX/NotesApp.fig", *sorted((project / "UX/home-folder-filter").iterdir())]
                seen.append({path.name: path.read_bytes() for path in paths})
            self.assertEqual(len(seen[0]), 7)
            self.assertEqual(*seen)
            design = {**task["design"], "files": {name: "0" * 64 for name in task["design"]["files"]}}
            with self.assertRaises(Invalid):
                add_design(REPO, Path(directory) / "native", {**design, "folder": "UX/other"})


class OlderVersions(unittest.TestCase):
    """Tasks that start before the current harness existed."""

    def test_old_app_with_the_current_harness_and_no_trace_of_the_fix(self):
        registry = Registry()
        tasks = [task for task in registry.tasks.values() if task.get("harness_commit")]
        self.assertTrue(tasks)
        for task in tasks:
            harness = task["harness_commit"]
            commits = catalog(REPO, task["base_commit"], None, harness)
            for name in ("native", "full"):
                with self.subTest(task=task["id"], profile=name), tempfile.TemporaryDirectory() as directory:
                    work = Path(directory) / "work"
                    profile = resolve(registry.profiles[name], registry.components)
                    prepare(REPO, commits, work, profile, **history(task))
                    check_effective(work, profile, True)
                    self.assertEqual((work / "harness").exists(), name == "full")
                    for path in task.get("remove", []):
                        self.assertFalse((work / path).exists())
                    text = (work / "docs/product/product.md").read_text()
                    self.assertNotIn("fix-home-folder-filter", text)
                    app = REPO / "android"
                    old = subprocess.check_output(["git", "-C", app, "show", commits["android"] + ":app/build.gradle.kts"])
                    added = b'    detektPlugins(project(":detekt-rules"))\n\n'
                    self.assertEqual((work / "android/app/build.gradle.kts").read_bytes().replace(added, b""), old)
                    self.assertIn("NotImplementedDeclaration", (work / "android/detekt.yml").read_text())
                    module = work / "android/harness/detekt-rules"
                    self.assertTrue((module / "build.gradle.kts").is_file())
                    self.assertEqual(module.is_symlink(), name == "full")
                    self.assertFalse((work / ".lint-rules").exists())

    def test_changed_lint_settings_or_a_harness_without_the_rules_are_refused(self):
        registry = Registry()
        task = registry.tasks["android-editor-unfinished-word"]
        profile = resolve(registry.profiles["full"], registry.components)
        before = "a3219762382f6416f954206cd083fee7fb34fed6"
        for revision, lint, problem in ((None, {**task["lint"], "sha256": "0" * 64}, "changed since"),
                                        (before, task["lint"], "has no platforms/android")):
            commits = catalog(REPO, task["base_commit"], revision, task["harness_commit"])
            with tempfile.TemporaryDirectory() as directory, self.assertRaisesRegex(Invalid, problem):
                prepare(REPO, commits, Path(directory) / "work", profile, **{**history(task), "lint": lint})


if __name__ == "__main__":
    sys.exit(unittest.main())
