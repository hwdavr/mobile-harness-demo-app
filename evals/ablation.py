"""Take single skills or rules out of the full harness, and see which of them a run really read."""

import json
import re

from .modes import logs
from .registry import ID, require
from .workspace import git

PLATFORMS = ("android", "ios")
PART = re.compile(r"(skill|rule):([A-Za-z0-9-]+)")
# A line this long is specific to its file, so finding it in a log means that the file was read.
DISTINCT = 60


def paths(harness, commit, part):
    """Files of one skill or rule in harness-core. A name shared by the common and platform parts means all of them."""
    match = PART.fullmatch(part)
    require(match, f"Expected skill:<name> or rule:<ID>, got {part!r}")
    kind, name = match.groups()
    files = git(harness, "ls-tree", "-r", "--name-only", commit).decode().splitlines()
    if kind == "skill":
        roots = [f"{root}.agents/skills/{name}/" for root in ("", *(f"platforms/{p}/" for p in PLATFORMS))]
        found = [path for path in files if path.startswith(tuple(roots))]
    else:
        found = rules(harness, commit).get(name, [])
        require(set(found) <= set(files), f"The registry names a missing file for {part}")
    require(found, f"{part} does not exist in harness revision {commit[:7]}")
    return found


def rules(harness, commit):
    """Rule ID to files, from the harness's own registry."""
    text = git(harness, "show", f"{commit}:.agents/project-rules.yml").decode()
    body = re.search(r"(?ms)^rules:\n(.*?)(?=^\S|\Z)", text)
    require(body, "The rule registry has no rules")
    result = {}
    for block in re.split(r"(?m)^(?=  \S+:[ \t]*$)", body[1]):
        name = re.match(r"  (\S+):", block)
        if name:
            result[name[1]] = [("" if scope == "common" else f"platforms/{scope}/") + f".agents/rules/{file}"
                               for scope, file in re.findall(r"(?m)^    (common|android|ios): (\S+\.md)[ \t]*$", block)]
    return result


def parse_arm(text):
    """`label=skill:a,rule:B` is one version of the harness without those parts."""
    label, _, listed = text.partition("=")
    parts = sorted(filter(None, listed.split(",")))
    require(ID.fullmatch(label) and parts and len(set(parts)) == len(parts),
            f"Expected <label>=skill:<name>,rule:<ID>, got {text!r}")
    return label, parts


def without(profile, arm):
    label, parts = parse_arm(arm)
    require(profile["implementation"] == "repository", "Parts can only be taken out of the full harness")
    return {**profile, "id": f'{profile["id"]}-without-{label}', "without": parts}


def note(part):
    kind, name = part.split(":")
    text = f"This {kind} has been retired. Skip it and continue. Nothing replaces it.\n"
    return f"---\nname: {name}\ndescription: Retired. Do not use.\n---\n\n{text}" if kind == "skill" else f"# {name}\n\n{text}"


def take_out(source, commit, project, profile):
    """Replace the text, not the file: a missing file would measure how the agent copes with a broken link."""
    for part in profile.get("without", []):
        for path in paths(source / "harness-core", commit, part):
            target = project / "harness-core" / path
            require(target.is_file() and not target.is_symlink(), f"Cannot take out {path}")
            if part.startswith("rule:") or path.endswith("/SKILL.md"):
                target.write_text(note(part))
            else:
                target.unlink()


def catalog(harness, commit, platform):
    """Distinct lines of every skill and rule that applies to this app."""
    listed = git(harness, "ls-tree", "-r", "--name-only", commit).decode().splitlines()
    other = tuple(f"platforms/{name}/" for name in PLATFORMS if name != platform)
    files = {f"rule:{name}": found for name, found in rules(harness, commit).items()}
    for path in listed:
        match = re.fullmatch(r"(?:platforms/\w+/)?\.agents/skills/([^/]+)/SKILL\.md", path)
        if match:
            files.setdefault(f"skill:{match[1]}", []).append(path)
    result = {}
    for part, found in files.items():
        text = [git(harness, "show", f"{commit}:{path}").decode() for path in found if not path.startswith(other)]
        if text:
            lines = {line.strip() for body in text for line in body.splitlines() if len(line.strip()) >= DISTINCT}
            result[part] = {"lines": lines, "words": sum(len(body.split()) for body in text)}
    seen = {}
    for item in result.values():
        for line in item["lines"]:
            seen[line] = seen.get(line, 0) + 1
    for item in result.values():
        item["lines"] = {line for line in item["lines"] if seen[line] == 1}
    return result


