"""Provision commit-only snapshots with disposable Git metadata."""

import io
import json
import os
import shutil
import subprocess
import tarfile
from pathlib import Path

from .registry import COMMIT, ROOT, Invalid, digest, file_digest, require, safe_path

GIT_ENV = {
    "PATH": os.defpath + ":/opt/homebrew/bin",
    "GIT_CONFIG_NOSYSTEM": "1",
    "GIT_CONFIG_GLOBAL": os.devnull,
    "GIT_CONFIG_SYSTEM": os.devnull,
    "GIT_CONFIG_COUNT": "0",
    "GIT_TERMINAL_PROMPT": "0",
    "GIT_ATTR_NOSYSTEM": "1",
    "LANG": "C.UTF-8",
    "GIT_AUTHOR_DATE": "2000-01-01T00:00:00Z",
    "GIT_COMMITTER_DATE": "2000-01-01T00:00:00Z",
}


def git(root, *args, input=None, metadata=None):
    command = ["git", "-c", "core.hooksPath=/dev/null", "-c", "init.templateDir=",
               "-c", "user.name=Benchmark", "-c", "user.email=benchmark@invalid"]
    if metadata is not None:
        command += ["--git-dir", str(metadata), "--work-tree", str(root)]
    result = subprocess.run(command + list(args), cwd=root, input=input, env=GIT_ENV,
                            stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=120)
    if result.returncode:
        raise Invalid(f"git {args[0]} failed: {result.stderr.decode(errors='replace').strip()}")
    return result.stdout


def submodules(source, commit):
    links = {}
    for entry in git(source, "ls-tree", "-rz", commit).split(b"\x00"):
        if not entry:
            continue
        header, name = entry.split(b"\t", 1)
        mode, _, sha = header.decode().split()
        if mode == "160000":
            path = name.decode()
            safe_path(path)
            links[path] = sha
    return links


def catalog(source, commit, harness_revision=None, harness_commit=None):
    """Repository commits of one task. `harness_commit` supplies today's harness for an app older than it."""
    require(COMMIT.fullmatch(commit), "Expected exact base commit")
    require(git(source, "rev-parse", f"{commit}^{{commit}}").decode().strip() == commit,
            "Missing exact base commit")
    children = submodules(source, commit)
    if harness_commit:
        current = submodules(source, harness_commit)
        require("harness-core" in current, "The harness commit has no harness-core")
        children["harness-core"] = current["harness-core"]
    if harness_revision:
        require("harness-core" in children and COMMIT.fullmatch(harness_revision),
                "Harness revision must be a full SHA for this repository")
        children["harness-core"] = harness_revision
    return {".": commit, **children}


def included(path, profile):
    parts = path.parts
    if not parts:
        return True
    if parts[0] in {"evals", ".scratch", ".qa-artifacts", ".codex-attachments", ".freebuff"}:
        return False
    if parts[:2] in {("harness-core", "docs"), ("harness-core", "UX")}:
        return False
    if parts[:3] == ("harness-core", "harness", "evals"):
        return False
    repository = profile["implementation"] == "repository"
    on = set(profile["components"])
    if repository:
        if "policy-engine" not in on and parts[-2:] in {(".codex", "hooks.json"), (".claude", "settings.json")}:
            return False
        if "policy-engine" not in on and ".codex" in parts and "rules" in parts:
            return False
        return True
    if parts[0] == "harness-core":
        return False
    if ".agents" in parts or ".codex" in parts or ".claude" in parts:
        return False
    if "harness" in parts or parts[-1] == "CLAUDE.md":
        return False
    return parts[:2] not in {("docs", "changes"), ("docs", "knowledge")}


def wiring(path):
    """How a checkout is connected to the harness, as opposed to the app and its documents."""
    parts = path.parts
    if parts and parts[0] in {"android", "ios"}:
        parts = parts[1:]
    elif parts[:2] == ("UX", "design-system") or str(path) in {"README.md", ".gitignore", ".gitmodules"}:
        return True
    return bool(parts) and (parts[0] in {".agents", ".claude", ".codex", "harness"}
                            or parts in {("AGENTS.md",), ("CLAUDE.md",)})


