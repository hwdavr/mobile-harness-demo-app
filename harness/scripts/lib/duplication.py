"""Local jscpd checks on one app's production sources, and an Android-to-iOS function comparison.

  duplication.py --platform android|ios                  advisory report (exact clones, similar
                                                         functions, near-miss clones, complexity)
  duplication.py --platform android|ios --new-since REF  gate: fail on clones added since REF
                                                         (a commit of that app's repository)
  duplication.py --compare [--android PATH] [--ios PATH] advisory: Android functions with and
                                                         without an iOS counterpart

Exit codes: 0 pass (or report written), 1 new clones found, 2 scanner or usage error.
Reports go to .scratch/jscpd/<platform>/ and .scratch/jscpd/compare/.
"""

import argparse
import json
from pathlib import Path
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[3]
SOURCE_SCOPES = {
    "android": ("android/app/src/main", "kotlin"),
    "ios": ("ios/NotesTakingAppiOS", "swift"),
}
# Each app is its own git repository (a submodule), so a base ref is resolved inside it.
APP_ROOTS = {"android": "android", "ios": "ios"}
# Copies that only differ in names, literals, or annotations count as clones for the gate.
RENAME_TOLERANT = ["--ignore-identifiers", "--ignore-literals", "--ignore-annotations"]
SETUP_HINT = "See harness/tools/harness-tools.md#jscpd."
TIMEOUT = 300


def _output(name):
    return ROOT / ".scratch" / "jscpd" / name


def _scan(command, cwd, receipt):
    """Run one jscpd command that must write `receipt`; return an error message or None."""
    try:
        receipt.unlink(missing_ok=True)
        subprocess.run(command, cwd=cwd, check=True, timeout=TIMEOUT)
        if not receipt.is_file():
            return "the scanner did not write a JSON report"
    except FileNotFoundError:
        return f"jscpd not found on PATH. {SETUP_HINT}"
    except (OSError, subprocess.SubprocessError) as exc:
        return str(exc)
    return None


def report(platform):
    """Advisory report: exact clones, similar functions and near-miss clones, and complexity."""
    source, language = SOURCE_SCOPES[platform]
    output = _output(platform)
    base = ["jscpd", "--format", language, "--output", str(output), "--no-tips"]
    runs = [
        ("exact clones", [*base, "--reporters", "console,json,markdown", "--fail-on-empty", source],
         output / "jscpd-report.json"),
        ("similar functions and near-miss clones",
         [*base, "--similarity", "--max-gap-lines", "3", "--kind", "ast,gap",
          "--reporters", "json", "--report-name", "jscpd-similar", "--silent", source],
         output / "jscpd-similar.json"),
        ("complexity",
         [*base, "--complexity", "--summary-top", "10", "--reporters", "json", "--silent", source],
         output / "jscpd-complexity.json"),
    ]
    for label, command, receipt in runs:
        error = _scan(command, ROOT, receipt)
        if error:
            print(f"jscpd {label} report failed for {platform}: {error}", file=sys.stderr)
            return 2
    similar = json.loads((output / "jscpd-similar.json").read_text()).get("duplicates", [])
    print(f"jscpd report: {(output / 'jscpd-report.json').relative_to(ROOT)} (+ .md)")
    print(f"jscpd similar functions / near-miss clones: {len(similar)} in "
          f"{(output / 'jscpd-similar.json').relative_to(ROOT)}")
    print(f"jscpd complexity: {(output / 'jscpd-complexity.json').relative_to(ROOT)}")
    return 0


def _import_only(clone):
    """True for a clone made only of import/package lines: rename-tolerant matching finds many."""
    lines = [line.strip() for line in clone.get("fragment", "").splitlines() if line.strip()]
    return bool(lines) and all(line.startswith(("import ", "package ", "@testable import ")) for line in lines)


def _location(app_source, side):
    return f"{app_source}/{side['name']}:{side['start']}-{side['end']}"


