"""Tests for dada-local with a fake model server. No GPU, model or network needed."""

import contextlib
import importlib.util
import io
import json
import os
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
import sys
import tempfile
import threading
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1] / "skills/dada-local/scripts"


def load(name):
    spec = importlib.util.spec_from_file_location(name, ROOT / (name + ".py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


lr = load("local_run")
det = load("detect")


class Fake(BaseHTTPRequestHandler):
    replies = []      # queue of model reply strings
    requests = []     # bodies received

    def log_message(self, *a):
        pass

    def send(self, obj):
        data = json.dumps(obj).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        if self.path == "/api/tags":
            self.send({"models": [{"name": "coder:7b"}]})
        elif self.path == "/v1/models":
            self.send({"data": [{"id": "coder-7b"}]})
        else:
            self.send_error(404)

    def do_POST(self):
        body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        Fake.requests.append((self.path, body))
        text = Fake.replies.pop(0) if Fake.replies else ""
        if self.path == "/api/chat":
            self.send({"message": {"role": "assistant", "content": text}})
        else:
            self.send({"choices": [{"message": {"role": "assistant", "content": text}}]})


def edit(path, search, replace):
    return "FILE: %s\n<<<<<<< SEARCH\n%s=======\n%s>>>>>>> REPLACE\n" % (path, search, replace)


class LocalTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = HTTPServer(("127.0.0.1", 0), Fake)
        cls.port = cls.server.server_address[1]
        threading.Thread(target=cls.server.serve_forever, daemon=True).start()

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()

    def setUp(self):
        Fake.replies, Fake.requests = [], []
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        self.home = self.root / "home"
        self.home.mkdir()
        p = patch.dict(os.environ, {"HOME": str(self.home)})
        p.start()
        self.addCleanup(p.stop)
        (self.root / "calc.py").write_text("def add(a, b):\n    return a - b\n", encoding="utf-8")
        (self.root / "check_calc.py").write_text(
            "from calc import add\nassert add(2, 3) == 5, 'add is wrong'\n", encoding="utf-8")
        self.config("ollama")
        self.ticket = {"goal": "add returns the sum", "files": ["calc.py"],
                       "test": '"%s" check_calc.py' % sys.executable, "examples": ["add(2, 3) == 5"]}

    def config(self, api, url=None, extra=""):
        url = url or "http://127.0.0.1:%d" % self.port
        (self.root / ".dada").mkdir(exist_ok=True)
        (self.root / ".dada/config.md").write_text(
            "local: on\nlocal.url: %s\nlocal.api: %s\nlocal.coder: coder:7b\nlocal.timeout: 10s\n%s"
            % (url, api, extra), encoding="utf-8")

    def go(self, ticket=None):
        return lr.run(ticket or self.ticket, self.root, lr.settings(self.root))

    def calc(self):
        return (self.root / "calc.py").read_text(encoding="utf-8")

    def test_done_first_try_and_num_ctx_sent(self):
        Fake.replies = [edit("calc.py", "    return a - b\n", "    return a + b\n")]
        r = self.go()
        self.assertEqual(r["status"], "done", r)
        self.assertIn("a + b", self.calc())
        path, body = Fake.requests[0]
        self.assertEqual(path, "/api/chat")
        self.assertEqual(body["options"]["num_ctx"], 70000)
        stats = json.loads((self.root / ".dada/local-stats.json").read_text())
        self.assertEqual(stats[-1]["status"], "done")

    def test_retry_gets_full_error_then_passes(self):
        Fake.replies = [edit("calc.py", "    return a - b\n", "    return a * b\n"),
                        edit("calc.py", "    return a * b\n", "    return a + b\n")]
        r = self.go()
        self.assertEqual((r["status"], r["attempts"]), ("done", 2), r)
        self.assertIn("add is wrong", Fake.requests[1][1]["messages"][1]["content"])

    def test_two_failures_restore_file(self):
        Fake.replies = [edit("calc.py", "    return a - b\n", "    return a * b\n"),
                        edit("calc.py", "    return a * b\n", "    return b * a\n")]
        r = self.go()
        self.assertEqual(r["status"], "fallback")
        self.assertTrue(r["reason"].startswith("test:"))
        self.assertIn("a - b", self.calc())

    def test_edit_outside_scope_rejected_and_restored(self):
        Fake.replies = [edit("check_calc.py", "assert add(2, 3) == 5, 'add is wrong'\n", "pass\n")]
        r = self.go()
        self.assertTrue(r["reason"].startswith("scope:"), r)
        self.assertIn("assert", (self.root / "check_calc.py").read_text())

    def test_new_file_removed_on_fallback(self):
        t = dict(self.ticket, files=["calc.py", "util.py"])
        Fake.replies = [edit("util.py", "", "X = 1\n"), edit("util.py", "", "X = 2\n")]
        r = self.go(t)
        self.assertEqual(r["status"], "fallback")
        self.assertFalse((self.root / "util.py").exists())

    def test_server_down(self):
        self.config("ollama", url="http://127.0.0.1:9")
        r = self.go()
        self.assertTrue(r["reason"].startswith("server:"), r)
        self.assertIn("a - b", self.calc())

    def test_openai_compatible(self):
        self.config("openai")
        Fake.replies = ["```\n" + edit("calc.py", "    return a - b\n", "    return a + b\n") + "```"]
        r = self.go()
        self.assertEqual(r["status"], "done", r)
        self.assertEqual(Fake.requests[0][0], "/v1/chat/completions")

    def test_gate_rules(self):
        cases = [
            (dict(self.ticket, test=""), "no test"),
            (dict(self.ticket, files=["a.py", "b.py", "c.py", "d.py"]), "more than"),
            (dict(self.ticket, files=[".env"]), "not allowed"),
            (dict(self.ticket, files=["../outside.py"]), "not allowed"),
            (dict(self.ticket, risk=["money"]), "risk"),
            (dict(self.ticket, do_not_touch=["calc.py"]), "do_not_touch"),
        ]
        for ticket, words in cases:
            r = self.go(ticket)
            self.assertEqual(r["status"], "fallback")
            self.assertIn(words, r["reason"], ticket)
        self.assertEqual(Fake.requests, [])

    def test_secret_and_size_gate(self):
        (self.root / "calc.py").write_text("KEY = 'sk-proj-abcdefghijklmnopqrstuv'\n", encoding="utf-8")
        self.assertIn("secret", self.go()["reason"])
        (self.root / "calc.py").write_text("x = 1\n" * 50000, encoding="utf-8")
        self.assertIn("tokens", self.go()["reason"])
        self.assertEqual(Fake.requests, [])

    def test_off_and_remote_refused(self):
        (self.root / ".dada/config.md").write_text("local: off\n", encoding="utf-8")
        self.assertTrue(self.go()["reason"].startswith("off:"))
        self.config("ollama", url="http://192.168.1.50:11434")
        self.assertTrue(self.go()["reason"].startswith("privacy:"))
        self.assertEqual(Fake.requests, [])

    def test_cli_exit_codes(self):
        Fake.replies = [edit("calc.py", "    return a - b\n", "    return a + b\n")]
        tf = self.root / "t.json"
        tf.write_text(json.dumps(self.ticket), encoding="utf-8")
        with contextlib.redirect_stdout(io.StringIO()) as out:
            self.assertEqual(lr.main([str(tf), "--project", str(self.root)]), 0)
        self.assertEqual(json.loads(out.getvalue())["status"], "done")
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(lr.main([str(self.root / "missing.json")]), 1)

    def test_detect(self):
        found = det.detect("http://127.0.0.1:%d" % self.port, timeout=2)
        self.assertEqual(found[0]["models"], ["coder-7b"])
        self.assertEqual(found[0]["api"], "openai")


if __name__ == "__main__":
    unittest.main()
