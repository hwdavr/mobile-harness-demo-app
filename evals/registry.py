"""Versioned benchmark, evaluator and profile contracts."""

import hashlib
import json
import re
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parent
ID = re.compile(r"[a-z0-9][a-z0-9-]*\Z")
COMMIT = re.compile(r"[a-f0-9]{40}\Z")
LEVELS = {"skill", "stage", "workflow", "system"}
DEVICE_FIELDS = ("avd", "app", "tests", "package", "runner")
SIZES = {"XS", "S", "M", "L", "XL"}
CATEGORIES = {
    "bug-fixing", "feature", "ui", "api-integration", "code-reuse",
    "architecture", "refactoring", "security", "testing", "regression",
    "legacy", "ambiguous", "long-running",
}


class Invalid(ValueError):
    pass


def require(condition, message):
    if not condition:
        raise Invalid(message)


def load(path):
    with Path(path).open() as stream:
        return json.load(stream)


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True).encode()).hexdigest()


def file_digest(path):
    with Path(path).open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def safe_path(value):
    require(isinstance(value, str), "Expected a relative path")
    path = PurePosixPath(value)
    require(value and not path.is_absolute() and ".." not in path.parts
            and ".git" not in path.parts and "\\" not in value, f"Unsafe path {value!r}")
    return path


def identifier(value):
    return isinstance(value, str) and ID.fullmatch(value) is not None


def strings(value, *, nonempty=True):
    return (isinstance(value, list) and (value or not nonempty)
            and all(isinstance(x, str) and x.strip() for x in value))


def positive(value):
    return type(value) is int and value > 0


def versioned(value, kind):
    require(isinstance(value, dict) and value.get("schema_version") == 1
            and positive(value.get("version")), f"Invalid {kind} schema/version")
    require(identifier(value.get("id")), f"Invalid {kind} identifier")


def validate_budget(budget):
    require(isinstance(budget, dict) and positive(budget.get("seconds")),
            "Budget requires positive integer seconds")
    require(set(budget) <= {"seconds", "attempts", "tokens", "cost_usd"}, "Unknown budget field")
    require(positive(budget.get("attempts", 1)), "Invalid attempt limit")
    require("tokens" not in budget or positive(budget["tokens"]), "Invalid token limit")
    if "cost_usd" in budget:
        require(type(budget["cost_usd"]) in (int, float) and 0 < budget["cost_usd"] < float("inf"),
                "Invalid cost limit")


def validate_task(task):
    versioned(task, "task")
    for field in ("title", "description", "platform", "repository", "risk", "difficulty",
                  "evaluator", "rubric", "dataset", "size_rationale"):
        require(isinstance(task.get(field), str) and task[field].strip(), f"Missing task {field}")
    for field in ("repository", "evaluator", "rubric", "dataset"):
        require(identifier(task[field]), f"Invalid task {field} identifier")
    require(COMMIT.fullmatch(str(task.get("base_commit"))), "Task base_commit must be a full Git SHA")
    require(task.get("size") in SIZES and task.get("level") in LEVELS - {"system"},
            "Unknown task size or execution level")
    require(task["risk"] in {"low", "medium", "high"}, "Unknown task risk")
    require(task["difficulty"] in {"easy", "moderate", "hard"}, "Unknown task difficulty")
    require(strings(task.get("categories")) and set(task["categories"]) <= CATEGORIES,
            "Missing or unknown categories")
    for field in ("requirements", "acceptance_criteria", "capabilities"):
        require(strings(task.get(field), nonempty=field != "capabilities"), f"Invalid {field}")
    provenance = task.get("provenance")
    require(isinstance(provenance, dict)
            and provenance.get("kind") in {"synthetic", "new", "historical-bug", "completed-feature", "incident"}
            and isinstance(provenance.get("reference"), str) and provenance["reference"].strip(),
            "Invalid task provenance")
    require(task.get("harness_commit") is None or COMMIT.fullmatch(str(task["harness_commit"])),
            "Task harness_commit must be a full Git SHA")
    require(strings(task.get("remove", []), nonempty=False), "Invalid task remove list")
    for path in task.get("remove", []):
        safe_path(path)
    design = task.get("design")
    if design is not None:
        require(isinstance(design, dict) and COMMIT.fullmatch(str(design.get("commit"))) and identifier(design.get("assets"))
                and isinstance(design.get("files"), dict) and design["files"], "Invalid task design")
        for path in (design.get("source"), design.get("folder"), *design["files"]):
            safe_path(path)
    lint = task.get("lint")
    if lint is not None:
        require(isinstance(lint, dict) and set(lint) == {"patch", "sha256", "module"} and task.get("harness_commit"),
                "Invalid task lint settings")
        for path in (lint["patch"], lint["module"]):
            safe_path(path)
    environment = task.get("environment")
    require(isinstance(environment, dict) and identifier(environment.get("id"))
            and strings(environment.get("setup"), nonempty=False)
            and isinstance(environment.get("versions"), dict) and environment["versions"],
            "Invalid task environment")
    validate_budget(task.get("budget"))


