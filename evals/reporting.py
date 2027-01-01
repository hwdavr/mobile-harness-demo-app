"""Paired labels and standalone JSON and Markdown comparisons."""

from collections import defaultdict
from itertools import combinations
from math import sqrt
from pathlib import Path
from statistics import mean, stdev

from .ablation import compare, usage
from .metrics import distribution, summarize
from .modes import RANK, mode_costs, run_modes, session_work
from .registry import digest, load
from .runner import save


def variant(run):
    return " / ".join((run["profile"]["id"], run["model"], run["effort"] or "default",
                       run["commits"].get("harness-core", "no harness")[:12], run["adapter"]))


def pair_key(run, axis):
    commits = dict(run["commits"])
    if axis == "harness-version":
        commits.pop("harness-core", None)
    return digest([
        run["task"], run["task_digest"], run["dataset_config"], run["repetition"], commits,
        run["budget"], run["environment"], run["executor"], run["evaluator"], run["rubric"], run["mode"],
        run["adapter"], run.get("session_rule"), run["effort"], run["model"] if axis != "model" else None,
        run["profile"] if axis != "profile" else None,
    ])


def paired(groups, axis):
    results = []
    for left, right in combinations(groups, 2):
        def index(name):
            result = defaultdict(list)
            for run in groups[name]:
                result[pair_key(run, axis)].append(run)
            return result

        a, b = index(left), index(right)
        pairs = [(a[key][0], b[key][0]) for key in sorted(a.keys() & b.keys())
                 if len(a[key]) == len(b[key]) == 1]
        if not pairs:
            continue

        def outcomes(extractor):
            values = []
            task_deltas = defaultdict(list)
            for x, y in pairs:
                before, after = extractor(x), extractor(y)
                if before is not None and after is not None:
                    delta = after - before
                    values.append(delta)
                    task_deltas[x["task"]].append(delta)
            task_means = [mean(samples) for samples in task_deltas.values()]
            result = distribution(values)
            result["independent_tasks"] = len(task_means)
            result["approx_95_ci"] = None
            if len(task_means) >= 10:
                center = mean(task_means)
                margin = 2.262 * stdev(task_means) / sqrt(len(task_means))
                result["approx_95_ci"] = [center - margin, center + margin]
                result["task_mean"] = center
            return result

        names = sorted({metric for x, y in pairs for row in (x, y) for metric in row["quality"]["metrics"]})
        results.append({
            "axis": axis, "baseline": left, "comparison": right, "pairs": len(pairs),
            "unpaired": len(groups[left]) + len(groups[right]) - 2 * len(pairs),
            "acceptance_delta": outcomes(lambda run: int(run["accepted"])),
            "delivery_seconds_delta": outcomes(lambda run: run["metrics"]["delivery_seconds"]),
            "generator_cost_delta": outcomes(lambda run: run["metrics"]["generator_usage"]["cost_usd"]),
            "quality_deltas": {metric: outcomes(lambda run: run["quality"]["metrics"].get(metric, {}).get("score"))
                               for metric in names},
        })
    return results


def judge(run, verdict):
    """Apply the user's own verdict. A fail overrules passing checks; a pass never hides a failed check."""
    run.update(checks_accepted=run["accepted"], verdict=verdict)
    if verdict and verdict["result"] == "fail":
        run["accepted"] = False
        run["metrics"] = {**run["metrics"], "final_accepted": False, "first_pass_accepted": False}
    return run


def by_mode(details):
    """Cost and time of the harness runs, grouped by the mode they finished in, and cost by the mode it was spent in."""
    result = {}
    for mode in RANK:
        rows = [run for run in details if run["modes"]["final"] == mode]
        spent = [run["mode_costs"]["by_mode"].get(mode, 0) for run in details if run["mode_costs"]]
        result[mode] = {"runs": len(rows), "accepted": sum(run["accepted"] for run in rows),
                        "cost_usd": distribution(run["cost_usd"] for run in rows),
                        "delivery_seconds": distribution(run["delivery_seconds"] for run in rows),
                        "approvals": distribution(run["approvals"] for run in rows), "spent_usd": sum(spent)}
    return result


