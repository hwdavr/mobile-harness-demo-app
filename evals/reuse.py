"""How much of a change repeats code instead of reusing it. Reads source text only; nothing is built or run."""

import difflib
import json
import os
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

LAYOUT = {
    "android": {"language": "kotlin", "suffix": ".kt",
                "app": ["android/app/src/main/java"],
                "tests": ["android/app/src/test/java", "android/app/src/androidTest/java"]},
    "ios": {"language": "swift", "suffix": ".swift",
            "app": ["ios/NotesTakingAppiOS"],
            "tests": ["ios/NotesTakingAppiOSTests", "ios/NotesTakingAppiOSUITests"]},
}
# A copy with other names or values is still a copy, and so is one with a few lines changed.
SCANS = ((),
         ("--ignore-identifiers", "--ignore-literals", "--ignore-annotations"),
         ("--similarity", "--max-gap-lines", "3", "--kind", "ast,gap"))
IMPORT = re.compile(r"^\s*(?:@testable\s+)?(?:import|package)\s.*$", re.MULTILINE)
SHARED = {
    "android": re.compile(r"^(?:(?:internal|public)\s+)?(?:suspend\s+)?(?:fun|object)\s+.*$", re.MULTILINE),
    "ios": re.compile(r"^(?:(?:public|internal)\s+)?(?:final\s+)?(?:func|struct|enum|class)\s+.*$", re.MULTILINE),
}


def sources(tree, folders, suffix):
    """Source files without their import lines, which look alike everywhere. Line numbers stay the same."""
    files = {}
    for folder in folders:
        for path in sorted((tree / folder).rglob("*" + suffix)):
            if path.is_file() and not path.is_symlink():
                files[str(path.relative_to(tree))] = IMPORT.sub("", path.read_text(errors="replace"))
    return files


def added_lines(before, after):
    result = set()
    for name, text in after.items():
        old, new = before.get(name, "").splitlines(), text.splitlines()
        for kind, _, _, start, end in difflib.SequenceMatcher(None, old, new, autojunk=False).get_opcodes():
            if kind != "equal":
                result |= {(name, number + 1) for number in range(start, end) if new[number].strip()}
    return result


def scan(before, after, language):
    env = {"PATH": os.environ.get("PATH", os.defpath), "GIT_CONFIG_GLOBAL": os.devnull, "GIT_CONFIG_NOSYSTEM": "1"}
    with tempfile.TemporaryDirectory(prefix="reuse-") as directory:
        root = Path(directory)
        (root / "tmp").mkdir()
        env.update(HOME=directory, TMPDIR=str(root / "tmp"))

        def run(*command):
            subprocess.run(command, cwd=root, env=env, check=True, capture_output=True, timeout=120)

        def write(files):
            for name, text in files.items():
                path = root / "code" / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(text)

        write(before)
        (root / "code").mkdir(exist_ok=True)
        run("git", "init", "-q")
        run("git", "add", "code")
        run("git", "-c", "user.name=Benchmark", "-c", "user.email=benchmark@invalid", "commit", "-q", "--allow-empty", "-m", "base")
        for name in before.keys() - after.keys():
            (root / "code" / name).unlink()
        write(after)
        clones = []
        for index, options in enumerate(SCANS):
            run("jscpd", "--format", language, *options, "--baseline-from-ref", "HEAD", "--reporters", "json",
                "--report-name", f"scan-{index}", "--output", "out", "--fail-on-empty", "--silent", "--no-tips", "code")
            report = json.loads((root / f"out/scan-{index}.json").read_text())
            clones += [clone for clone in report["duplicates"] if clone.get("isNew")]
    return clones


def repeated(before, after, language):
    added = added_lines(before, after)
    result = {"added_lines": len(added), "repeated_lines": 0, "places": []}
    if not added:
        return result
    lines = set()
    for clone in scan(before, after, language):
        sides = []
        for key in ("firstFile", "secondFile"):
            side = clone[key]
            name = side["name"].removeprefix("code/")
            sides.append((name, side["start"], side["end"]))
        new = [added & {(name, number) for number in range(start, end + 1)} for name, start, end in sides]
        # One side is the original when it was there before; count only what this change added.
        copy = min((part for part in new if part), key=len, default=set())
        if len(copy) >= 5:
            fresh = copy - lines
            lines |= copy
            if fresh:
                result["places"].append(" repeats ".join(f"{Path(name).name}:{start}-{end}" for name, start, end in reversed(sides)))
    result["repeated_lines"] = len(lines)
    return result


def measure(base, candidate, platform):
    layout = LAYOUT.get(platform)
    if not layout:
        return {"status": "na"}
    if not shutil.which("jscpd"):
        return {"status": "unavailable", "detail": "jscpd is not installed on this computer"}
    try:
        version = subprocess.run(["jscpd", "--version"], check=True, capture_output=True, text=True, timeout=30).stdout.strip()
        parts = {part: repeated(*(sources(tree, layout[part], layout["suffix"]) for tree in (base, candidate)), layout["language"])
                 for part in ("app", "tests")}
    except (OSError, ValueError, KeyError, subprocess.SubprocessError) as exc:
        detail = getattr(exc, "stderr", None)
        return {"status": "unavailable", "detail": (detail.decode(errors="replace") if detail else str(exc))[-500:]}
    return {"status": "measured", "tool": version, **parts}


def shared_code(base, platform, limit=20000):
    """What the app already offered for reuse before the change, so a reviewer can name what was missed."""
    layout = LAYOUT.get(platform)
    if not layout:
        return None
    lines = []
    for name, text in sources(base, layout["app"], layout["suffix"]).items():
        found = [match[0].rstrip(" {").strip()[:160] for match in SHARED[platform].finditer(text)]
        if found:
            lines += [name.removeprefix(layout["app"][0] + "/"), *("  " + item for item in found)]
    return "\n".join(lines)[:limit]