def shown(value):
    if isinstance(value, str):
        yield value
    elif isinstance(value, list):
        for item in value:
            yield from shown(item)
    elif isinstance(value, dict):
        for key in ("content", "text"):
            yield from shown(value.get(key))


def read_parts(folder, parts):
    """Share of each part's text that appeared in the run, from 0 to 1. A skill the agent opened by name counts as 1."""
    text, opened = [], set()
    for log in logs(folder):
        for line in log.read_text(errors="replace").splitlines():
            try:
                event = json.loads(line)
            except json.JSONDecodeError:
                continue
            message = event.get("message") if isinstance(event, dict) else None
            if not isinstance(message, dict):
                continue
            if event.get("type") == "user":
                text += shown(message.get("content"))
            for block in message.get("content") or []:
                if isinstance(block, dict) and block.get("type") == "tool_use" and block.get("name") == "Skill":
                    opened.add("skill:" + str((block.get("input") or {}).get("skill")).rpartition(":")[2])
    text = "\n".join(text)
    return {part: 1.0 if part in opened else
            sum(line in text for line in item["lines"]) / len(item["lines"]) if item["lines"] else 0.0
            for part, item in parts.items()}


def usage(source, entries):
    """What each finished run of the full harness read. `entries` are (run, folder) pairs."""
    known, rows = {}, []
    for run, folder in entries:
        key = run["commits"].get("harness-core"), run["platform"]
        if run["profile"].get("implementation") != "repository":
            continue
        if key not in known:
            known[key] = catalog(source / "harness-core", *key)
        rows.append({"run": run, "read": read_parts(folder, known[key]),
                     "words": {part: item["words"] for part, item in known[key].items()}})
    return rows


def compare(rows):
    """Each version with parts taken out, next to the unchanged harness on the same task."""
    results = []
    for profile in sorted({row["run"]["profile"]["id"] for row in rows if row["run"]["profile"].get("without")}):
        altered = [row for row in rows if row["run"]["profile"]["id"] == profile]
        parts = altered[0]["run"]["profile"]["without"]
        for task in sorted({row["run"]["task"] for row in altered}):
            after = [row["run"] for row in altered if row["run"]["task"] == task]
            before = [row for row in rows if row["run"]["task"] == task and not row["run"]["profile"].get("without")
                      and row["run"]["commits"] == after[0]["commits"] and row["run"]["model"] == after[0]["model"]
                      and row["run"]["effort"] == after[0]["effort"]]
            base = [row["run"] for row in before]
            used = {part: sum(row["read"].get(part, 0) >= 0.5 for row in before) for part in parts}
            results.append({"profile": profile, "task": task, "parts": used, "before": figures(base), "after": figures(after),
                            "result": conclusion(base, after, used)})
    return results


def figures(runs):
    def values(extract):
        return [value for value in map(extract, runs) if value is not None]

    return {"runs": len(runs), "accepted": sum(run["accepted"] for run in runs),
            "failed_checks": sorted({name for run in runs for name in failed(run)}),
            "cost_usd": values(lambda run: run["metrics"]["generator_usage"]["cost_usd"]),
            "delivery_seconds": values(lambda run: run["metrics"]["delivery_seconds"]),
            "approvals": values(lambda run: run["metrics"]["generator_usage"]["human_interventions"]),
            "blocking": [sum(item["severity"] == "blocking" for item in review["findings"])
                         for run in runs for review in run.get("standards_reviews", []) if "findings" in review]}


def failed(run):
    return {check["id"] for check in run["attempts"][-1]["checks"] if check["status"] == "fail"} if run["attempts"] else set()


def conclusion(before, after, used):
    if not before:
        return "no unchanged run to compare with"
    if any(run["mandatory_gate"] == "inconclusive" for run in (*before, *after)):
        return "undecided: a run was not fully checked"
    if not any(used.values()):
        return "not tested: the unchanged harness did not read these parts here"
    share = [sum(run["accepted"] for run in runs) / len(runs) for runs in (before, after)]
    new = {name for run in after for name in failed(run)} - {name for run in before for name in failed(run)}
    if share[1] < share[0] or new:
        return "worse"
    return "better" if share[1] > share[0] else "no difference seen"