def process_file(path):
    """Harness records and instructions: legitimate output of a workflow, never part of the graded app change."""
    path = Path(path)
    return (not included(path, {"implementation": "overlay", "components": []})
            or path.name == "AGENTS.md" or str(path) in {"README.md", ".gitmodules"}
            or path.parts[:2] == ("docs", "product"))


def extract(source, commit, target, filter_path):
    raw = git(source, "archive", "--format=tar", commit)
    with tarfile.open(fileobj=io.BytesIO(raw)) as archive:
        for member in archive:
            name = safe_path(member.name)
            if not filter_path(name):
                continue
            destination = target / name
            require(destination.parent.resolve().is_relative_to(target.resolve()),
                    f"Archive writes through an escaping link: {member.name}")
            if member.isdir():
                destination.mkdir(parents=True, exist_ok=True)
            elif member.issym():
                require((destination.parent / member.linkname).resolve().is_relative_to(target.parent.resolve()),
                        f"Escaping archive link: {member.name}")
                destination.parent.mkdir(parents=True, exist_ok=True)
                destination.symlink_to(member.linkname)
            else:
                require(member.isfile(), f"Unsupported archive entry: {member.name}")
                destination.parent.mkdir(parents=True, exist_ok=True)
                with destination.open("xb") as stream:
                    shutil.copyfileobj(archive.extractfile(member), stream)
                destination.chmod(member.mode & 0o777)


def sanitize(project, mobile, commits):
    if not mobile:
        return
    for relative in (".", "android", "ios"):
        path = project / relative / "AGENTS.md"
        if relative not in commits or not path.is_file():
            continue
        if relative == ".":
            content = (
                "# Project instructions\n\n"
                "Application checkouts are in android/ and ios/. Follow the platform instructions "
                "and existing source, test, documentation, and build conventions. Keep secrets outside "
                "the repository. Keep application layers separate, use localized resources for "
                "interface strings, and provide stable identifiers for interactive elements. "
                "Add tests for new behavior and a regression test for each fix. Follow UX/design-system/README.md "
                "for UI changes.\n"
            )
        else:
            # These headings and lines in the pinned mobile instructions govern custom harness routing.
            content = "\n".join(line for line in path.read_text().splitlines()
                                if "harness" not in line.lower()
                                and not any(term in line for term in ("Load", "rule `", "ShellCheck")))
            content += "\n"
        path.write_text(content)
        # Claude Code reads CLAUDE.md, not AGENTS.md. Without this the baseline would lose its project instructions.
        (path.parent / "CLAUDE.md").write_text("@AGENTS.md\n")
    # The repository README documents the harness itself.
    (project / "README.md").write_text(
        "# Notes app\n\nAndroid (`android/`) and iOS (`ios/`) apps with shared contracts in `sharedContracts/`.\n")


def stage_overlay(source, commit, project, profile):
    on = set(profile["components"])
    if profile["implementation"] != "overlay" or not on or not commit:
        return
    prefixes = []
    if "rules" in on:
        prefixes += [".agents/rules", "platforms/android/.agents/rules", "platforms/ios/.agents/rules",
                     ".agents/project-rules.yml"]
    if "skills" in on:
        prefixes += [".agents/skills", "platforms/android/.agents/skills", "platforms/ios/.agents/skills"]
    if "rule-resolver" in on:
        prefixes += ["harness/scripts/resolve-rules.py", "harness/scripts/lib/rule_triggers.py"]
    if "graphify" in on:
        prefixes += ["harness/scripts/code-intelligence.py", "harness/tools/registry.yaml"]
    view = project / "harness-core"
    def allowed(path):
        return any(str(path) == prefix or str(path).startswith(prefix + "/") for prefix in prefixes)
    extract(source, commit, view, allowed)
    for relative, target in ((".agents", "harness-core/.agents"), ("harness", "harness-core/harness"),
                             ("android/.agents", "../harness-core/platforms/android/.agents"),
                             ("ios/.agents", "../harness-core/platforms/ios/.agents")):
        link = project / relative
        if link.parent.is_dir() and (link.parent / target).exists():
            link.symlink_to(target)


