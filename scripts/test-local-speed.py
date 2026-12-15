"""Locked acceptance tests for dada-local speed work: health check, stall timeout, parallel tickets,
config compatibility, line ranges and the retry-error tail. Fake local servers only; no model needed.
Written by the orchestrator; the local model must not edit this file."""

import importlib.util
import json
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import sys
import tempfile
import threading
import time
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1] / "skills/dada-local/scripts"
spec = importlib.util.spec_from_file_location("local_run", ROOT / "local_run.py")
lr = importlib.util.module_from_spec(spec)
spec.loader.exec_module(lr)


def edit(path, search, replace):
    return "FILE: %s\n<<<<<<< SEARCH\n%s=======\n%s>>>>>>> REPLACE\n" % (path, search, replace)


class Fake(BaseHTTPRequestHandler):
    """One fake model server per port. mode: 'json' (non-streaming), 'stream', 'stall' (headers, then silence),
    'slow' (streams a little, then silence)."""
    state = {}  # port -> dict(replies=[], requests=[], mode='json', delay=0)

    def log_message(self, *a):
        pass

    @property
    def st(self):
        return Fake.state[self.server.server_address[1]]

    def do_GET(self):
        if self.path in ("/api/tags", "/v1/models"):
            data = json.dumps({"models": [{"name": "coder"}], "data": [{"id": "coder"}]}).encode()
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)
        else:
            self.send_error(404)

    def do_POST(self):
        st = self.st
        body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        st["requests"].append((self.path, body, time.time()))
        if st["delay"]:
            time.sleep(st["delay"])
        text = st["replies"].pop(0) if st["replies"] else ""
        ollama = self.path == "/api/chat"
        if st["mode"] == "json" or not body.get("stream"):
            obj = {"message": {"role": "assistant", "content": text}} if ollama else \
                  {"choices": [{"message": {"role": "assistant", "content": text}}]}
            data = json.dumps(obj).encode()
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)
            return
        self.send_response(200)
        self.send_header("Content-Type", "text/event-stream" if not ollama else "application/x-ndjson")
        self.end_headers()
        try:
            if st["mode"] in ("stall",):
                time.sleep(st.get("silence", 5))
                return
            pieces = [text[i:i + 7] for i in range(0, len(text), 7)] or [""]
            for n, piece in enumerate(pieces):
                if ollama:
                    line = json.dumps({"message": {"role": "assistant", "content": piece}, "done": False}) + "\n"
                else:
                    line = "data: " + json.dumps({"choices": [{"delta": {"content": piece}}]}) + "\n\n"
                self.wfile.write(line.encode())
                self.wfile.flush()
                if st["mode"] == "slow" and n == 0:
                    time.sleep(st.get("silence", 5))
                    return
            if ollama:
                self.wfile.write((json.dumps({"message": {"role": "assistant", "content": ""}, "done": True}) + "\n").encode())
            else:
                self.wfile.write(b"data: [DONE]\n\n")
            self.wfile.flush()
        except OSError:
            pass


