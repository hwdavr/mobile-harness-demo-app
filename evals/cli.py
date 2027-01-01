"""Command-line entry point for independent benchmark experiments."""

import argparse
import json
import os
import sys
from pathlib import Path

from .ablation import paths, usage, without
from .adapters import ADAPTERS, Executor, Mock
from .profiles import resolve
from .registry import ROOT, Invalid, Registry, file_digest, identifier, load, require, validate_budget
from .reporting import generate
from .review import measure_saved, outline, record_verdict, review_saved, saved_runs
from .runner import make_plan, run_plan
from .screens import ui_check
from .standards import run_checks, standards_review
from .workspace import catalog, git


def parser():
    command = argparse.ArgumentParser(prog="python3 -m evals")
    command.add_argument("--private", type=Path, help="operator-controlled dataset and sealed evaluator artifacts")
    command.add_argument("--results", type=Path, default=ROOT / "results")
    sub = command.add_subparsers(dest="command", required=True)
    for name in ("validate", "list-tasks", "list-profiles"):
        sub.add_parser(name)
    report = sub.add_parser("report")
    report.add_argument("--experiment", action="append", required=True)
    read = sub.add_parser("usage", help="show which skills and rules finished runs read; calls no model")
    read.add_argument("--experiment", action="append", required=True)
    reuse = sub.add_parser("reuse", help="count repeated code in a finished experiment; calls no model")
    reuse.add_argument("--experiment", required=True)
    verdict = sub.add_parser("verdict", help="record your own verdict on a finished run")
    verdict.add_argument("--experiment", required=True)
    verdict.add_argument("--run-id", required=True)
    verdict.add_argument("--result", choices=("pass", "fail", "withdrawn"), required=True,
                         help="withdrawn takes back an earlier verdict and keeps the reason")
    verdict.add_argument("--reason", required=True)
    checks = sub.add_parser("checks", help="build, test and lint each saved change for the standards review; calls no model")
    checks.add_argument("--experiment", required=True)
    checks.add_argument("--container", required=True)
    screens = sub.add_parser("ui", help="measure saved screens against the design and picture them side by side; calls no model")
    screens.add_argument("--experiment", required=True)
    screens.add_argument("--container", required=True)
    for name, about, adapters, seconds in (
            ("review", "blind quality review of a finished experiment, saved as a copy", tuple(ADAPTERS), 600),
            ("standards", "blind review with the harness's own review skills and rules, saved as a copy", ("claude",), 1800)):
        review = sub.add_parser(name, help=about)
        review.add_argument("--experiment", required=True)
        review.add_argument("--output", help="name of the reviewed copy; default <experiment>-reviewed or -standards")
        review.add_argument("--adapter", choices=adapters, default="claude")
        review.add_argument("--model")
        review.add_argument("--reviews", type=int, default=3, help="independent reviews of each run")
        review.add_argument("--seconds", type=int, default=seconds, help="time limit of one review")
        review.add_argument("--cost-usd", type=float, help="cost limit of one review")
        review.add_argument("--container")
        review.add_argument("--dry-run", action="store_true")
        review.add_argument("--yes", action="store_true", help="execute live model requests")
    inspect = sub.add_parser("inspect")
    inspect.add_argument("--experiment", required=True)
    inspect.add_argument("--run-id", required=True)
    for name in ("run", "compare", "suite", "ablate"):
        run = sub.add_parser(name)
        run.add_argument("--task", required=name in {"run", "compare"})
        run.add_argument("--dataset", default="pilot" if name in {"suite", "ablate"} else None)
        run.add_argument("--profile" if name == "run" else "--profiles", default={
            "run": "native", "compare": "native,full", "suite": "native,full",
            "ablate": None,
        }[name], dest="profiles")
        run.add_argument("--level", choices=("skill", "stage", "workflow"))
        run.add_argument("--source", type=Path, default=ROOT.parent)
        run.add_argument("--adapter", choices=("mock", *ADAPTERS), default="mock")
        run.add_argument("--evaluator-adapter", choices=tuple(ADAPTERS), default="claude")
        run.add_argument("--mock-responses", type=Path)
        run.add_argument("--model")
        run.add_argument("--effort")
        run.add_argument("--single-model", action="store_true",
                         help="run every agent on --model, also those the harness gives another model")
        run.add_argument("--evaluator-model", action="append", default=[])
        run.add_argument("--evaluator-seconds", type=int, default=300)
        run.add_argument("--container")
        run.add_argument("--launcher", type=Path)
        run.add_argument("--mode", choices=("equal-budget", "equal-target"), default="equal-budget")
        run.add_argument("--seconds", type=int)
        run.add_argument("--attempts", type=int)
        run.add_argument("--tokens", type=int)
        run.add_argument("--cost-usd", type=float)
        run.add_argument("--parallel", type=int, default=1)
        run.add_argument("--repetitions", type=int, default=1)
        run.add_argument("--seed", type=int, default=0)
        run.add_argument("--experiment", default="experiment-001")
        run.add_argument("--harness-revision")
        run.add_argument("--deviation", action="append", default=[])
        run.add_argument("--dry-run", action="store_true")
        run.add_argument("--resume", action="store_true")
        run.add_argument("--yes", action="store_true", help="execute live model requests")
        if name == "ablate":
            what = run.add_mutually_exclusive_group(required=True)
            what.add_argument("--component")
            what.add_argument("--without", action="append", metavar="LABEL=skill:NAME,rule:ID",
                              help="compare the full harness with one that lacks these parts; repeat for more versions")
            run.add_argument("--direction", choices=("remove", "add"), default="remove")
    return command


