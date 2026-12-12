#!/usr/bin/env python3
"""Contract tests for optional providers, without network or installed Graphify."""

from contextlib import redirect_stderr, redirect_stdout
from io import StringIO
import importlib.util
import os
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
from types import SimpleNamespace
import unittest
from unittest.mock import patch


SCRIPTS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SCRIPTS / "lib"))
import duplication

class OptionalToolsTests(unittest.TestCase):
    def test_quality_stage_only_scans_duplicates_when_requested(self):
        spec = importlib.util.spec_from_file_location("run_stage_gate", SCRIPTS / "run-stage-gate.py")
        gate = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(gate)
        with TemporaryDirectory() as tmp, redirect_stdout(StringIO()), \
                patch.object(gate.sg, "run_gate", return_value=SimpleNamespace(status="passed", line=lambda: "PASS")), \
                patch.object(duplication, "report", return_value=2) as report:
            ws = Path(tmp) / ".scratch" / "feature"
            ws.mkdir(parents=True)
            args = [str(ws), "--stage", "Code Quality Fix", "--platform", "ios"]
            self.assertEqual(gate.main(args), 0)
            report.assert_not_called()
            self.assertEqual(gate.main([*args, "--jscpd-report"]), 2)
            report.assert_called_once_with("ios")

    def test_graph_refresh_scope_and_stale_fallback(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            module = root / "ios"
            module.mkdir()
            source = module / "Example.swift"
            source.write_text("struct Example {}\n")
            (root / "Outside.swift").write_text("struct Example {}\n")
            script = root / "harness" / "scripts" / "code-intelligence.py"
            script.parent.mkdir(parents=True)
            shutil.copyfile(SCRIPTS / script.name, script)
            registry = root / "harness" / "tools" / "registry.yaml"
            registry.parent.mkdir()
            registry.write_text("tools:\n  graphify:\n    enabled: true\n    html_node_limit: 12345\n")
            (root / ".gitignore").write_text(".scratch/\n")
            cli = root / "graphify"
            cli.write_text(f"""#!{sys.executable}
import os
from pathlib import Path
import sys
args = sys.argv[1:]
assert os.environ["GRAPHIFY_BACKEND"] == "none"
if args == ["--version"]:
    print("graphify test")
elif args[:3] == ["extract", ".", "--code-only"]:
    output = Path(args[args.index("--out") + 1]) / "graphify-out"
    output.mkdir(exist_ok=True)
    (output / "graph.json").write_text("{{}}")
elif args[:2] == ["export", "html"]:
    graph = Path(args[args.index("--graph") + 1])
    assert graph.is_file()
    assert args[args.index("--node-limit") + 1] == "12345"
    html = Path(args[args.index("--output") + 1])
    assert html == graph.with_name("graph.html")
    html.write_text("<html>Example</html>")
elif args[:2] == ["callers", "Example"]:
    assert Path.cwd().name == "ios"
    assert Path(args[args.index("--graph") + 1]).is_file()
    print("Example.swift:1")
else:
    sys.exit(2)
""")
            cli.chmod(0o755)
            env = {**os.environ, "PATH": f"{root}{os.pathsep}{os.environ['PATH']}"}

            def invoke(*args):
                return subprocess.run([sys.executable, str(script), "--scope", "ios", *args],
                                      env=env, capture_output=True, text=True)

            refresh = invoke("--refresh")
            self.assertEqual(refresh.returncode, 0, refresh.stderr)
            exported = invoke("--export-html")
            self.assertEqual(exported.returncode, 0, exported.stderr)
            html = root / exported.stdout.split("Graphify HTML: ")[1].strip()
            self.assertEqual(html.read_text(), "<html>Example</html>")
            self.assertIn("Graphify AST leads", invoke("--mode", "callers", "Example").stdout)
            source.write_text("struct Example { let changed = true }\n")
            fallback = invoke("Example")
            self.assertEqual(fallback.returncode, 0)
            self.assertIn("changed", fallback.stdout)
            self.assertNotIn("Outside.swift", fallback.stdout)
            self.assertIn("stale", fallback.stderr)
            stale_export = invoke("--export-html")
            self.assertEqual(stale_export.returncode, 2)
            self.assertIn("stale", stale_export.stderr)
            self.assertEqual(invoke("--refresh", "--export-html").returncode, 0)
            registry.write_text("tools:\n  graphify:\n    enabled: false\n")
            disabled = invoke("Example")
            self.assertIn("disabled", disabled.stderr)
            self.assertIn("changed", disabled.stdout)

    def test_duplication_report_scopes_sources_and_rejects_stale_output(self):
        for platform, source, language in (
            ("android", "android/app/src/main", "kotlin"),
            ("ios", "ios/NotesTakingAppiOS", "swift"),
        ):
            with self.subTest(platform=platform), TemporaryDirectory() as tmp, \
                    redirect_stdout(StringIO()), redirect_stderr(StringIO()):
                root = Path(tmp)
                report = root / ".scratch" / "jscpd" / platform / "jscpd-report.json"

                def scanner(command, **kwargs):
                    self.assertEqual(kwargs["cwd"], root)
                    self.assertEqual(command[-1], source)
                    self.assertEqual(command[command.index("--format") + 1], language)
                    self.assertIn("--fail-on-empty", command)
                    self.assertFalse(report.exists())
                    report.parent.mkdir(parents=True)
                    report.write_text("{}")

                with patch.object(duplication, "ROOT", root), \
                        patch.object(duplication.subprocess, "run", side_effect=scanner):
                    self.assertEqual(duplication.report(platform), 0)
                    self.assertTrue(report.exists())
                with patch.object(duplication, "ROOT", root), \
                        patch.object(duplication.subprocess, "run"):
                    self.assertEqual(duplication.report(platform), 2)
                    self.assertFalse(report.exists())


if __name__ == "__main__":
    unittest.main()