def new_clones(platform, base_ref):
    """Gate: fail when the app's sources gained clones (renamed copies included) since base_ref."""
    source, language = SOURCE_SCOPES[platform]
    app = APP_ROOTS[platform]
    app_source = source[len(app) + 1:]
    app_root = ROOT / app
    try:
        subprocess.run(["git", "rev-parse", "--verify", "--quiet", f"{base_ref}^{{commit}}"],
                       cwd=app_root, check=True, capture_output=True, timeout=30)
    except (OSError, subprocess.SubprocessError):
        print(f"jscpd gate: '{base_ref}' is not a commit of the {app}/ repository", file=sys.stderr)
        return 2
    output = _output(platform)
    receipt = output / "jscpd-new.json"
    command = ["jscpd", "--format", language, *RENAME_TOLERANT, "--baseline-from-ref", base_ref,
               "--reporters", "json", "--report-name", "jscpd-new", "--output", str(output),
               "--fail-on-empty", "--silent", "--no-tips", app_source]
    error = _scan(command, app_root, receipt)
    if error:
        print(f"jscpd gate failed to scan {platform}: {error}", file=sys.stderr)
        return 2
    try:
        clones = json.loads(receipt.read_text())["duplicates"]
    except (ValueError, KeyError) as exc:
        print(f"jscpd gate: unreadable report {receipt}: {exc}", file=sys.stderr)
        return 2
    added = [c for c in clones if c.get("isNew") and not _import_only(c)]
    shown = receipt.relative_to(ROOT)
    if not added:
        print(f"PASS jscpd gate ({platform}): no clones added since {base_ref} ({shown})")
        return 0
    print(f"FAIL jscpd gate ({platform}): {len(added)} clone(s) added since {base_ref} ({shown})")
    for clone in added:
        print(f"  {clone.get('kind', 'clone')}, {clone.get('lines')} lines: "
              f"{_location(source, clone['firstFile'])} <-> {_location(source, clone['secondFile'])}")
    print("Remove the duplication, or record an approved exception; see harness/tools/harness-tools.md#jscpd.")
    return 1


def compare(android_path=None, ios_path=None):
    """Advisory: pair Android functions with iOS functions by meaning (local embedding model)."""
    android_path = android_path or SOURCE_SCOPES["android"][0]
    ios_path = ios_path or SOURCE_SCOPES["ios"][0]
    for path in (android_path, ios_path):
        if not (ROOT / path).exists():
            print(f"jscpd compare: {path} does not exist", file=sys.stderr)
            return 2
    output = _output("compare")
    receipt = output / "jscpd-compare.json"
    command = ["jscpd", "--compare", android_path, ios_path, "--reporters", "console,json,markdown",
               "--output", str(output), "--no-tips"]
    error = _scan(command, ROOT, receipt)
    if error:
        print(f"jscpd compare failed: {error}\nThe comparison needs the local embedding model once: "
              f"jscpd --semantic-download. {SETUP_HINT}", file=sys.stderr)
        return 2
    print(f"jscpd compare: {receipt.relative_to(ROOT)} (+ .md)")
    return 0


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--platform", choices=SOURCE_SCOPES)
    parser.add_argument("--new-since", metavar="REF", help="gate: fail on clones added since REF")
    parser.add_argument("--compare", action="store_true", help="compare Android and iOS functions")
    parser.add_argument("--android", metavar="PATH", help="Android folder for --compare")
    parser.add_argument("--ios", metavar="PATH", help="iOS folder for --compare")
    args = parser.parse_args()
    if args.compare:
        if args.platform or args.new_since:
            parser.error("--compare takes no --platform or --new-since")
        sys.exit(compare(args.android, args.ios))
    if not args.platform:
        parser.error("--platform is required unless --compare is given")
    if args.android or args.ios:
        parser.error("--android and --ios go with --compare")
    sys.exit(new_clones(args.platform, args.new_since) if args.new_since else report(args.platform))