class SpeedTests(unittest.TestCase):
    servers = []

    def start_server(self, **kw):
        srv = ThreadingHTTPServer(("127.0.0.1", 0), Fake)
        port = srv.server_address[1]
        Fake.state[port] = dict(replies=[], requests=[], mode="json", delay=0, silence=5)
        Fake.state[port].update(kw)
        threading.Thread(target=srv.serve_forever, daemon=True).start()
        self.servers.append(srv)
        return port

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        home = self.root / "home"
        home.mkdir()
        p = patch.dict(os.environ, {"HOME": str(home), "USERPROFILE": str(home)})
        p.start()
        self.addCleanup(p.stop)
        (self.root / "calc.py").write_text("def add(a, b):\n    return a - b\n", encoding="utf-8")
        (self.root / "mul.py").write_text("def mul(a, b):\n    return a + b\n", encoding="utf-8")
        (self.root / "check_calc.py").write_text("from calc import add\nassert add(2, 3) == 5, 'add is wrong'\n", encoding="utf-8")
        (self.root / "check_mul.py").write_text("from mul import mul\nassert mul(2, 3) == 6, 'mul is wrong'\n", encoding="utf-8")
        self.t_add = {"goal": "add returns the sum", "files": ["calc.py"],
                      "test": '"%s" check_calc.py' % sys.executable, "examples": ["add(2, 3) == 5"]}
        self.t_mul = {"goal": "mul returns the product", "files": ["mul.py"],
                      "test": '"%s" check_mul.py' % sys.executable, "examples": ["mul(2, 3) == 6"]}

    def tearDown(self):
        for s in self.servers:
            s.shutdown()
            s.server_close()
        self.servers = []

    def config(self, text):
        (self.root / ".dada").mkdir(exist_ok=True)
        (self.root / ".dada/config.md").write_text(text, encoding="utf-8")

    def one(self, port, api="openai", extra=""):
        self.config("local: on\nlocal.url: http://127.0.0.1:%d\nlocal.api: %s\nlocal.coder: coder\n%s" % (port, api, extra))

    def go(self, ticket=None):
        return lr.run(ticket or self.t_add, self.root, lr.settings(self.root))

    # --- config compatibility -------------------------------------------------
    def test_old_config_still_works_and_new_defaults(self):
        port = self.start_server(replies=[edit("calc.py", "    return a - b\n", "    return a + b\n")])
        self.one(port, "ollama", "local.timeout: 10s\n")
        s = lr.settings(self.root)
        self.assertEqual(s["url"], "http://127.0.0.1:%d" % port)
        self.assertLessEqual(lr.number(s["context"], "tokens"), 32000, "default local.context must be below 70k")
        r = self.go()
        self.assertEqual(r["status"], "done", r)

    def test_explicit_context_in_config_wins(self):
        port = self.start_server(replies=[edit("calc.py", "    return a - b\n", "    return a + b\n")])
        self.one(port, "ollama", "local.context: 70k\n")
        self.assertEqual(self.go()["status"], "done")
        body = Fake.state[port]["requests"][0][1]
        self.assertEqual(body["options"]["num_ctx"], 70000)

    # --- health check ---------------------------------------------------------
    def test_health_check_failure_falls_back_fast_without_model_call(self):
        self.config("local: on\nlocal.url: http://127.0.0.1:9\nlocal.coder: coder\n")
        t = time.time()
        r = self.go()
        self.assertEqual(r["status"], "fallback")
        self.assertTrue(r["reason"].startswith("server:"), r)
        self.assertIn("health", r["reason"].lower(), r)
        self.assertLess(time.time() - t, 6)
        self.assertIn("a - b", (self.root / "calc.py").read_text())

    # --- streaming and stall --------------------------------------------------
    def test_streaming_reply_is_assembled(self):
        for api in ("openai", "ollama"):
            (self.root / "calc.py").write_text("def add(a, b):\n    return a - b\n", encoding="utf-8")
            port = self.start_server(mode="stream", replies=[edit("calc.py", "    return a - b\n", "    return a + b\n")])
            self.one(port, api)
            r = self.go()
            self.assertEqual(r["status"], "done", (api, r))
            self.assertTrue(Fake.state[port]["requests"][0][1].get("stream"), "request must ask for streaming")

    def test_non_streaming_server_still_works(self):
        port = self.start_server(mode="json", replies=[edit("calc.py", "    return a - b\n", "    return a + b\n")])
        self.one(port, "openai")
        self.assertEqual(self.go()["status"], "done")

    def test_stall_timeout_stops_a_silent_stream(self):
        port = self.start_server(mode="stall", silence=8)
        self.one(port, "openai", "local.stall: 1s\nlocal.timeout: 60s\n")
        t = time.time()
        r = self.go()
        took = time.time() - t
        self.assertEqual(r["status"], "fallback", r)
        self.assertTrue(r["reason"].startswith("server:"), r)
        self.assertIn("stall", r["reason"].lower(), r)
        self.assertLess(took, 6, "stall must end well before the fixed timeout")
        self.assertIn("a - b", (self.root / "calc.py").read_text())

    # --- retry error tail -----------------------------------------------------
    def test_retry_error_is_trimmed_to_the_tail(self):
        noisy = self.root / "noisy_check.py"
        noisy.write_text("print('NOISE-START ' + 'x' * 20000)\nfrom calc import add\nassert add(2, 3) == 5, 'TAIL-MARKER'\n",
                         encoding="utf-8")
        port = self.start_server(replies=[edit("calc.py", "    return a - b\n", "    return a * b\n"),
                                          edit("calc.py", "    return a * b\n", "    return a + b\n")])
        self.one(port)
        r = self.go(dict(self.t_add, test='"%s" noisy_check.py' % sys.executable))
        self.assertEqual((r["status"], r["attempts"]), ("done", 2), r)
        retry = json.dumps(Fake.state[port]["requests"][1][1])
        self.assertIn("TAIL-MARKER", retry)
        self.assertNotIn("NOISE-START", retry)

    # --- line ranges ----------------------------------------------------------
    def big_file(self):
        lines = ["# filler %d\n" % i for i in range(1, 401)]
        lines[9] = "TOP_MARKER = 1\n"
        lines[199] = "def add(a, b):\n"
        lines[200] = "    return a - b\n"
        lines[389] = "BOTTOM_MARKER = 2\n"
        (self.root / "calc.py").write_text("".join(lines), encoding="utf-8")

    def test_ranges_send_only_those_lines(self):
        self.big_file()
        port = self.start_server(replies=[edit("calc.py", "    return a - b\n", "    return a + b\n")])
        self.one(port)
        r = self.go(dict(self.t_add, ranges={"calc.py": "190-210"}))
        self.assertEqual(r["status"], "done", r)
        sent = json.dumps(Fake.state[port]["requests"][0][1])
        self.assertIn("return a - b", sent)
        self.assertNotIn("TOP_MARKER", sent)
        self.assertNotIn("BOTTOM_MARKER", sent)
        text = (self.root / "calc.py").read_text()
        self.assertIn("TOP_MARKER", text)
        self.assertIn("BOTTOM_MARKER", text)
        self.assertIn("return a + b", text)

    # --- parallel tickets -----------------------------------------------------
    def test_parallel_tickets_use_two_endpoints_at_once(self):
        a = self.start_server(delay=1.5, replies=[edit("calc.py", "    return a - b\n", "    return a + b\n")])
        b = self.start_server(delay=1.5, replies=[edit("mul.py", "    return a + b\n", "    return a * b\n")])
        self.config("local: on\nlocal.url: http://127.0.0.1:%d\nlocal.endpoints: http://127.0.0.1:%d\nlocal.coder: coder\n" % (a, b))
        t = time.time()
        results = lr.run_many([self.t_add, self.t_mul], self.root, lr.settings(self.root))
        took = time.time() - t
        self.assertEqual([r["status"] for r in results], ["done", "done"], results)
        self.assertLess(took, 2.8, "two independent tickets on two endpoints should overlap")
        self.assertEqual(len(Fake.state[a]["requests"]), 1)
        self.assertEqual(len(Fake.state[b]["requests"]), 1)

    def test_parallel_overlapping_files_are_serialized(self):
        a = self.start_server(replies=[edit("calc.py", "    return a - b\n", "    return a + b\n")])
        b = self.start_server(replies=[])
        self.config("local: on\nlocal.url: http://127.0.0.1:%d\nlocal.endpoints: http://127.0.0.1:%d\nlocal.coder: coder\n" % (a, b))
        same = dict(self.t_add, goal="same file again")
        results = lr.run_many([self.t_add, same], self.root, lr.settings(self.root))
        self.assertEqual(results[0]["status"], "done", results)
        self.assertEqual(len(Fake.state[b]["requests"]), 0, "a ticket sharing files must not run beside the first")

    def test_parallel_unhealthy_endpoint_is_skipped(self):
        a = self.start_server(replies=[edit("calc.py", "    return a - b\n", "    return a + b\n"),
                                       edit("mul.py", "    return a + b\n", "    return a * b\n")])
        self.config("local: on\nlocal.url: http://127.0.0.1:%d\nlocal.endpoints: http://127.0.0.1:9\nlocal.coder: coder\n" % a)
        results = lr.run_many([self.t_add, self.t_mul], self.root, lr.settings(self.root))
        self.assertEqual([r["status"] for r in results], ["done", "done"], results)



