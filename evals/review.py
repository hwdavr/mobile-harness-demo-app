"""Blind quality review of an experiment that has already run. The saved experiment itself is never changed."""

import shutil
import tempfile
from datetime import date
from pathlib import Path

from .grading import blind_patch, review_candidate
from .metrics import complete_sum, metric_scores
from .registry import digest, load, require
from .reporting import generate
from .reuse import measure, shared_code
from .runner import rebuild_saved, save


def saved_runs(registry, folder, same_task=False):
    """Every finished run with the rubric it was planned with. A review also needs the task that the agent was given."""
    plan = load(folder / "experiment.json")
    rows = []
    for entry in plan["runs"]:
        path = folder / "runs" / entry["id"]
        require((path / "run.json").is_file(), f'{entry["id"]} has no result')
        run = load(path / "run.json")
        task = registry.tasks.get(run["task"])
        require(task is not None, f'Unknown task {run["task"]}')
        require(not same_task or digest(task) == run["task_digest"],
                f'{entry["id"]} was given an older version of its task; a review would judge it by requirements it never saw')
        rubric = registry.rubrics[run["rubric"]["id"]]
        require(digest(rubric) == run["rubric"]["digest"], f'{entry["id"]} was planned with another rubric')
        require((path / "candidate.diff").is_file() and run["attempts"], f'{entry["id"]} has no saved change')
        rows.append((entry, run, task, rubric, (path / "candidate.diff").read_text(errors="replace")))
    require(rows, "The experiment has no runs")
    return plan, rows


def measure_saved(registry, folder):
    """Repeated code in every saved run. Calls no model and changes nothing."""
    plan, rows = saved_runs(registry, folder)
    results = {}
    for entry, run, task, _, _ in rows:
        with tempfile.TemporaryDirectory(prefix="reuse-") as directory:
            trees = saved_trees(plan, entry, run, task, folder, Path(directory))
            results[entry["id"]] = measure(*trees, task["platform"])
    return results


def saved_trees(plan, entry, run, task, folder, work):
    return rebuild_saved(plan["source"], entry, task, work, folder / "runs" / entry["id"] / "candidate.diff",
                         run["attempts"][-1]["evidence"]["changed_files"])


def record_verdict(folder, run_id, result, reason):
    """Keep the user's own verdict beside the runs. The run records themselves stay as they were measured."""
    plan = load(folder / "experiment.json")
    require(run_id in {entry["id"] for entry in plan["runs"]}, f"Unknown run {run_id}")
    require(reason.strip(), "A verdict needs a reason")
    path = folder / "verdicts.json"
    verdicts = load(path) if path.is_file() else {}
    verdicts[run_id] = {"result": result, "reason": reason.strip(), "date": date.today().isoformat()}
    save(path, verdicts)
    generate([folder], folder)
    return verdicts


def outline(rows):
    return [{"run": entry["id"], "characters": len(blind_patch(patch)), "limit": 90000,
             "metrics": judged(rubric, run["attempts"][-1]["checks"])} for entry, run, _, rubric, patch in rows]


def judged(rubric, checks):
    """Metrics that depend on the reviewer. Where a test decides, the test counts and the opinion does not."""
    return [metric for metric in rubric["metrics"]
            if not any(row["metric"] == metric and row["status"] != "na" for row in checks)]


def review_saved(registry, folder, target, adapter, model, count, seconds, cost):
    require(not target.exists(), f"{target.name} already exists; choose another --output")
    plan, rows = saved_runs(registry, folder, same_task=True)
    require(all(not run["reviews"] for _, run, *_ in rows), "This experiment already has reviews")
    note = f"Quality reviewed after the runs: {count} blind reviews per run by {model}, from the saved changes of {folder.name}."
    plan["settings"]["deviations"].append(note)
    # Work in a neighbouring folder, so a crash never leaves something that looks like a finished review.
    work = Path(tempfile.mkdtemp(prefix=f".{target.name}-", dir=target.parent))
    copy = work / "experiment"
    shutil.copytree(folder, copy)
    finished = {}
    for entry, run, task, rubric, patch in rows:
        path = copy / "runs" / entry["id"]
        checks = run["attempts"][-1]["checks"]
        with tempfile.TemporaryDirectory(prefix="review-") as directory:
            base, candidate = saved_trees(plan, entry, run, task, folder, Path(directory))
            run["reuse"], shared = measure(base, candidate, task["platform"]), shared_code(base, task["platform"])
        reviews = review_candidate(task, rubric, patch, None, checks, adapter, [model] * count,
                                   path / "reviews", seconds, cost, run["reuse"], shared)
        finished[entry["id"]] = sum("metrics" in review for review in reviews)
        scores, quality, coverage = metric_scores(rubric, checks, reviews)
        run["reviews"] = reviews
        run["quality"] = {"metrics": scores, "weighted_score": quality, "scored_weight_fraction": coverage}
        run["metrics"]["independent_ai_seconds"] = sum(review["duration_seconds"] for review in reviews)
        run["metrics"]["evaluator_usage"] = {key: complete_sum(review["usage"][key] for review in reviews)
                                             for key in run["metrics"]["evaluator_usage"]}
        run["deviations"] = plan["settings"]["deviations"]
        save(path / "run.json", run)
    save(copy / "experiment.json", plan)
    # A partial set would compare averages of different sizes. Keep it for diagnosis, but do not present it.
    require(all(number == count for number in finished.values()),
            f"Some reviews did not finish ({finished}). Their logs are in {copy}")
    copy.rename(target)
    work.rmdir()
    generate([target], target)
    return finished