def generate(directories, output):
    runs = []
    missing = []
    reads = []
    for directory in directories:
        manifest = load(directory / "experiment.json")
        verdicts = load(directory / "verdicts.json") if (directory / "verdicts.json").is_file() else {}
        screens = load(directory / "ui-review/key.json") if (directory / "ui-review/key.json").is_file() else {}
        for entry in manifest["runs"]:
            path = directory / "runs" / entry["id"] / "run.json"
            if path.is_file():
                runs.append({**judge(load(path), verdicts.get(entry["id"])), "raw_ref": str(path), "screens": screens.get(entry["id"]),
                             "evaluator_models": manifest["settings"]["evaluator_models"],
                             "evaluator_seconds": manifest["settings"]["evaluator_seconds"],
                             "execution_parallelism": manifest["settings"]["parallel"]})
            else:
                missing.append(str(path))
        if any(entry["profile"].get("without") for entry in manifest["runs"]):
            reads += usage(Path(manifest["source"]), [(run, Path(run["raw_ref"]).parent) for run in runs
                                                      if Path(run["raw_ref"]).is_relative_to(directory)])
    # Evaluation model and execution concurrency are controls, not hidden variation.
    for run in runs:
        run["executor"] = {**run["executor"], "evaluator_models": run["evaluator_models"],
                           "evaluator_seconds": run["evaluator_seconds"], "parallel": run["execution_parallelism"]}
    groups, by_platform, by_size, by_category, by_level = (defaultdict(list) for _ in range(5))
    order = {"native": 0, "skills-only": 1, "adaptive": 2, "full": 3}
    for run in sorted(runs, key=lambda row: (order.get(row["profile"]["id"], 4), variant(row))):
        label = variant(run)
        groups[label].append(run)
        by_platform[f'{label} / {run["platform"]}'].append(run)
        by_size[f'{label} / {run["size"]}'].append(run)
        by_level[f'{label} / {run["level"]}'].append(run)
        for category in run["categories"]:
            by_category[f"{label} / {category}"].append(run)

    summaries = {key: {label: summarize(rows) for label, rows in data.items()} for key, data in (
        ("configurations", groups), ("platforms", by_platform), ("sizes", by_size),
        ("categories", by_category), ("levels", by_level),
    )}
    comparisons = [item for axis in ("profile", "model", "harness-version") for item in paired(groups, axis)]
    failures = [
        {"task": run["task"], "configuration": variant(run), "gate": run["mandatory_gate"], "verdict": run["verdict"],
         "termination": run["termination"], "error": run["error"],
         "checks": [check for attempt in run["attempts"] for check in attempt["checks"]
                    if check["status"] not in {"pass", "na"}], "raw_ref": run["raw_ref"]}
        for run in runs if not run["accepted"]
    ]
    limitations = [
        "Mock runs test the measurement pipeline. They provide no evidence about model or harness effectiveness.",
        "Unfinished runs are listed separately. Timeout, unavailable, and failed runs count in completed-run denominators.",
        "Unknown usage is excluded from distributions and makes cost per accepted task unavailable.",
        "Repetitions of the same task are correlated. Approximate intervals use task-level means and require ten tasks.",
        "Ablations show marginal effects only for valid component interventions with matching controls.",
        "Approvals come from a scripted approver that accepts every proposal, so they count interruptions, not judgment.",
        "Production reliability and human time savings are outside the measurements.",
        "Simplification requires a predefined loss margin and held-out confirmation. This report makes no automatic removal decision.",
    ]
    details = [
        {"task": run["task"], "configuration": variant(run), "repetition": run["repetition"],
         "has_modes": bool(run["profile"].get("components")), "modes": run_modes(Path(run["raw_ref"]).parent),
         "mode_costs": mode_costs(Path(run["raw_ref"]).parent) if run["profile"].get("components") else None,
         "accepted": run["accepted"], "checks_accepted": run["checks_accepted"], "verdict": run["verdict"], "delivery_seconds": run["metrics"]["delivery_seconds"],
         "cost_usd": run["metrics"]["generator_usage"]["cost_usd"],
         "approvals": run["metrics"]["generator_usage"]["human_interventions"],
         "sessions": session_work(Path(run["raw_ref"]).parent),
         "review_cost_usd": run["metrics"]["evaluator_usage"]["cost_usd"], "opinions": opinions(run),
         "standards": run.get("standards_reviews", []), "standards_cost_usd": run.get("standards_cost_usd"),
         "reuse": run.get("reuse", {"status": "not measured"}), "screens": run["screens"]}
        for run in sorted(runs, key=lambda row: (row["task"], order.get(row["profile"]["id"], 4), variant(row), row["repetition"]))
    ]
    payload = {"schema_version": 1, **summaries, "runs": details, "modes": by_mode(details), "pairs": comparisons, "without": compare(reads), "failed_runs": failures,
               "missing_runs": missing, "raw_runs": [row["raw_ref"] for row in runs],
               "deviations": sorted({deviation for run in runs for deviation in run["deviations"]}),
               "limitations": limitations}
    output.mkdir(parents=True, exist_ok=True)
    save(output / "report.json", payload)
    (output / "report.md").write_text(markdown(payload))
    return payload


