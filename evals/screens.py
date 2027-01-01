"""The UI part of a saved experiment, after the harness's ui-verification skill. Calls no model and changes no code.

Each saved version runs the task's design check, which measures its screens against the approved layout files. The same
screens are then put beside the design under random letters, so that the user can judge them without knowing the author.
"""

import json
import random
import re
import tempfile
from pathlib import Path

from .grading import evaluate
from .registry import ROOT, load, require
from .reporting import generate
from .review import saved_runs, saved_trees
from .runner import save


def ui_check(registry, folder, executor):
    target = folder / "ui-review"
    require(not target.exists(), f"{target} already exists; its letters must not change after you have seen them")
    plan, rows = saved_runs(registry, folder, same_task=True)
    jobs = []
    for entry, run, task, _, _ in rows:
        checks = [check for check in registry.checks(task)[0] if "pictures" in check]
        if checks:
            jobs.append((entry, run, task, checks))
    require(jobs, "No task of this experiment has a design check with pictures")
    results = {}
    with tempfile.TemporaryDirectory(prefix=".ui-review-", dir=folder) as directory:
        made = Path(directory) / "made"
        for entry, run, task, checks in jobs:
            output = made / "runs" / entry["id"]
            with tempfile.TemporaryDirectory(prefix="ui-") as work:
                _, candidate = saved_trees(plan, entry, run, task, folder, Path(work))
                rows = evaluate(task, checks, "sealed", candidate, run["attempts"][-1]["evidence"], executor, output, registry.private)
            require(all(row["status"] in {"pass", "fail"} for row in rows),
                    f'The design check of {entry["id"]} did not finish: {[row["status"] for row in rows]}')
            results[entry["id"]] = {
                "status": "fail" if any(row["status"] == "fail" for row in rows) else "pass",
                "differences": sorted({item for row in rows for item in differences(output / row["log"])})}
        letters = {}
        for name in sorted({task["id"] for _, _, task, _ in jobs}):
            versions = [(entry, checks) for entry, _, task, checks in jobs if task["id"] == name]
            random.SystemRandom().shuffle(versions)
            for number, (entry, _) in enumerate(versions, 1):
                letters[entry["id"]] = letter(number)
            for check in versions[0][1]:
                for design in sorted((ROOT / "assets" / check["assets"]).glob("*.png")):
                    beside(design, [(f"Version {letters[entry['id']]}", made / "runs" / entry["id"] / (check["id"] + "-screens") / design.name)
                                    for entry, _ in versions], made / f"{name}-{design.name}")
        for key, result in results.items():
            result["letter"] = letters[key]
        save(made / "key.json", results)
        made.rename(target)
    generate([folder], folder)
    return {"pictures": [str(path) for path in sorted(target.glob("*.png"))], "key": str(target / "key.json")}


def letter(number):
    return chr(64 + number) if number <= 26 else f"Z{number - 26}"


def differences(log):
    """What the design tests reported, without the test framework's wording."""
    found = []
    for line in log.read_text(errors="replace").splitlines():
        failure = re.match(r"- \w+: \[(.*)\]$", line)
        if failure:
            text = failure[1].strip("'\"")
            layout = re.search(r"but was:<(.*)>$", text)
            found += layout[1].strip("[]").split("; ") if layout and " dp" in layout[1] else [text]
    return found


def beside(design, versions, target):
    """The design and every version at one scale. The design loses its status bar, which the app does not draw itself."""
    try:
        from PIL import Image, ImageDraw, ImageFont
    except ImportError:
        raise ValueError("The comparison pictures need Pillow: python3 -m pip install pillow") from None
    layout = load(design.with_suffix(".layout.json"))
    frame, scale = layout["frame"], 2
    bar = sum(node["height"] for node in layout["nodes"] if node["name"] == "Status Bar")
    width, height = frame["width"] * scale, frame["height"] * scale
    with Image.open(design) as picture:
        # The export has room for shadows at both sides and below the frame, and none above it.
        edge = (picture.width - frame["width"]) // 2
        shown = picture.convert("RGB").crop((edge, bar, edge + frame["width"], frame["height"]))
        columns = [("Approved design", shown.resize((width, height - bar * scale), Image.LANCZOS))]
    for label, path in versions:
        require(path.is_file(), f"{label} has no picture of {design.stem}")
        with Image.open(path) as picture:
            require(picture.size == (width, height), f"{label}: {design.stem} is {picture.size}, not {(width, height)}")
            columns.append((label, picture.convert("RGB")))
    page = Image.new("RGB", (40 + len(columns) * (width + 40), height + 110), "white")
    draw = ImageDraw.Draw(page)
    font = ImageFont.load_default(34)
    for number, (label, picture) in enumerate(columns):
        left = 40 + number * (width + 40)
        draw.text((left, 30), label, fill="black", font=font)
        page.paste(picture, (left, 90))
        draw.rectangle((left - 1, 89, left + width, 90 + picture.height), outline="#999999")
    page.save(target)
