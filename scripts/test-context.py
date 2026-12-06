"""Regression tests for the opt-in Codex entry point. No account or model calls required."""

import contextlib
import importlib.util
import io
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch


MODULE = Path(__file__).resolve().parents[1] / "skills/dada-go/scripts/run.py"
spec = importlib.util.spec_from_file_location("dada_run", MODULE)
runner = importlib.util.module_from_spec(spec)
spec.loader.exec_module(runner)


class EntryTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name).resolve()
        self.file = self.root / "data.csv"
        self.file.write_text("name,units\nดอกไม้,3\n", encoding="utf-8")

    def test_exact_selected_file_and_literal_task(self):
        (self.root / "other.txt").write_text("private unrelated data", encoding="utf-8")
        task = 'Summarize & echo "literal" $(echo nope) %PATH%'
        prompt = runner.format_task(task, ["data.csv"], self.root)
        self.assertIn(task, prompt)
        self.assertIn('"data.csv"\n1\tname,units\n2\tดอกไม้,3', prompt)
        self.assertNotIn("private unrelated data", prompt)

    def test_selected_source_can_include_workflows_and_tokenizer_code(self):
        for name in (".github/workflows/check.yml", "tokenizer/tokens.py"):
            path = self.root / name
            path.parent.mkdir(parents=True)
            path.write_text("test", encoding="utf-8")
            self.assertIn(name, runner.format_task("Inspect", [name], self.root))

    def test_rejects_outside_private_binary_oversize_and_duplicate(self):
        (self.root / "binary").write_bytes(b"text\0data")
        (self.root / "huge").write_bytes(b"x" * (runner.LIMIT + 1))
        (self.root / "creds.txt").write_bytes(b"-----BEGIN OPENSSH PRIVATE KEY-----")
        (self.root / "badutf8").write_bytes(b"\xff")
        for names in ([str(self.file)], ["../outside"], ["data.csv:x"], [".git/config"],
                      [".env.local"], ["credentials.json"], ["secret.key"], ["creds.txt"],
                      ["data.csv", "data.csv"], ["binary"], ["huge"], ["badutf8"],
                      ["data.csv"] * 9, []):
            with self.subTest(names=names), self.assertRaises(ValueError):
                runner.format_task("Inspect", names, self.root)
        with self.assertRaises(ValueError):
            runner.format_task("x" * (runner.LIMIT + 1), ["data.csv"], self.root)

    def test_link_is_rejected(self):
        linked = self.root / "link"
        try:
            linked.symlink_to(self.file)
        except OSError:
            self.skipTest("symlink creation unavailable")
        with self.assertRaisesRegex(ValueError, "link"):
            runner.format_task("Inspect", ["link"], self.root)

    def test_workflow_and_flag_forwarding(self):
        session_root = self.root / "mock-install"
        (session_root / "scripts").mkdir(parents=True)
        (session_root / "SKILL.md").write_text("---\nname: test\n---\n# Local test workflow\n",
                                               encoding="utf-8")
        fake_cmd = [sys.executable, "CLI"]
        flags = ["exec", "--json", "-c", 'a="& $x"', "-C", str(self.root)]
        with patch.object(runner, "__file__", str(session_root/"scripts/run.py")), \
                patch.object(Path, "cwd", return_value=self.root), \
                patch.object(Path, "home", return_value=self.root/"user"), \
                patch.object(runner, "codex_command", return_value=fake_cmd), \
                patch.object(subprocess, "run") as launch:
            launch.return_value.returncode = 42
            rc = runner.main(["--file", "data.csv", "--task", "Sum", "--", *flags])
            self.assertEqual(rc, 42)
            self.assertEqual(launch.call_args.args, (fake_cmd + flags + ["-"],))
            sent = launch.call_args.kwargs["input"].decode("utf-8")
            self.assertIn("# Local test workflow", sent)
            self.assertNotIn("name: test", sent)
            self.assertIn("No Dada config file exists", sent)
            self.assertTrue(sent.endswith(runner.format_task("Sum", ["data.csv"], self.root)))
            (self.root / ".dada").mkdir()
            (self.root / ".dada/config.md").write_text("focus_mode: on", encoding="utf-8")
            self.assertIn("in .dada/config.md", runner.format_workflow(self.root))
            with self.assertRaises(SystemExit), contextlib.redirect_stderr(io.StringIO()):
                runner.main(["--file", "data.csv", "--task", "Sum", "--", "exec", "-C", "../"])

    def test_default_pipes_large_input_and_does_not_echo_source_on_error(self):
        child = self.root / "fake.py"
        child.write_text(
            "import json,sys\n"
            "print(json.dumps({'type':'noise','pad':'x'*200000}), flush=True)\n"
            "data=sys.stdin.buffer.read()\n"
            "assert 'warehouse'.encode() in data\n"
            "print(json.dumps({'type':'turn.failed'}))\n", encoding="utf-8")
        with patch.object(runner, "codex_command", return_value=[sys.executable, str(child)]), \
                patch.object(Path, "cwd", return_value=self.root), \
                patch.object(runner, "format_workflow", return_value="workflow\n"), \
                contextlib.redirect_stdout(io.StringIO()) as out, \
                contextlib.redirect_stderr(io.StringIO()) as err:
            self.assertNotEqual(runner.main(["--task", "warehouse" * 2000, "--file", "data.csv"]), 0)
            self.assertNotIn("warehouse", out.getvalue() + err.getvalue())


if __name__ == "__main__":
    unittest.main()
