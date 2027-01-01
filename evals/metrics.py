"""Compute raw-derived metrics while preserving missingness."""

from collections import defaultdict
from statistics import mean


def complete_sum(values):
    values = list(values)
    return sum(values) if values and all(value is not None for value in values) else None


def metric_scores(rubric, checks, reviews):
    results = {}
    for metric, spec in rubric["metrics"].items():
        applicable = [row for row in checks if row["metric"] == metric and row["status"] != "na"]
        valid = [row for row in applicable if row["status"] in {"pass", "fail"}]
        ai = [item["metrics"][metric]["score"] for item in reviews
              if metric in item.get("metrics", {}) and item["metrics"][metric]["score"] is not None]
        value = None
        source = "unavailable"
        status = "missing"
        if applicable:
            if len(valid) == len(applicable):
                value = 100 * sum(row["weight"] for row in valid if row["status"] == "pass") / sum(
                    row["weight"] for row in valid)
                source, status = "deterministic", "scored"
        elif ai:
            value, source, status = mean(ai), "independent-ai", "scored"
        elif spec.get("applicable") is False or any(
                row["metric"] == metric and row["status"] == "na" for row in checks):
            status = "na"
        results[metric] = {"score": value, "source": source, "status": status, "weight": spec["weight"]}
    available = [item for item in results.values() if item["score"] is not None]
    weight = sum(item["weight"] for item in available)
    declared = sum(item["weight"] for item in results.values() if item["status"] != "na")
    return results, (sum(item["weight"] * item["score"] for item in available) / weight if weight else None), (
        weight / declared if declared else None)


def modules(paths, rules):
    return sorted({module for pattern, module in rules.items()
                   for path in paths if path == pattern or path.startswith(pattern.rstrip("/") + "/")})


def raw_metrics(attempts, reviews, duration, changed, rules, mode):
    from .adapters import USAGE_FIELDS

    agent = [attempt["agent"] for attempt in attempts]
    checks = [row for attempt in attempts for row in attempt["checks"]]
    accepted = [attempt for attempt in attempts if attempt["accepted"]]
    regressions = [row["status"] for row in attempts[-1]["checks"]
                   if row["metric"] == "regression-prevention" and row["status"] != "na"] if attempts else []
    final = attempts[-1] if attempts else {}
    # What the user would wait for: the agent, plus the public checks whose feedback drove another attempt.
    delivery = sum(attempt["seconds"] for attempt in agent) + sum(
        row["seconds"] for attempt in attempts[:-1] for row in attempt["checks"] if row["visibility"] == "public")
    public_failed = any(attempt.get("public_gate") == "fail" for attempt in attempts[:-1])
    return {
        "total_seconds": duration,
        "delivery_seconds": delivery,
        "agent_seconds": sum(attempt["seconds"] for attempt in agent),
        "verification_seconds": sum(row["seconds"] for row in checks),
        "independent_ai_seconds": sum(review["duration_seconds"] for review in reviews),
        "generator_usage": {key: complete_sum(attempt["usage"][key] for attempt in agent) for key in USAGE_FIELDS},
        "evaluator_usage": {key: complete_sum(review["usage"][key] for review in reviews) for key in USAGE_FIELDS},
        "runner_retry_count": max(0, len(attempts) - 1),
        "runner_repair_attempts": max(0, len(attempts) - 1) if mode == "equal-target" else 0,
        "changed_files": len(changed), "changed_modules": len(modules(changed, rules)) if rules else None,
        "changed_module_names": modules(changed, rules) if rules else None,
        "build_failures": sum(row["evaluator_type"] == "build" and row["status"] == "fail" for row in checks),
        "verification_failures": sum(row["status"] == "fail" for row in checks),
        "first_pass_accepted": attempts[0]["accepted"] if attempts else False,
        "final_accepted": final.get("accepted", False),
        "regression_free_delivery": (final.get("accepted", False) and all(x == "pass" for x in regressions))
                                    if regressions and all(x in {"pass", "fail"} for x in regressions) else None,
        "self_repair_success": final.get("accepted", False) if public_failed else None,
        "seconds_to_first_accepted_candidate": accepted[0]["candidate_seconds"] if accepted else None,
    }


def summarize(runs):
    metrics = [run["metrics"] for run in runs]
    accepted = sum(row["final_accepted"] for row in metrics)
    scored = defaultdict(list)
    for run in runs:
        for key, item in run["quality"]["metrics"].items():
            if item["score"] is not None:
                scored[key].append(item["score"])
    return {
        "n": len(runs), "accepted": accepted,
        "final_acceptance_rate": accepted / len(runs),
        "first_pass_acceptance_rate": sum(row["first_pass_accepted"] for row in metrics) / len(runs),
        "regression_free_delivery": rate(row["regression_free_delivery"] for row in metrics),
        "self_repair": rate(row["self_repair_success"] for row in metrics),
        "delivery_seconds": distribution(row["delivery_seconds"] for row in metrics),
        "total_seconds": distribution(row["total_seconds"] for row in metrics),
        "human_interventions": distribution(row["generator_usage"]["human_interventions"] for row in metrics),
        "generator_cost_usd": distribution(row["generator_usage"]["cost_usd"] for row in metrics),
        "evaluator_cost_usd": distribution(row["evaluator_usage"]["cost_usd"] for row in metrics),
        "seconds_per_accepted": sum(row["delivery_seconds"] for row in metrics) / accepted if accepted else None,
        "generator_cost_per_accepted": per_accepted(metrics, "generator_usage", accepted),
        "evaluator_cost_per_accepted": per_accepted(metrics, "evaluator_usage", accepted),
        "quality_by_metric": {key: distribution(values) for key, values in sorted(scored.items())},
    }


def per_accepted(metrics, group, accepted):
    total = complete_sum(row[group]["cost_usd"] for row in metrics)
    return total / accepted if total is not None and accepted else None


def rate(values):
    available = [value for value in values if value is not None]
    return {"n": len(available), "rate": mean(available) if available else None}


def distribution(values):
    available = sorted(value for value in values if value is not None)
    if not available:
        return {"n": 0, "mean": None, "p50": None, "min": None, "max": None}
    from statistics import median, stdev
    return {"n": len(available), "mean": mean(available), "p50": median(available),
            "min": available[0], "max": available[-1],
            "sample_sd": stdev(available) if len(available) > 1 else None}
