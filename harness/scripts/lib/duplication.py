"""Run a local jscpd duplication report on one app's production sources."""

import argparse
from pathlib import Path
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[3]
SOURCE_SCOPES = {
    "android": ("android/app/src/main", "kotlin"),
    "ios": ("ios/NotesTakingAppiOS", "swift"),
}


def report(platform):
    source, language = SOURCE_SCOPES[platform]
    output = ROOT / ".scratch" / "jscpd" / platform
    receipt = output / "jscpd-report.json"
    try:
        receipt.unlink(missing_ok=True)
        subprocess.run(
            ["jscpd", "--format", language, "--reporters", "console,json",
             "--output", str(output), "--fail-on-empty", source],
            cwd=ROOT, check=True, timeout=120,
        )
        if not receipt.is_file():
            raise ValueError("the scanner did not write a JSON report")
    except FileNotFoundError:
        print("jscpd not found on PATH. See harness/tools/harness-tools.md#jscpd.", file=sys.stderr)
        return 2
    except (OSError, ValueError, subprocess.SubprocessError) as exc:
        print(f"jscpd report failed for {platform}: {exc}", file=sys.stderr)
        return 2
    print(f"jscpd report: {receipt.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--platform", required=True, choices=SOURCE_SCOPES)
    sys.exit(report(parser.parse_args().platform))