def initialize(path):
    git(path, "init", "--quiet", "--initial-branch=benchmark")
    git(path, "add", "--all")
    git(path, "commit", "--quiet", "--no-gpg-sign", "--allow-empty", "-m", "Benchmark starting snapshot")
    return git(path, "rev-parse", "HEAD").decode().strip()


def clean_links(project):
    for path in project.rglob("*"):
        if path.is_symlink():
            require(path.resolve().is_relative_to(project.resolve()), f"Workspace link escapes: {path.relative_to(project)}")


def add_design(source, project, design):
    """The approved design of the change: its design file, with a picture and a layout of each screen."""
    target = project / safe_path(design["source"])
    require(target.is_file() and not target.is_symlink(), f'Design file to replace is missing: {design["source"]}')
    target.write_bytes(git(source, "show", f'{design["commit"]}:{design["source"]}'))
    folder = project / safe_path(design["folder"])
    folder.mkdir(parents=True)
    for name, expected in design["files"].items():
        asset = ROOT / "assets" / design["assets"] / safe_path(name)
        require(asset.is_file() and file_digest(asset) == expected, f"Design file changed since the task was written: {name}")
        shutil.copyfile(asset, folder / name)
        if name.endswith(".layout.json"):
            # The harness rejects a layout that was made from another version of the design file.
            require(json.loads(asset.read_text())["source_sha256"] == file_digest(target), f"{name} is from another design file")


def add_lint(source, harness, project, lint):
    """Today's lint settings for an app that is older than them. They belong to the app, so every profile gets them."""
    patch = ROOT / "assets" / safe_path(lint["patch"])
    require(patch.is_file() and file_digest(patch) == lint["sha256"], "Lint settings changed since the task was written")
    git(project, "apply", "-", input=patch.read_bytes())
    platform, _, inner = lint["module"].partition("/")
    module, shared = project / safe_path(lint["module"]), f"platforms/{platform}/{inner}"
    if not module.is_symlink():
        # Without the harness there is no link to its folder of lint rules, so the app gets the folder itself.
        holder = project / ".lint-rules"
        extract(source / "harness-core", harness, holder, lambda path: str(path).startswith(shared + "/"))
        module.parent.mkdir(parents=True, exist_ok=True)
        (holder / shared).rename(module)
        shutil.rmtree(holder)
    require((module / "build.gradle.kts").is_file(), f"Harness revision {harness[:7]} has no {shared}")


def history(task):
    """What `prepare` needs to rebuild the starting version of a task."""
    return {"harness_commit": task.get("harness_commit"), "remove": task.get("remove", []),
            "design": task.get("design"), "lint": task.get("lint")}