def opinions(run):
    """Each reviewer's score for the metrics that no test decides."""
    return {metric: [review["metrics"][metric]["score"] for review in run["reviews"] if "metrics" in review]
            for metric, item in run["quality"]["metrics"].items() if item["source"] == "independent-ai"}


def fmt(value, percent=False):
    if value is None:
        return "N/A"
    return f"{value:.1%}" if percent else f"{value:.3f}"


def standards(runs):
    """Findings of the reviews that used the harness's own review skills."""
    runs = [run for run in runs if any("verdict" in review for review in run["standards"])]
    if not runs:
        return []
    kinds = ("defect", "test-gap", "design", "house-rule")
    lines = ["", "## Reviews with your own review skills", "",
             "A reviewer that was not told who wrote the code applied the harness's Android review skills and rules. Blocking findings per "
             "review are shown by kind. House rules are listed apart: only the harness profile was shown them.", "",
             "| Task | Configuration | Repetition | Approved | " + " | ".join(f"Blocking {kind}" for kind in kinds)
             + " | Non-blocking | Review cost |", "|---|---|---:|---:|" + "---:|" * (len(kinds) + 2)]
    for run in runs:
        reviews = [review for review in run["standards"] if "verdict" in review]
        cells = [", ".join(str(sum(item["kind"] == kind and item["severity"] == "blocking" for item in review["findings"]))
                           for review in reviews) for kind in kinds]
        cells.append(", ".join(str(sum(item["severity"] != "blocking" for item in review["findings"])) for review in reviews))
        lines.append(f'| {run["task"]} | {run["configuration"]} | {run["repetition"]} | '
                     f'{sum(review["verdict"] == "approved" for review in reviews)}/{len(reviews)} | ' + " | ".join(cells)
                     + f' | {fmt(run["standards_cost_usd"])} |')
    for run in runs:
        lines += ["", f'### {run["task"]}, {run["configuration"]}, repetition {run["repetition"]}', ""]
        for number, review in enumerate(run["standards"], 1):
            for item in sorted(review.get("findings", []), key=lambda item: item["severity"] != "blocking"):
                rule = f', rule {item["rule"]}' if item["rule"] else ""
                place = "" if item["place_exists"] else " (this place does not exist)"
                lines.append(f'- Review {number}, {item["severity"]} {item["kind"]}{rule}. `{item["file"]}:{item["line"]}`{place}. '
                             + " ".join(item["finding"].split()))
    return lines


def removals(rows):
    """What taking parts out of the harness changed, task by task."""
    if not rows:
        return []
    lines = ["", "## Parts taken out of the harness", "",
             "Each line compares runs without the parts against the unchanged harness on the same task. \"No difference seen\" is "
             "not proof that a part is useless: a few runs only show large effects, and these tasks do not need every part. "
             "A part that the unchanged harness did not read was not tested.", "",
             "| Version | Task | Result | Accepted before | Accepted without | Mean cost before | Without | "
             "Mean seconds before | Without | Mean approvals before | Without | Blocking findings per review before | Without |",
             "|---|---|---|---:|---:|" + "---:|" * 8]
    for row in rows:
        before, after = row["before"], row["after"]
        cells = [fmt(mean(side[key])) if side[key] else "N/A"
                 for key in ("cost_usd", "delivery_seconds", "approvals", "blocking") for side in (before, after)]
        lines.append(f'| {row["profile"]} | {row["task"]} | {row["result"]} | {before["accepted"]}/{before["runs"]} | '
                     f'{after["accepted"]}/{after["runs"]} | ' + " | ".join(cells) + " |")
    lines.append("")
    for row in rows:
        read = ", ".join(f'{part} read in {count}/{row["before"]["runs"]}' for part, count in row["parts"].items())
        lines.append(f'- {row["profile"]}, {row["task"]}. Unchanged harness: {read}. Failed checks before: '
                     f'{", ".join(row["before"]["failed_checks"]) or "none"}; without: {", ".join(row["after"]["failed_checks"]) or "none"}.')
    return lines


