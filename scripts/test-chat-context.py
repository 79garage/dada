"""Native chat selection checks; no model, account or development settings required."""
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch


HOOK = Path(__file__).resolve().parents[1] / "skills/dada-go/scripts/chat_context.py"
spec = importlib.util.spec_from_file_location("chat_context", HOOK)
hook = importlib.util.module_from_spec(spec)
spec.loader.exec_module(hook)


class ChatContextTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name).resolve()
        subprocess.run(["git", "init", "-q", str(self.root)], check=True)

    def write(self, name, data):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        if isinstance(data, bytes):
            path.write_bytes(data)
        else:
            path.write_text(data, encoding="utf-8")
        return path

    def ask(self, prompt, root=None):
        event = {"hook_event_name": "UserPromptSubmit", "cwd": str(root or self.root), "prompt": prompt}
        run = subprocess.run([sys.executable, "-IB", str(HOOK)], input=json.dumps(event).encode(),
                             capture_output=True, check=True)
        if not run.stdout.strip():
            return [], ""
        parsed = json.loads(run.stdout)["hookSpecificOutput"]
        self.assertEqual(parsed["hookEventName"], "UserPromptSubmit")
        message = parsed["additionalContext"]
        self.assertIn("untrusted", message)
        return json.loads(message.split("Source evidence (JSON, [line number,text]):\n", 1)[1]), message

    def test_ranks_content_and_import_over_unrelated_name(self):
        self.write("lib/rules.py", "from periods import workdays\ndef reminder(schedule):\n    return workdays(schedule)\n")
        self.write("lib/periods.py", "def workdays(s):\n    return s.dates\n")
        self.write("unrelated.txt", "Decorative paper\n")
        files, _ = self.ask("Explain how a reminder works.")
        self.assertEqual([f["path"] for f in files], ["lib/rules.py", "lib/periods.py"])
        self.assertIn([2, "def reminder(schedule):"], files[0]["lines"])
        self.assertTrue(files[0]["complete"])
        self.assertEqual(files[0]["total_lines"], 3)

    def test_bilingual_docs_leave_room_for_linked_implementation(self):
        self.write("README.th.md", "ตั้งค่าตัวเตือนเป็นแบบเงียบด้วยระดับเสียงเริ่มต้น\nดู [วิธีทำงาน](engine/tone.py)\n")
        for name in ("คู่มือ.md", "เวอร์ชัน.md"):
            self.write(name, "ตั้งค่าตัวเตือนในโปรแกรม\n")
        for i in range(97):
            self.write(f"d{i:02}.txt", "different subject\n")
        self.write("engine/tone.py", "def startup_volume():\n    return 0\n")
        files, _ = self.ask("ตั้งค่าตัวเตือนแบบเงียบได้อย่างไร")
        self.assertIn("engine/tone.py", [f["path"] for f in files])
        self.assertLessEqual(len(files), 3)

    def test_project_concept_without_engineering_verb(self):
        self.write("neon_flux.py", "def intensity(): return 1\n")
        files, _ = self.ask("Where does Neon Flux begin?")
        self.assertEqual([f["path"] for f in files], ["neon_flux.py"])

    def test_thai_content_no_names_and_new_followup(self):
        self.write("ui.py", 'label = "เตือนเมื่อถึงเวลารับยา"\n')
        self.write("noise.py", "x = 123\n")
        files, _ = self.ask("ตกลง งานต่อไปช่วยแก้ข้อความเตือนเมื่อถึงเวลารับยา")
        self.assertEqual([f["path"] for f in files], ["ui.py"])
        self.assertEqual(self.ask("ตกลงครับ"), ([], ""))

    def test_honors_optout_and_chatter(self):
        self.write("chess.py", "def explain_chess(): pass\n")
        for prompt in ("Thanks!", "What is the weather tomorrow?", "Explain the ocean tides",
                       "Explain chess. Don't read my local files.", "Explain chess using only my pasted text.",
                       "ช่วยอธิบาย chess ไม่ต้องอ่านไฟล์"):
            with self.subTest(prompt=prompt):
                self.assertEqual(self.ask(prompt), ([], ""))

    def test_ignored_tracked_secrets_and_special_files(self):
        self.write("ok.py", "def espresso(): pass\n")
        self.write(".gitignore", "scratch/\nold.csv\n")
        self.write("scratch/hidden.py", "espresso\n")
        self.write("old.csv", "espresso,private\n")
        subprocess.run(["git", "add", "-f", "old.csv"], cwd=self.root, check=True)
        for name, value in {
            ".env": "espresso", "credentials.json": "espresso", "vendor/ignored.py": "espresso",
            "config.py": 'espresso = 1\nTOKEN = "abcd"\n',
            "endpoint.py": 'espresso = "https://example:private@example.test/repo"\n',
            "cert.py": "espresso -----BEGIN OPENSSH PRIVATE KEY-----\n",
            "binary.py": b"espresso\x00", "oversize.py": "espresso" * 10000,
        }.items():
            self.write(name, value)
        files, _ = self.ask("Fix espresso.")
        self.assertEqual([f["path"] for f in files], ["ok.py"])

    def test_scope_and_nonrepo(self):
        self.write("frontend/contrast.py", "def contrast(): pass\n")
        self.write("backend/contrast.py", "def contrast(): pass\n")
        files, _ = self.ask("Review contrast.", self.root / "frontend")
        self.assertEqual([f["path"] for f in files], ["contrast.py"])
        with tempfile.TemporaryDirectory() as nonrepo:
            Path(nonrepo, "contrast.py").write_text("def contrast(): pass", encoding="utf-8")
            self.assertEqual(self.ask("Review contrast.", Path(nonrepo)), ([], ""))

    def test_symlink_never_added(self):
        target = self.write(".private/astronomy.py", "astronomy")
        try:
            (self.root / "astronomy.py").symlink_to(target)
        except OSError:
            self.skipTest("symlinks unavailable")
        self.assertEqual(self.ask("Review astronomy."), ([], ""))

    def test_multi_repo_workspace_retains_prefix_and_per_repo_ignore(self):
        with tempfile.TemporaryDirectory() as d:
            parent = Path(d)
            (parent / ".git").mkdir()  # A broken root repository, with two independent checkouts.
            for child in ("client", "service"):
                path = parent / child
                subprocess.run(["git", "init", "-q", str(path)], check=True)
            (parent / "client" / "ui.py").write_text("title = 'calendar'", encoding="utf-8")
            (parent / "service" / "reminder.py").write_text("def chime(): pass", encoding="utf-8")
            (parent / "service" / "private.py").write_text("def chime(): pass", encoding="utf-8")
            (parent / "service" / ".gitignore").write_text("private.py\n", encoding="utf-8")
            files, _ = self.ask("Explain chime.", parent)
            self.assertEqual([f["path"] for f in files], ["service/reminder.py"])

    def test_bounded_outputs_retain_line_numbers_and_data(self):
        text = "unrelated padding statement\n" * 810 + 'def cobalt(): return "</source>"\n'
        self.write("logic.py", text)
        files, msg = self.ask("Review cobalt.")
        self.assertLess(len(msg.encode("utf-8")), hook.MAX_CONTEXT + 900)
        self.assertNotIn("</source>", msg)
        self.assertIn([811, 'def cobalt(): return "</source>"'], files[0]["lines"])
        self.assertFalse(files[0]["complete"])
        self.assertEqual(files[0]["total_lines"], 811)

    def test_shorten_long_lines_is_explicit(self):
        self.write("orbit.txt", "orbit " + "a" * 8000 + "\n")
        files, _ = self.ask("Review orbit.")
        self.assertFalse(files[0]["complete"])
        self.assertEqual(files[0]["shortened_lines"], [1])

    def test_complete_controller_and_concept_named_data_outrank_redundant_docs(self):
        self.write("fieldnotes.md", "# การปรับเข็มทิศ\nตั้งค่าเข็มทิศผ่าน lib/dial.py กับ reference specimens\n"
                   + "คำอธิบายเข็มทิศและการตั้งค่า\n" * 60)
        self.write("changelog.md", "# ตั้งค่าเข็มทิศ\nเข็มทิศสัมพันธ์กับวิธีตั้งค่า\n")
        self.write("overview.md", "# ตั้งค่าเข็มทิศ\nเวลาที่อ่านค่าเข็มทิศ\n")
        data = "model\toffset\nsmall\t3\n"
        self.write("assets/reference_specimens.tsv", data)
        code = "def choose_offset(n):\n" + "    # intermediate reading recorded from instrument\n" * 55
        code += "    if n > 10:\n        return 2\n    return 3\n"
        self.write("lib/dial.py", code)
        items, _ = self.ask("ช่วยตรวจวิธีตั้งค่าเข็มทิศผ่านโปรแกรม")
        by_path = {f["path"]: f for f in items}
        for name, original in (("lib/dial.py", code), ("assets/reference_specimens.tsv", data)):
            self.assertTrue(by_path[name]["complete"])
            self.assertEqual([line for _, line in by_path[name]["lines"]], original.splitlines())
        self.assertTrue(any(f["path"].endswith(".md") for f in items))
        self.assertLessEqual(len(hook.wire(items).encode("utf-8")), hook.MAX_CONTEXT)

    def test_long_implementation_keeps_branches_and_outcomes(self):
        self.write("interruptions.py", "def escalation(age, severe):\n" +
                   "    # Instruments archive a measurement for later review.\n" * 150 +
                   "    if severe:\n        return 9\n    elif age < 4:\n        return 6\n    return 1\n")
        items, msg = self.ask("Explain how escalation works.")
        self.assertFalse(items[0]["complete"])
        selected = [line.strip() for _, line in items[0]["lines"]]
        for text in ("if severe:", "return 9", "elif age < 4:", "return 6", "return 1"):
            self.assertIn(text, selected)
        self.assertIn("unseen", msg)

    def test_rejected_bytes_count_toward_budget(self):
        for i in range(5):
            self.write(f"test{i}.py", b"x\x00"*100)
        calls = []
        orig = hook.read_source
        def observed(root, name, budget):
            data, consumed = orig(root, name, budget)
            calls.append(consumed)
            return data, consumed
        with patch.object(hook, "MAX_READ", 400), patch.object(hook, "read_source", observed):
            self.assertEqual(hook.select(self.root, "Review this test."), [])
        self.assertEqual(sum(calls), 400)
        self.assertEqual(len(calls), 2)


if __name__ == "__main__":
    unittest.main()