def numbered_checks(checks):
    require(isinstance(checks, list) and checks, "No evaluator checks")
    ids = set()
    for check in checks:
        require(isinstance(check, dict) and identifier(check.get("id")) and check["id"] not in ids,
                "Missing or duplicate check ID")
        ids.add(check["id"])
        require(identifier(check.get("metric")), "Check has no valid metric")
        require(check.get("kind") in {"command", "diff"}, "Unknown evaluator check kind")
        require(type(check.get("mandatory")) is bool, "Check must declare mandatory status")
        require(check.get("visibility") in {"public", "sealed"}, "Missing check visibility")
        require(check.get("severity", "error") in {"info", "warning", "error", "critical"}, "Invalid check severity")
        weight = check.get("weight", 1)
        require(type(weight) in (int, float) and 0 < weight < float("inf"), "Invalid check weight")
        require(not check.get("feedback") or check["visibility"] == "public", "Sealed feedback is forbidden")
        when = check.get("when", {})
        require(isinstance(when, dict) and set(when) <= {"platform", "level", "categories", "size"}
                and all(strings(values) for values in when.values()), "Invalid check applicability")
        if check["kind"] == "command":
            require(strings(check.get("argv")) and positive(check.get("timeout")), "Invalid check command or timeout")
            safe_path(check.get("cwd", "."))
            require(check.get("parser", "exit") in {"exit", "regex", "json", "junit"}, "Unknown result parser")
            require(type(check.get("exit_code", 0)) is int, "Invalid expected exit")
            if check.get("parser") == "regex":
                require(bool(check.get("pattern")), "Regex parser requires pattern")
                re.compile(check["pattern"])
            if check.get("parser") == "junit":
                require("report" in check, "JUnit parser requires a report path")
                safe_path(check["report"])
            if "device" in check:
                device = check["device"]
                require(isinstance(device, dict) and strings([device.get(key) for key in DEVICE_FIELDS])
                        and positive(device.get("minimum"))
                        and all(strings(device.get(key, []), nonempty=False) for key in ("known_failures", "advisory"))
                        and set(device) <= {*DEVICE_FIELDS, "minimum", "known_failures", "advisory"}, "Invalid device test settings")
                require(check["visibility"] == "sealed", "Device tests are reserved for sealed checks")
                safe_path(device["app"])
                safe_path(device["tests"])
            if "bundle" in check:
                safe_path(check["bundle"])
                require(check["visibility"] == "sealed", "Bundles are reserved for sealed checks")
            if "assets" in check:
                require("bundle" in check and identifier(check["assets"]), "Design assets need a bundled check")
            if "pictures" in check:
                safe_path(check["pictures"])
        else:
            require(strings(check.get("allowed"), nonempty=False)
                    and strings(check.get("required", []), nonempty=False), "Invalid diff path patterns")
    require(any(c["mandatory"] and c["visibility"] == "sealed" for c in checks),
            "Every evaluator needs a mandatory sealed gate")