def folder_for(root, name):
    require(identifier(name), f"Invalid experiment ID {name!r}")
    return root / name


def main(argv=None):
    args = parser().parse_args(argv)
    try:
        results = args.results.resolve()
        if args.command == "inspect":
            require(identifier(args.run_id), "Invalid run ID")
            path = folder_for(results, args.experiment) / "runs" / args.run_id / "run.json"
            print(json.dumps(load(path), indent=2))
            return 0
        if args.command == "report":
            directories = [folder_for(results, name) for name in args.experiment]
            output = directories[0] if len(directories) == 1 else results / "combined"
            report = generate(directories, output)
            print(json.dumps({"json": str(output / "report.json"), "markdown": str(output / "report.md"),
                              "missing_runs": len(report["missing_runs"])}))
            return 0
        if args.command == "usage":
            return show_usage([folder_for(results, name) for name in args.experiment])
        if args.command == "verdict":
            print(json.dumps(record_verdict(folder_for(results, args.experiment), args.run_id, args.result, args.reason), indent=2))
            return 0
        registry = Registry(private=args.private.resolve() if args.private else None)
        if args.command in {"validate", "list-tasks", "list-profiles"}:
            output = {
                "validate": {"tasks": len(registry.tasks), "profiles": len(registry.profiles), "datasets": registry.datasets},
                "list-tasks": list(registry.tasks.values()), "list-profiles": list(registry.profiles.values()),
            }[args.command]
            print(json.dumps(output, indent=2))
            return 0
        if args.command == "reuse":
            print(json.dumps(measure_saved(registry, folder_for(results, args.experiment)), indent=2))
            return 0
        if args.command == "checks":
            found = run_checks(registry, folder_for(results, args.experiment), Executor(image=args.container))
            print(json.dumps(found, indent=2))
            return 0
        if args.command == "ui":
            print(json.dumps(ui_check(registry, folder_for(results, args.experiment), Executor(image=args.container)), indent=2))
            return 0
        if args.command in {"review", "standards"}:
            return review_command(args, registry, results)
        return run(args, registry, results)
    except (Invalid, KeyError, TypeError, ValueError, OSError) as exc:
        print(f"evals: {exc}", file=sys.stderr)
        return 2