def markdown(report):
    lines = ["# Independent evaluation report", "", "## Outcomes and execution", "",
             "| Configuration | Runs | Accepted | First pass | Median delivery seconds | Delivery seconds per accepted | Generator cost per accepted | Mean approvals |",
             "|---|---:|---:|---:|---:|---:|---:|---:|"]
    for name, summary in report["configurations"].items():
        lines.append(f'| {name} | {summary["n"]} | {fmt(summary["final_acceptance_rate"], True)} | '
                     f'{fmt(summary["first_pass_acceptance_rate"], True)} | {fmt(summary["delivery_seconds"]["p50"])} | '
                     f'{fmt(summary["seconds_per_accepted"])} | {fmt(summary["generator_cost_per_accepted"])} | '
                     f'{fmt(summary["human_interventions"]["mean"])} |')
    lines += ["", "## Runs and harness modes", "",
              "| Task | Configuration | Repetition | Starting mode | Final mode | Checks | Your verdict | Accepted | Delivery seconds | Generator cost | Approvals | Sessions |",
              "|---|---|---:|---|---|---|---|---|---:|---:|---:|---:|"]
    for run in report["runs"]:
        start, final = (run["modes"][key] or ("not recorded" if run["has_modes"] else "none") for key in ("start", "final"))
        lines.append(f'| {run["task"]} | {run["configuration"]} | {run["repetition"]} | {start} | {final} | '
                     f'{"pass" if run["checks_accepted"] else "fail"} | {run["verdict"]["result"] if run["verdict"] else "not given"} | '
                     f'{"yes" if run["accepted"] else "no"} | {fmt(run["delivery_seconds"])} | {fmt(run["cost_usd"])} | '
                     f'{fmt(run["approvals"])} | {len(run["sessions"])} |')
    mixed = [(run, work) for run in report["runs"] for work in run["sessions"] if len(work) > 1]
    if mixed:
        lines += ["", "**Not the real workflow.** These runs did work in one session that the harness gives to separate sessions:", ""]
        lines += [f'- {run["task"]}, {run["configuration"]}, repetition {run["repetition"]}: {", ".join(work)}.'
                  for run, work in mixed]
    lines += removals(report["without"])
    if any(run["verdict"] for run in report["runs"]):
        lines += ["", "## Your verdicts", ""]
        lines += [f'- {run["task"]}, {run["configuration"]}, repetition {run["repetition"]}. '
                  f'{run["verdict"]["result"]} ({run["verdict"]["date"]}). {run["verdict"]["reason"]}'
                  for run in report["runs"] if run["verdict"]]
    if any(run["screens"] for run in report["runs"]):
        lines += ["", "## Screens against the approved design", "",
                  "Places come from the design's layout files, within 4 dp for a position and 5% for a size. Your verdict decides on looks. "
                  "A version is named here only after you judged it.", ""]
        for run in report["runs"]:
            if run["screens"]:
                name = f'- {run["task"]}, {run["configuration"]}, repetition {run["repetition"]}. '
                lines.append(name + (f'Version {run["screens"]["letter"]}, {run["screens"]["status"]}. '
                                     + "; ".join(run["screens"]["differences"]) if run["verdict"] else "Waiting for your verdict."))
    if any(run["has_modes"] for run in report["runs"]):
        lines += ["", "## Cost by harness mode", "",
                  "| Final mode | Runs | Accepted | Mean cost | Mean delivery seconds | Mean approvals |", "|---|---:|---:|---:|---:|---:|"]
        for mode, row in report["modes"].items():
            values = [fmt(row[key]["mean"]) for key in ("cost_usd", "delivery_seconds", "approvals")] if row["runs"] else ["not run"] * 3
            lines.append(f'| {mode} | {row["runs"]} | {row["accepted"]} | ' + " | ".join(values) + " |")
        lines += ["", "Where the money of each run went. \"First turn\" is everything before the first approval or the end of the "
                  "run. A run that changed mode partway is split by an estimate from its token use; its total is exact.", "",
                  "| Task | Repetition | " + " | ".join(RANK) + " | Total | First turn | Split |",
                  "|---|---:|" + "---:|" * (len(RANK) + 2) + "---|"]
        for run in report["runs"]:
            if run["mode_costs"]:
                cost = run["mode_costs"]
                lines.append(f'| {run["task"]} | {run["repetition"]} | '
                             + " | ".join(fmt(cost["by_mode"][mode]) if mode in cost["by_mode"] else "-" for mode in RANK)
                             + f' | {fmt(run["cost_usd"])} | {fmt(cost["first_turn"])} | {"estimated" if cost["estimated"] else "exact"} |')
        # The harness picks the mode by difficulty, so modes ran on different tasks.
        lines += ["", "The harness chooses a mode by the difficulty of the task, so these rows compare different tasks, not the modes alone."]
    for section in ("platforms", "sizes", "categories", "levels"):
        lines += ["", f"## By {section}", ""]
        for name, summary in report[section].items():
            lines.append(f'- {name}. {summary["accepted"]}/{summary["n"]} accepted, '
                         f'median {fmt(summary["delivery_seconds"]["p50"])} seconds.')
    lines += ["", "## Quality by metric", ""]
    for name, summary in report["configurations"].items():
        lines.append(f"- **{name}**")
        lines.append(f'  - Regression-free delivery {fmt(summary["regression_free_delivery"]["rate"], True)} '
                     f'(n={summary["regression_free_delivery"]["n"]}). Self-repair '
                     f'{fmt(summary["self_repair"]["rate"], True)} (n={summary["self_repair"]["n"]}).')
        for metric, score in summary["quality_by_metric"].items():
            lines.append(f'  - {metric} {fmt(score["mean"])} (n={score["n"]}, SD {fmt(score["sample_sd"])}).')
    if any(run["reuse"]["status"] in {"measured", "unavailable"} for run in report["runs"]):
        lines += ["", "## Repeated code", "",
                  "Added lines that repeat other code, also with other names or small edits. Repeated test setup is common and "
                  "matters less than repeated app code.", "",
                  "| Task | Configuration | Repetition | App lines added | Repeated | Test lines added | Repeated |",
                  "|---|---|---:|---:|---:|---:|---:|"]
        for run in report["runs"]:
            cells = [run["reuse"][part][key] if run["reuse"]["status"] == "measured" else run["reuse"]["status"]
                     for part in ("app", "tests") for key in ("added_lines", "repeated_lines")]
            lines.append(f'| {run["task"]} | {run["configuration"]} | {run["repetition"]} | ' + " | ".join(map(str, cells)) + " |")
        for run in report["runs"]:
            for part in ("app", "tests"):
                for place in run["reuse"].get(part, {}).get("places", []):
                    lines.append(f'- {run["task"]}, {run["configuration"]}, repetition {run["repetition"]}, {part}. {place}.')
    if any(run["opinions"] for run in report["runs"]):
        lines += ["", "## Blind reviews", "",
                  "Scores from 0 to 100 by a model that was not told which profile wrote the code. The spread shows how much "
                  "the reviews of the same code disagree; a difference between profiles smaller than that means little.", "",
                  "| Task | Configuration | Repetition | Metric | Mean | Each review |", "|---|---|---:|---|---:|---|"]
        for run in report["runs"]:
            for metric, scores in run["opinions"].items():
                known = [score for score in scores if score is not None]
                lines.append(f'| {run["task"]} | {run["configuration"]} | {run["repetition"]} | {metric} | '
                             f'{fmt(mean(known))} | {", ".join("N/A" if x is None else f"{x:g}" for x in scores)} |')
    lines += standards(report["runs"])
    lines += ["", "## Paired differences", ""]
    for pair in report["pairs"]:
        lines.append(f'- {pair["comparison"]} compared with {pair["baseline"]} '
                     f'({pair["axis"]}, {pair["pairs"]} pairs, {pair["unpaired"]} unpaired). '
                     f'Acceptance {fmt(pair["acceptance_delta"]["mean"], True)}, '
                     f'time {fmt(pair["delivery_seconds_delta"]["mean"])} seconds, '
                     f'generator cost {fmt(pair["generator_cost_delta"]["mean"])} USD.')
        interval = pair["acceptance_delta"]["approx_95_ci"]
        if interval:
            lines.append(f'  - Approximate task-level acceptance interval {fmt(interval[0], True)} to {fmt(interval[1], True)}.')
    lines += ["", "## Failed and unfinished runs", ""]
    for row in report["failed_runs"]:
        detail = ", ".join(f'{c["id"]} ({c["status"]})' for c in row["checks"])
        failed = (row["verdict"] or {}).get("result") == "fail"
        verdict = f' Your verdict: fail. {row["verdict"]["reason"]}' if failed else ""
        lines.append(f'- {row["task"]}, {row["configuration"]}. Gate {row["gate"]}, termination {row["termination"]}. '
                     f'{row["error"] or detail or ("" if verdict else "See the raw record.")}{verdict} [Raw run]({Path(row["raw_ref"]).as_uri()})')
    lines.extend(f"- Missing run record at `{path}`." for path in report["missing_runs"])
    lines += ["", "## Raw evidence and limitations", "", "- [Structured report and raw run references](report.json)"]
    lines.extend(f"- {line}" for line in report["limitations"])
    lines.extend(f"- Recorded deviation. {line}" for line in report["deviations"])
    return "\n".join(lines) + "\n"