def validate_rubric(rubric):
    versioned(rubric, "rubric")
    metrics = rubric.get("metrics")
    require(isinstance(metrics, dict) and metrics, "Rubric requires metrics")
    for metric, item in metrics.items():
        require(isinstance(item, dict) and identifier(metric)
                and type(item.get("weight")) in (int, float)
                and 0 < item["weight"] < float("inf") and isinstance(item.get("guidance"), str)
                and item["guidance"].strip(), f"Invalid rubric metric {metric}")


def read_set(directory, validator):
    result = {}
    for path in sorted(directory.glob("*.json")):
        item = load(path)
        validator(item)
        require(item["id"] == path.stem and item["id"] not in result,
                f"{path.name}: file name must match its unique ID")
        result[item["id"]] = item
    return result


class Registry:
    def __init__(self, root=ROOT, private=None):
        from .profiles import resolve, validate_components, validate_profile

        self.root = root
        self.private = private
        self.components = load(root / "components.json")
        validate_components(self.components)
        self.tasks = read_set(root / "benchmarks", validate_task)
        self.profiles = read_set(root / "profiles", validate_profile)
        self.rubrics = read_set(root / "rubrics", validate_rubric)
        self.datasets = load(root / "datasets.json")
        for dataset, config in self.datasets.items():
            require(identifier(dataset) and positive(config.get("version"))
                    and config.get("split") in {"development", "validation", "held-out"},
                    f"Invalid dataset {dataset}")
        for profile in self.profiles.values():
            resolve(profile, self.components)
        if private:
            extra = read_set(private / "benchmarks", validate_task)
            extra_rubrics = read_set(private / "rubrics", validate_rubric)
            datasets = private / "datasets.json"
            if datasets.exists():
                extra_datasets = load(datasets)
                require(not self.datasets.keys() & extra_datasets.keys(), "Private dataset shadows public dataset")
                require(all(identifier(k) and positive(v.get("version")) and v.get("split") == "held-out"
                            for k, v in extra_datasets.items()), "Invalid private held-out dataset")
                self.datasets.update(extra_datasets)
            require(not self.tasks.keys() & extra.keys(), "Private task shadows public task")
            require(not self.rubrics.keys() & extra_rubrics.keys(), "Private rubric shadows public rubric")
            self.tasks.update(extra)
            self.rubrics.update(extra_rubrics)
        for task in self.tasks.values():
            require(task["rubric"] in self.rubrics, f'{task["id"]}: unknown rubric')
            require(task["dataset"] in self.datasets, f'{task["id"]}: unknown dataset')
            require(set(task["capabilities"]) <= self.components.keys(), f'{task["id"]}: unknown capability')
            checks, _ = self.checks(task)
            require(not any(c.get("public_development_fixture") for c in checks)
                    or self.datasets[task["dataset"]]["split"] == "development",
                    f'{task["id"]}: public bundled checks are for development datasets only')
            require(any(c["mandatory"] and c["visibility"] == "sealed" and applicable(c, task)
                        for c in checks), f'{task["id"]}: no applicable mandatory sealed gate')
            require(all(c["metric"] in self.rubrics[task["rubric"]]["metrics"] for c in checks),
                    f'{task["id"]}: check metric is missing from rubric')

    def checks(self, task):
        reference = task["evaluator"] + ".json"
        external = self.private / "evaluators" / reference if self.private else None
        path = external if external and external.is_file() else self.root / "evaluators" / reference
        payload = load(path)
        versioned(payload, "evaluator")
        require(payload["id"] == task["evaluator"], "Evaluator ID does not match its reference")
        numbered_checks(payload.get("checks"))
        return payload["checks"], payload["version"]


def applicable(check, task):
    for field, allowed in check.get("when", {}).items():
        if field == "categories":
            if not set(task[field]).intersection(allowed):
                return False
        elif task[field] not in allowed:
            return False
    return True