def review_command(args, registry, results):
    require(args.reviews > 0 and args.seconds > 0 and (args.cost_usd is None or args.cost_usd > 0),
            "Reviews, seconds and cost must be positive")
    folder = folder_for(results, args.experiment)
    target = folder_for(results, args.output or args.experiment + ("-reviewed" if args.command == "review" else "-standards"))
    if args.dry_run:
        rows = saved_runs(registry, folder, same_task=True)[1]
        print(json.dumps({"output": str(target), "reviews_per_run": args.reviews, "runs": outline(rows)
                          if args.command == "review" else [entry["id"] for entry, *_ in rows]}, indent=2))
        return 0
    require(args.container, "A review requires --container")
    require(args.model, "Pin a reviewer model with --model")
    require(args.yes, "A review requires --yes to spend model usage")
    adapter = ADAPTERS[args.adapter](Executor(image=args.container))
    require(args.cost_usd is None or "cost_usd" in adapter.hard_budget_fields,
            f"{adapter.name} cannot enforce the requested hard cost cap")
    keys = {"claude": ("CLAUDE_CODE_OAUTH_TOKEN", "ANTHROPIC_API_KEY"), "codex": ("OPENAI_API_KEY",)}[args.adapter]
    require(any(os.environ.get(key) for key in keys), f"Set {' or '.join(keys)} in this terminal first")
    execute = review_saved if args.command == "review" else standards_review
    finished = execute(registry, folder, target, adapter, args.model, args.reviews, args.seconds, args.cost_usd)
    print(json.dumps({"experiment": str(target), "reviews": finished, "report": str(target / "report.md")}))
    return 0


def profile_names(args):
    return (args.profiles or ("full" if args.without else "adaptive")).split(",")


def show_usage(folders):
    rows = [row for folder in folders for row in usage(Path(load(folder / "experiment.json")["source"]),
                                                       [(load(path), path.parent) for path in sorted(folder.glob("runs/*/run.json"))])]
    require(rows, "No finished run used the full harness")
    parts = {part: words for row in rows for part, words in row["words"].items()}
    counts = {part: sum(row["read"].get(part, 0) >= 0.5 for row in rows) for part in parts}
    print(f"{len(rows)} runs of the full harness. A part counts as read when at least half of its text appeared in the run.\n")
    for part in sorted(parts, key=lambda part: (-counts[part], part)):
        most = max(row["read"].get(part, 0) for row in rows)
        print(f"{counts[part]}/{len(rows)}  {parts[part]:>5} words  {part}" + (f"  (at most {most:.0%} read)" if 0 < most < 0.5 else ""))
    return 0