def prepare(source, commits, project, profile, *, grading=False, harness_commit=None, remove=(), design=None, lint=None):
    """Export one workspace. With `harness_commit`, the app is old and only its harness wiring is current."""
    project.mkdir()
    current = {".": harness_commit, **submodules(source, harness_commit)} if harness_commit else {}
    mobile = "harness-core" in commits
    active = {}
    for name, commit in commits.items():
        if name == "harness-core" and profile["implementation"] != "repository":
            continue
        relative = Path(name)
        location = project / relative
        location.mkdir(parents=True, exist_ok=True)
        repo = source / relative
        require(repo.exists() and git(repo, "rev-parse", "--show-toplevel").decode().strip() == str(repo.resolve()),
                f"Missing local checkout for {name} at {commit}")
        old = name in current and name != "harness-core"
        extract(repo, commit, location, lambda path: included(relative / path, profile)
                and not (old and wiring(relative / path)))
        if old:
            extract(repo, current[name], location, lambda path: included(relative / path, profile)
                    and wiring(relative / path))
        active[name] = commit
    for name in remove:
        target = project / safe_path(name)
        require(target.is_file() and not target.is_symlink(), f"File to remove is missing: {name}")
        target.unlink()
    if design:
        add_design(source, project, design)
    if lint:
        add_lint(source, commits["harness-core"], project, lint)
    if profile["implementation"] != "repository":
        sanitize(project, mobile, commits)
        if mobile:
            stage_overlay(source / "harness-core", commits["harness-core"], project, profile)
    if profile.get("without"):
        from .ablation import take_out
        take_out(source, commits["harness-core"], project, profile)
    tracker = project / "docs/product/product.md"
    if mobile and tracker.is_file():
        text = "\n".join(line for line in tracker.read_text().splitlines() if "| [.scratch/" not in line)
        if profile["implementation"] == "repository":
            # The production checker requires a tracker row when product requirements already exist.
            # Seed a fresh benchmark state rather than exporting past workspaces and approvals.
            seed = ".scratch/2000-01-01-benchmark-baseline"
            (project / seed).mkdir(parents=True)
            (project / seed / "intent.md").write_text("# Synthetic benchmark tracker baseline\n")
            row = (f"| benchmark-baseline | Benchmark baseline | [{seed}/](../../{seed}/) "
                   "| Planning | 2000-01-01 | Synthetic harness initialization |")
            text = text.replace("<!-- HARNESS_TRACKER_END -->", row + "\n<!-- HARNESS_TRACKER_END -->")
        tracker.write_text(text + "\n")
    clean_links(project)
    if grading:
        return {}
    return {name: initialize(project / name) for name in sorted(active, key=lambda name: name == ".")}


def check_effective(project, profile, mobile):
    if not mobile:
        require(not profile["components"], "Generic repository requires a configured harness integration")
    on = set(profile["components"])
    repository = profile["implementation"] == "repository"
    expected = {
        ".agents/skills": "skills" in on,
        ".agents/rules": "rules" in on,
        "harness/scripts/resolve-rules.py": "rule-resolver" in on,
        ".codex/hooks.json": "policy-engine" in on,
        ".codex/rules": "policy-engine" in on,
        ".claude/settings.json": "policy-engine" in on,
        ".claude/skills": repository,
        ".claude/agents": repository,
        ".agents/workflows": repository,
        ".agents/agents": repository,
        ".scratch": repository,
        "evals": False,
    }
    actual = {entry: (project / entry).exists() for entry in expected}
    require(actual == expected, f"Unexpected effective configuration: {actual}, expected {expected}")
    return actual


def guard_metadata(project, heads, evidence):
    evidence.mkdir()
    for index, name in enumerate(heads):
        shutil.copytree(project / name / ".git", evidence / str(index))


def capture(project, heads, evidence, output):
    """Diff against trusted metadata, even after the agent commits its edits."""
    clean_links(project)
    patches, changed = [], []
    for index, (name, head) in enumerate(heads.items()):
        root = project / name
        if not root.is_dir():
            raise Invalid(f"Candidate removed repository root {name}")
        metadata = evidence / str(index)
        git(root, "read-tree", head, metadata=metadata)
        repo_prefix = "" if name == "." else f"{name}/"
        # The parent already tracks these dirs as gitlinks. Never consult candidate submodule Git metadata.
        exclusions = [f":(exclude){child}" for child in heads if child != "."] if name == "." else []
        git(root, "add", "--all", "--", ".", *exclusions, metadata=metadata)
        args = ["diff", "--cached", "--ignore-submodules=all", "--no-ext-diff", "--no-textconv", "--no-renames", head]
        patch = git(root, *args, "--binary", f"--src-prefix=a/{repo_prefix}",
                    f"--dst-prefix=b/{repo_prefix}", metadata=metadata)
        names = git(root, *args, "--name-only", "-z", metadata=metadata)
        patches.append(patch)
        changed.extend(repo_prefix + filename.decode(errors="surrogateescape")
                       for filename in names.split(b"\x00") if filename)
    combined = b"".join(patches)
    output.write_bytes(combined)
    return {"changed_files": sorted(changed), "patch_sha256": digest(combined.hex())}