import socket
import subprocess


def free_port():
    s = socket.socket()
    s.bind(("127.0.0.1", 0))
    port = s.getsockname()[1]
    s.close()
    return port


class ExtraSpeedTests(unittest.TestCase):
    """Extra locked tests: CLI with several tickets, gate safety with ranges, deadlock and stats under parallel runs."""
    servers = []
    start_server = SpeedTests.start_server
    setUp = SpeedTests.setUp
    tearDown = SpeedTests.tearDown
    config = SpeedTests.config
    one = SpeedTests.one
    go = SpeedTests.go
    big_file = SpeedTests.big_file

    def test_cli_multiple_tickets_prints_list_and_exit_2_when_servers_down(self):
        self.config("local: on\nlocal.url: http://127.0.0.1:%d\nlocal.endpoints: http://127.0.0.1:%d\nlocal.coder: coder\n"
                    % (free_port(), free_port()))
        paths = []
        for n in range(2):
            p = self.root / ("t%d.json" % n)
            p.write_text(json.dumps(self.t_add), encoding="utf-8")
            paths.append(str(p))
        out = subprocess.run([sys.executable, "-B", str(ROOT / "local_run.py")] + paths + ["--project", str(self.root)],
                             capture_output=True, text=True, timeout=60)
        self.assertEqual(out.returncode, 2, out.stdout + out.stderr)
        results = json.loads(out.stdout)
        self.assertEqual(len(results), 2)
        for r in results:
            self.assertEqual(r["status"], "fallback", r)
            self.assertIn("health", r["reason"].lower(), r)
        self.assertIn("a - b", (self.root / "calc.py").read_text())
        stats = json.loads((self.root / ".dada/local-stats.json").read_text(encoding="utf-8"))
        self.assertEqual(len(stats), 2)

    def test_cli_single_ticket_keeps_old_output_shape(self):
        self.config("local: on\nlocal.url: http://127.0.0.1:%d\nlocal.coder: coder\n" % free_port())
        p = self.root / "t.json"
        p.write_text(json.dumps(self.t_add), encoding="utf-8")
        out = subprocess.run([sys.executable, "-B", str(ROOT / "local_run.py"), str(p), "--project", str(self.root)],
                             capture_output=True, text=True, timeout=60)
        self.assertEqual(out.returncode, 2, out.stdout + out.stderr)
        self.assertIsInstance(json.loads(out.stdout), dict)

    def test_ranges_do_not_bypass_the_context_gate(self):
        self.big_file()
        port = self.start_server(replies=[])
        self.one(port, "openai", "local.context: 500\n")
        r = self.go(dict(self.t_add, ranges={"calc.py": "199-201"}))
        self.assertEqual(r["status"], "fallback", r)
        self.assertTrue(r["reason"].startswith("gate:"), r)
        self.assertEqual(Fake.state[port]["requests"], [], "a gated ticket must not reach the model")

    def test_parallel_same_files_in_different_order_do_not_deadlock(self):
        a = self.start_server(replies=[])
        b = self.start_server(replies=[])
        self.config("local: on\nlocal.url: http://127.0.0.1:%d\nlocal.endpoints: http://127.0.0.1:%d\nlocal.coder: coder\n" % (a, b))
        t1 = dict(self.t_add, files=["calc.py", "mul.py"])
        t2 = dict(self.t_add, files=["mul.py", "calc.py"], goal="same files reversed")
        box = {}
        th = threading.Thread(target=lambda: box.setdefault("r", lr.run_many([t1, t2], self.root, lr.settings(self.root))),
                              daemon=True)
        th.start()
        th.join(40)
        self.assertFalse(th.is_alive(), "run_many deadlocked on overlapping files listed in a different order")
        self.assertEqual(len(box["r"]), 2)

    def test_parallel_overlapping_later_ticket_sees_earlier_result(self):
        # ticket 2 edits the same file as ticket 1 and must run after it, so it searches the text ticket 1 wrote
        a = self.start_server(replies=[edit("calc.py", "    return a - b\n", "    return a + b\n"),
                                       edit("calc.py", "    return a + b\n", "    return a + b  # second\n")])
        b = self.start_server(replies=[])
        self.config("local: on\nlocal.url: http://127.0.0.1:%d\nlocal.endpoints: http://127.0.0.1:%d\nlocal.coder: coder\n" % (a, b))
        second = dict(self.t_add, goal="mark the sum")
        results = lr.run_many([self.t_add, second], self.root, lr.settings(self.root))
        self.assertEqual(results[0]["status"], "done", results)
        self.assertEqual(len(Fake.state[b]["requests"]), 0, "a ticket sharing files must not run beside the first")

    def test_parallel_stats_keep_every_ticket(self):
        ports = [self.start_server(replies=[]) for _ in range(3)]
        self.config("local: on\nlocal.url: http://127.0.0.1:%d\nlocal.endpoints: http://127.0.0.1:%d,http://127.0.0.1:%d\nlocal.coder: coder\n" % tuple(ports))
        tickets = []
        for n in range(6):
            name = "f%d.py" % n
            (self.root / name).write_text("x = 1\n", encoding="utf-8")
            tickets.append(dict(self.t_add, files=[name], test="exit 1"))
        results = lr.run_many(tickets, self.root, lr.settings(self.root))
        self.assertEqual(len(results), 6)
        self.assertTrue(all(r is not None for r in results), results)
        stats = json.loads((self.root / ".dada/local-stats.json").read_text(encoding="utf-8"))
        self.assertEqual(len(stats), 6, "every parallel ticket must be recorded")



if __name__ == "__main__":
    unittest.main()