def run(args, registry, results):
    require(args.parallel > 0 and args.repetitions > 0 and args.evaluator_seconds > 0,
            "Parallelism, repetitions, and reviewer timeout must be positive")
    require(not (args.task and args.level and registry.tasks[args.task]["level"] != args.level),
            "Task does not have the requested level")
    tasks = [registry.tasks[args.task]] if args.task else [
        task for task in registry.tasks.values() if task["dataset"] == args.dataset
        and (not args.level or task["level"] == args.level)]
    require(tasks, "No tasks selected")
    profiles = [resolve(registry.profiles[name], registry.components) for name in profile_names(args)]
    require(len({p["id"] for p in profiles}) == len(profiles), "Duplicate profile")
    if args.command == "ablate":
        require(len(profiles) == 1, "An ablation needs one reference profile")
        profile = profiles[0]
    if args.command == "ablate" and args.without:
        profiles += [without(profile, arm) for arm in args.without]
        require(len({p["id"] for p in profiles}) == len(profiles), "Two versions have the same label")
    elif args.command == "ablate":
        direction = args.direction
        require((args.component in profile["components"]) == (direction == "remove"),
                "Component is already in the requested state")
        altered = resolve(profile, registry.components,
                          enable=[args.component] if direction == "add" else [],
                          disable=[args.component] if direction == "remove" else [])
        altered["id"] = f'{profile["id"]}-{direction}-{args.component}'
        profiles.append(altered)
    executor = Executor(image=args.container, launcher=args.launcher.resolve() if args.launcher else None)
    live = args.adapter != "mock" or args.evaluator_model
    if live:
        require(args.container or args.launcher or args.dry_run, "Live execution requires an isolated executor")
        require(args.model or args.adapter == "mock", "Pin a generator model with --model")
        require(args.yes or args.dry_run, "Live execution requires --yes to spend model usage")
    source = args.source.resolve()
    for task in tasks:
        require(task["repository"] == "mobile-harness" or args.source != ROOT.parent,
                "Select the declared repository via --source")
        if task["platform"] == "ios":
            require(not args.container or args.dry_run, "iOS tasks require a macOS isolated launcher")
    if args.launcher:
        require(args.launcher.is_file(), "Launcher is missing")
    mock = load(args.mock_responses) if args.mock_responses else None
    require(mock is None or args.adapter == "mock" and isinstance(mock, list) and mock
            and all(isinstance(response, dict) for response in mock), "Invalid mock responses")
    adapter = Mock(mock) if args.adapter == "mock" else ADAPTERS[args.adapter](executor)
    if args.single_model:
        require(args.adapter == "claude", "--single-model needs the claude adapter")
        adapter.single_model = True
    budget_override = {key: value for key, value in {
        "seconds": args.seconds, "attempts": args.attempts, "tokens": args.tokens, "cost_usd": args.cost_usd,
    }.items() if value is not None}
    for task in tasks:
        budget = {**task["budget"], **budget_override}
        validate_budget(budget)
        require(set(budget) - {"attempts"} <= adapter.hard_budget_fields,
                f"{adapter.name} cannot enforce the requested hard token or cost cap")
    if args.harness_revision or any("policy-engine" in profile["components"] for profile in profiles):
        # Check a content pin before enabling repository hooks. A caller selecting a different
        # revision is responsible for the review of that revision.
        require(not live or args.dry_run or args.harness_revision or all(
            git(source, "rev-parse", "HEAD").decode().strip() == task.get("harness_commit", task["base_commit"])
            for task in tasks),
            "Pin the reviewed harness revision explicitly when running historical repository hooks")
    executor_identity = executor.identity()
    if args.launcher:
        executor_identity["launcher_sha256"] = file_digest(args.launcher)
    settings = {
        "adapter": args.adapter, "model": args.model or "mock-v1", "effort": args.effort,
        "mode": args.mode, "budget_override": budget_override, "evaluator_models": args.evaluator_model,
        "evaluator_adapter": args.evaluator_adapter,
        "evaluator_seconds": args.evaluator_seconds, "harness_revision": args.harness_revision,
        "executor": executor_identity, "parallel": args.parallel,
        "mock_fingerprint": file_digest(args.mock_responses) if args.mock_responses else None,
        "deviations": ["Generator sampling seed and backend model snapshot are not observable.",
                       "Tool and dependency versions are declared by the image/launcher contract and task environment.",
                       *([f"Every agent ran on {args.model}, also those the harness gives another model."]
                         if args.single_model else []),
                       *args.deviation],
    }
    for commit in {catalog(source, task["base_commit"], args.harness_revision, task.get("harness_commit")).get("harness-core")
                   for task in tasks}:
        for part in {part for profile in profiles for part in profile.get("without", [])}:
            paths(source / "harness-core", commit, part)
    plan = make_plan(tasks, profiles, args.repetitions, args.seed, source, settings, registry)
    if args.dry_run:
        print(json.dumps(plan, indent=2))
        return 0
    output = folder_for(results, args.experiment)
    rows = run_plan(plan, registry, output, executor, adapter, args.parallel, args.resume)
    generate([output], output)
    print(json.dumps({"experiment": str(output), "runs": len(rows),
                      "accepted": sum(row["accepted"] for row in rows), "report": str(output / "report.md")}))
    return 0
