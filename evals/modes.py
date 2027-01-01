"""Which harness mode a run started and finished in, and what each mode cost, read from its saved record and logs."""

import json
import re

RANK = {"fast": 0, "standard": 1, "rigorous": 2}
# A rigorous bug fix has no mode line: it writes a plan instead, and only rigorous changes have one.
RECORD = re.compile(r"^\*\*(?:Mode\*\*:[ \t]*(fast|standard|rigorous)|Workflow\*\*:[ \t]*(?:harness-planning|bug-fixing))[ \t]*$",
                    re.MULTILINE)


def recorded(text):
    return [match[1] or "rigorous" for match in RECORD.finditer(text)]


def strings(value):
    if isinstance(value, str):
        yield value
    elif isinstance(value, (dict, list)):
        for item in value.values() if isinstance(value, dict) else value:
            yield from strings(item)


def logged(log):
    """Modes in the order the agent wrote them. Only what it wrote counts, not the templates it read."""
    found = []
    for line in log.read_text(errors="replace").splitlines():
        try:
            event = json.loads(line)
        except json.JSONDecodeError:
            continue
        if not isinstance(event, dict) or event.get("type") != "assistant":
            continue
        for block in (event.get("message") or {}).get("content") or []:
            if isinstance(block, dict) and block.get("type") == "tool_use":
                for text in strings(block.get("input")):
                    found += recorded(text)
    return found


def delivered(patch):
    """The mode in the change record the run left behind. After approval a mode only rises, so the highest counts."""
    found = []
    for chunk in re.split(r"(?m)(?=^diff --git )", patch):
        name = chunk.partition("\n")[0]
        if "/.scratch/" in name and name.endswith(("/intent.md", "/implementation-plan.md")):
            added = [line[1:] for line in chunk.splitlines() if line.startswith("+") and not line.startswith("+++")]
            found += recorded("\n".join(added))
    return max(found, key=RANK.get, default=None)


def logs(folder):
    def order(log):
        return [int(number) for number in re.findall(r"\d+", log.parent.name + " " + log.stem)]

    return sorted(folder.glob("attempt-*/agent*.jsonl"), key=order)


# Relative token prices. Each turn is scaled to its reported cost, so only the split inside a turn depends on them.
WEIGHTS = {"input_tokens": 1, "cache_creation_input_tokens": 2, "cache_read_input_tokens": 0.1}
OUTPUT_WEIGHT = 5


def requests(log):
    """The turn's model requests in order, with their token use, what they wrote, and the modes they recorded."""
    rows, result = {}, {}
    for line in log.read_text(errors="replace").splitlines():
        try:
            event = json.loads(line)
        except json.JSONDecodeError:
            continue
        if not isinstance(event, dict):
            continue
        if event.get("type") == "result":
            result = event
        if event.get("type") != "assistant":
            continue
        message = event.get("message") or {}
        row = rows.setdefault(message.get("id"), {"usage": {}, "written": 0, "modes": []})
        row["usage"] = message.get("usage") or row["usage"]
        for block in message.get("content") or []:
            if isinstance(block, dict):
                row["written"] += len(json.dumps(block.get("input") or block.get("text") or ""))
                if block.get("type") == "tool_use":
                    row["modes"] += [mode for text in strings(block.get("input")) for mode in recorded(text)]
    return list(rows.values()), result


def mode_costs(folder):
    """USD spent in each mode, and before the first approval. None when a turn's cost is unknown.

    Work before the first recorded mode, such as choosing it, counts for that first mode. A turn's cost is exact.
    Where the mode changes inside a turn, the split is an estimate from each request's token use."""
    turns, totals = [], {}
    for log in logs(folder):
        rows, result = requests(log)
        total, session = result.get("total_cost_usd"), result.get("session_id")
        if total is None:
            return None
        output = sum(model.get("outputTokens", 0) for model in (result.get("modelUsage") or {}).values())
        # A resumed session reports running totals.
        before = totals.get(session, (0, 0))
        turns.append((rows, total - before[0], output - before[1]))
        totals[session] = total, output
    first = next((mode for rows, *_ in turns for row in rows for mode in row["modes"]), None)
    if first is None:
        return None
    mode, costs, estimated = first, {}, False
    for rows, cost, output in turns:
        written = sum(row["written"] for row in rows) or 1
        context = [sum(row["usage"].get(key, 0) * weight for key, weight in WEIGHTS.items()) for row in rows]
        shares = []
        for row, weight in zip(rows, context):
            # The request that records a new mode is the first one that works in it.
            mode = row["modes"][-1] if row["modes"] else mode
            shares.append((mode, weight + OUTPUT_WEIGHT * output * row["written"] / written))
        whole = sum(share for _, share in shares)
        estimated |= len({name for name, _ in shares}) > 1
        for name, share in shares if whole else [(mode, 1)]:
            costs[name] = costs.get(name, 0) + cost * share / (whole or 1)
    return {"by_mode": costs, "estimated": estimated, "first_turn": turns[0][1], "turns": len(turns)}


SLICE = re.compile(r"\bUS-\d+\b")
PLANNING = re.compile(r">\s*\S*implementation-plan\.md|check-stage-artifacts\.sh[^\n]*harness-planning")
BUILDING = re.compile(r"print-context-index\.sh|record-stage\.py[^\n]*--slice")


def session_work(folder):
    """What each session did, in order: "plan" for writing or checking the implementation plan, and each slice it built."""
    work = {}
    for log in logs(folder):
        session, done = None, []
        for line in log.read_text(errors="replace").splitlines():
            try:
                event = json.loads(line)
            except json.JSONDecodeError:
                continue
            if not isinstance(event, dict):
                continue
            session = event.get("session_id") or session
            if event.get("type") != "assistant":
                continue
            for block in (event.get("message") or {}).get("content") or []:
                if not isinstance(block, dict) or block.get("type") != "tool_use":
                    continue
                tool, given = block.get("name"), block.get("input") or {}
                command = str(given.get("command") or "")
                if (tool == "Write" and str(given.get("file_path")).endswith("/implementation-plan.md")
                        or PLANNING.search(command)):
                    done.append("plan")
                if tool == "Bash" and BUILDING.search(command):
                    done += SLICE.findall(command)
        rows = work.setdefault(session, [])
        rows += [item for item in dict.fromkeys(done) if item not in rows]
    return list(work.values())


def run_modes(folder):
    written = [mode for log in logs(folder) for mode in logged(log)]
    patch = folder / "candidate.diff"
    final = delivered(patch.read_text(errors="replace")) if patch.is_file() else None
    return {"start": written[0] if written else None, "final": final}
