"""Offline first-run checks. Exercise the CLI with isolated projects and a loopback fixture."""

from contextlib import contextmanager
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import importlib.util
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import threading
import unittest
from unittest.mock import patch
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "standalone/dada"
SCRIPT = SKILL / "scripts/setup.py"
spec = importlib.util.spec_from_file_location("first_run", SCRIPT)
setup = importlib.util.module_from_spec(spec)
spec.loader.exec_module(setup)


@contextmanager
def server(project):
    calls = []
    items = []
    options = {"state": "ready", "branch": "main", "files": 1, "index_snapshot_id": "test"}

    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass

        def respond(self, data):
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(json.dumps(data).encode())

        def do_GET(self):
            calls.append(self.path)
            self.respond({"projects": items, "config": {"endpoint": "http://127.0.0.1:9999/v1/embeddings"},
                          "embedding_ok": False})

        def do_POST(self):
            data = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
            calls.append(self.path)
            if self.headers.get("X-Local-Search") != "1" or self.headers["Origin"] != "http://" + self.headers["Host"]:
                return self.send_error(403)
            if self.path == "/api/register_private" and not items and data["path"] == str(project):
                items.append(dict(options, id=data["name"], path=str(project), include=data["include"],
                                  exclude=data["exclude"]))
                return self.respond(items[0])
            if not items or data.get("project") != items[0]["id"]:
                return self.send_error(400)
            if self.path == "/api/privacy_status":
                return self.respond(dict(items[0], project=items[0]["id"]))
            if self.path == "/api/project_status":
                return self.respond(dict(items[0], **options))
            if self.path == "/api/search":
                return self.respond({"status": dict(items[0], **options), "results": [{"snippet": "NOT_FOR_OUTPUT"}]})
            self.send_error(404)

    with ThreadingHTTPServer(("127.0.0.1", 0), Handler) as http:
        worker = threading.Thread(target=http.serve_forever, kwargs={"poll_interval": .02}, daemon=True)
        worker.start()
        try:
            yield http.server_port, calls, items, options
        finally:
            http.shutdown()
            worker.join()


class FirstRun(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.home = Path(tmp.name).resolve()
        self.project = self.home / "demo ไทย"
        self.project.mkdir()
        self.skills = self.project / ".agents/skills"
        self.env = dict(os.environ, HOME=str(self.home), USERPROFILE=str(self.home),
                        LOCALAPPDATA=str(self.home / "Local"), GIT_CONFIG_NOSYSTEM="1")
        for name in ("GIT_DIR", "GIT_WORK_TREE", "GIT_COMMON_DIR"):
            self.env.pop(name, None)
        self.bin = self.home / "bin"
        self.bin.mkdir()
        self.env["PATH"] = os.path.dirname(shutil.which("git")) + os.pathsep + str(self.bin)
        subprocess.run(["git", "init", "-q", "-b", "main", "--template=", self.project], env=self.env, check=True)
        self.service = server(self.project)
        self.port, self.calls, self.items, self.options = self.service.__enter__()
        self.addCleanup(self.service.__exit__, None, None, None)

    def cli(self, *args, code=0):
        result = subprocess.run([sys.executable, "-IB", SCRIPT, "--port", str(self.port), *args],
                                env=self.env, cwd=self.home, capture_output=True, timeout=15)
        self.assertEqual(result.returncode, code, (result.stdout, result.stderr))
        self.assertNotIn(b"NOT_FOR_OUTPUT", result.stdout)
        self.assertNotIn(b"Traceback", result.stderr)
        return json.loads(result.stdout) if result.stdout else {}

    def test_bundle(self):
        self.assertEqual(set(setup.contents(SKILL)), setup.FILES)
        text = (SKILL / "SKILL.md").read_text(encoding="utf8")
        self.assertLess(len(text.encode()), 3000)
        self.assertLessEqual(len(text.split()), 323)
        self.assertTrue(text.startswith("---\nname: dada\ndescription: "))
        self.assertIn('version: "' + setup.VERSION + '"', text)
        self.assertEqual(list(SKILL.rglob("SKILL.md")), [SKILL / "SKILL.md"])
        for doc in SKILL.rglob("*.md"):
            for link in re.findall(r"\]\(([^)]+)\)", doc.read_text(encoding="utf8")):
                dest = (doc.parent / link).resolve()
                self.assertIn(SKILL, dest.parents)
                self.assertTrue(dest.is_file(), link)

    def test_default_no_writes(self):
        result = self.cli("--project", self.project)
        self.assertEqual(result["search"]["state"], "unregistered")
        self.assertEqual(result["pilot"], "not-found")
        self.assertEqual(self.calls, ["/api/overview"])
        self.assertFalse(self.skills.exists())

    def test_public_zip(self):
        directory = self.home / "out"
        subprocess.run([sys.executable, "-IB", ROOT / "scripts/package-standalone.py", directory],
                       check=True, stdout=subprocess.PIPE)
        archive = directory / ("dada-" + setup.VERSION + ".zip")
        self.assertEqual(setup.digest(archive.read_bytes()), archive.with_suffix(".zip.sha256").read_text().split()[0])
        with ZipFile(archive) as bundle:
            self.assertEqual(set(bundle.namelist()), {"dada/" + item for item in setup.FILES} |
                             {"README.md", "NOTICE", "LICENSE"})
            self.assertIsNone(bundle.testzip())

    def test_auto_is_explicit_and_repeatable(self):
        rules = self.project / "AGENTS.md"
        original = b"\xef\xbb\xbf# Team\r\nKeep this."
        rules.write_bytes(original)
        other = self.skills / "dada-go"
        other.mkdir(parents=True)
        (other / "SKILL.md").write_bytes(b"leave")
        self.assertEqual(self.cli("--install-to", self.skills)["skill"], "installed")
        self.assertEqual(rules.read_bytes(), original)
        self.assertEqual(self.cli("--install-to", self.skills, "--auto")["auto"], "AGENTS.md")
        saved = rules.read_bytes()
        self.assertTrue(saved.startswith(original))
        repeat = self.cli("--install-to", self.skills, "--auto")
        self.assertEqual(repeat["other_dada_folders"], 1)
        self.assertEqual((repeat["skill"], repeat["auto"]), ("unchanged", "unchanged"))
        self.assertEqual(saved, rules.read_bytes())
        self.assertEqual(saved.count(b"## Dada"), 1)
        self.assertEqual((other / "SKILL.md").read_bytes(), b"leave")
        self.assertEqual(setup.contents(self.skills / "dada"), setup.contents(SKILL))

    def test_claude_scope(self):
        dest = self.project / ".claude/skills"
        self.cli("--install-to", dest, "--auto")
        self.assertIn(".claude/skills/dada/SKILL.md", (self.project / "CLAUDE.local.md").read_text())
        self.assertFalse((self.project / "CLAUDE.md").exists())

    def test_auto_conflict(self):
        rules = self.project / "AGENTS.md"
        rules.write_text("Use dada-go for small changes.")
        self.cli("--install-to", self.skills, "--auto", code=1)
        self.assertFalse(self.skills.exists())
        self.assertEqual(rules.read_text(), "Use dada-go for small changes.")

    def test_unowned_skill_preserved(self):
        dest = self.skills / "dada"
        dest.mkdir(parents=True)
        (dest / "SKILL.md").write_bytes(b"user edits")
        result = self.cli("--install-to", self.skills, "--upgrade", code=1)
        self.assertEqual(result["blocked"], "skill-conflict")
        self.assertEqual((dest / "SKILL.md").read_bytes(), b"user edits")

    def test_home_rule_refused(self):
        self.cli("--install-to", self.home / ".agents/skills", "--auto", code=1)
        self.assertFalse((self.home / "AGENTS.md").exists())

    def install_release(self, version):
        dest = self.skills / "dada"
        tree = f"skill-v{version}:standalone/dada"
        names = subprocess.check_output(["git", "ls-tree", "-r", "--name-only", tree], cwd=ROOT)
        for name in names.decode().splitlines():
            path = dest / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(subprocess.check_output(["git", "show", tree + "/" + name], cwd=ROOT))
        return dest

    def test_upgrade_from_release(self):
        dest = self.install_release("0.0.1")
        before = setup.contents(dest)
        self.cli("--install-to", self.skills, code=1)
        self.cli("--install-to", self.skills, "--upgrade")
        self.assertEqual(setup.contents(self.skills.parent / ".dada-backup-0.0.1"), before)
        self.assertEqual(setup.contents(dest), setup.contents(SKILL))
        self.assertEqual(self.cli("--install-to", self.skills, "--upgrade")["skill"], "unchanged")

    def test_upgrade_from_006(self):
        dest = self.install_release("0.0.6")
        self.cli("--install-to", self.skills, "--upgrade")
        self.assertEqual(setup.contents(dest), setup.contents(SKILL))

    def test_upgrade_from_003(self):
        dest = self.install_release("0.0.3")
        before = setup.contents(dest)
        args = ("--install-to", self.skills, "--upgrade")
        self.assertEqual(self.cli(*args)["skill"], "upgraded-with-backup")
        self.assertEqual(setup.contents(self.skills.parent / ".dada-backup-0.0.3"), before)
        self.assertEqual(setup.contents(dest), setup.contents(SKILL))
        self.assertEqual(self.cli(*args)["skill"], "unchanged")

    def test_upgrade_from_002(self):
        dest = self.install_release("0.0.2")
        before = setup.contents(dest)
        rules = self.project / "AGENTS.md"
        data = setup.RULE.format(path=".agents").encode()
        rules.write_bytes(data)
        self.cli("--install-to", self.skills, code=1)
        args = ("--install-to", self.skills, "--upgrade", "--auto")
        self.assertEqual(self.cli(*args)["skill"], "upgraded-with-backup")
        self.assertEqual(self.cli(*args)["skill"], "unchanged")
        self.assertEqual(rules.read_bytes(), data)
        self.assertEqual(setup.contents(self.skills.parent / ".dada-backup-0.0.2"), before)
        self.assertEqual(setup.contents(dest), setup.contents(SKILL))
        self.assertTrue((dest / "references/review.md").is_file())

    def test_upgrade_keeps_modified_002(self):
        dest = self.install_release("0.0.2")
        with (dest / "references/local.md").open("ab") as handle:
            handle.write(b"local edits")
        before = setup.contents(dest)
        result = self.cli("--install-to", self.skills, "--upgrade", code=1)
        self.assertEqual(result["blocked"], "skill-conflict")
        self.assertEqual(setup.contents(dest), before)
        self.assertFalse((self.skills.parent / ".dada-backup-0.0.2").exists())

    def test_upgrade_keeps_existing_backup(self):
        dest = self.install_release("0.0.2")
        before = setup.contents(dest)
        backup = self.skills.parent / ".dada-backup-0.0.2"
        backup.mkdir()
        (backup / "keep").write_bytes(b"other backup")
        result = self.cli("--install-to", self.skills, "--upgrade", code=1)
        self.assertEqual(result["blocked"], "backup-exists")
        self.assertEqual((backup / "keep").read_bytes(), b"other backup")
        self.assertEqual(setup.contents(dest), before)

    def test_redirect_refused(self):
        external = self.home / "elsewhere"
        external.mkdir()
        self.skills.mkdir(parents=True)
        try:
            (self.skills / "dada").symlink_to(external, target_is_directory=True)
        except OSError:
            if os.name != "nt":
                raise
            subprocess.run(["powershell.exe", "-NoProfile", "-NonInteractive", "-Command",
                            "New-Item -ItemType Junction -Path $env:DADA_LINK -Target $env:DADA_TARGET | Out-Null"],
                           env=dict(os.environ, DADA_LINK=str(self.skills / "dada"), DADA_TARGET=str(external)),
                           check=True, timeout=15)
            self.assertTrue((self.skills / "dada").is_dir())
        self.cli("--install-to", self.skills, code=1)
        self.assertFalse(list(external.iterdir()))

    def test_constraints(self):
        for args in (["--connect"], ["--include", "src/**"], ["--port", "0"], ["--con", "--project", self.project],
                     ["--connect", "--project", self.project, "--include", "/"],
                     ["--connect", "--project", self.project, "--include", " "]):
            self.cli(*args, code=2)
        self.cli("--project", self.home, "--install-to", self.skills, code=1)
        self.assertFalse(self.skills.exists())
        self.assertEqual(self.calls, [])

    def test_connect_once_and_probe_without_model(self):
        args = ["--project", self.project, "--connect", "--include", "src/**", "--exclude", "src/vendor/**"]
        self.assertEqual(self.cli(*args)["search"]["state"], "ready")
        result = self.cli(*args, "--probe", code=2)
        self.assertEqual(result["search"]["probe"], "responded")
        self.assertEqual(self.calls.count("/api/register_private"), 1)
        self.assertEqual(self.items[0]["exclude"], "src/vendor/**")
        self.assertEqual(self.cli(*args, "--exclude", "x", code=1)["blocked"], "existing-scope-differs")

    def test_pause_branch_and_stale(self):
        self.cli("--project", self.project, "--connect")
        args = ("--project", self.project, "--connect", "--wait", "0", "--probe")
        self.options["branch"] = "wrong"
        self.assertEqual(self.cli(*args, code=1)["blocked"], "branch-mismatch")
        self.options["state"] = "paused"
        self.assertEqual(self.cli(*args, code=1)["blocked"], "paused")
        self.options["state"] = "stale"
        self.assertEqual(self.cli(*args, code=2)["search"]["state"], "stale")
        self.assertNotIn("/api/search", self.calls)

    def test_ambiguous_registration(self):
        self.items.extend(dict(self.options, id=key, path=str(self.project)) for key in ("a", "b"))
        result = self.cli("--project", self.project, "--connect", code=1)
        self.assertEqual(result["blocked"], "ambiguous-worktree")
        self.assertNotIn("/api/register_private", self.calls)

    def test_empty_index_is_not_ready(self):
        self.options["files"] = 0
        result = self.cli("--project", self.project, "--connect", "--probe", code=2)
        self.assertEqual(result["search"]["state"], "empty")
        self.assertNotIn("/api/search", self.calls)

    def test_wrong_repository_format_does_not_download(self):
        with patch.object(subprocess, "run") as download:
            with self.assertRaises(setup.Stop):
                setup.provision(self.home / "Search", "pilot", None, False, pilot_repo="https://example.invalid")
            download.assert_not_called()

    def test_transport_offline(self):
        with patch.object(setup, "request", side_effect=ConnectionRefusedError), \
                patch.object(setup, "find_pilot", return_value=None), \
                patch.object(sys, "argv", ["setup.py", "--connect", "--project", str(self.project)]), \
                patch("builtins.print") as printed:
            self.assertEqual(setup.main(), 2)
            self.assertEqual(json.loads(printed.call_args[0][0])["search"]["state"], "unavailable")

    def test_untrusted_binary_never_launched(self):
        bad = self.home / setup.PILOT
        bad.write_bytes(b"wrong")
        self.assertEqual(self.cli("--pilot-exe", bad, "--probe", code=1)["blocked"], "unverified-" + setup.PILOT)

    def test_latest_installer(self):
        def release(tag, digest="sha256:" + "a" * 64):
            name = f"LocalCodeSearch-Setup-{tag[1:]}-win-x64.exe"
            return json.dumps({"tag_name": tag, "assets": [{"name": name, "digest": digest}]})
        with patch.object(setup, "github_cli", return_value="gh"), patch.object(setup, "run") as invoke:
            invoke.return_value = release("v10.0.0")
            self.assertEqual(setup.latest_installer(),
                             ("LocalCodeSearch-Setup-10.0.0-win-x64.exe", "v10.0.0", "a" * 64))
            for bad in (release("v7.3.1"), release("v8.0.0", None), release("v8.0.0-rc1"), "{}", "not json"):
                invoke.return_value = bad
                with self.assertRaises(setup.Stop):
                    setup.latest_installer()

    def test_latest_download_is_verified_before_running(self):
        name = "LocalCodeSearch-Setup-8.0.0-win-x64.exe"
        root = self.home / "Search"
        def download(command, **options):
            (Path(options["cwd"]) / name).write_bytes(b"release")
        def install(command, **options):
            root.mkdir(exist_ok=True)
            (root / setup.LAUNCHER).write_bytes(b"new launcher")
        with patch.dict(setup.SHA256), patch.object(setup, "github_cli", return_value="gh"), \
                patch.object(setup, "running", return_value=False), \
                patch.object(setup.subprocess, "run", side_effect=download), \
                patch.object(setup, "latest_installer") as latest, \
                patch.object(setup, "run", side_effect=install) as invoke:
            latest.return_value = (name, "v8.0.0", "0" * 64)
            with self.assertRaises(setup.Stop):
                setup.provision(root, "search", None, True, setup.SEARCH_REPO)
            with self.assertRaises(setup.Stop):
                setup.provision(root, "search", None, True, "someone/else")
            invoke.assert_not_called()
            latest.return_value = (name, "v8.0.0", setup.digest(b"release"))
            self.assertEqual(setup.provision(root, "search", None, True, setup.SEARCH_REPO)["search"], "installed")
            self.assertEqual(invoke.call_count, 2)
            self.assertEqual(setup.provision(root, "search", None, False)["search"], "unchanged")
            with self.assertRaises(setup.Stop):
                setup.provision(root, "search", None, True)
            self.assertEqual(invoke.call_count, 2)

    def test_package_preflight(self):
        (self.home / setup.INSTALLER).write_bytes(b"unverified installer")
        with patch.object(setup, "run") as invoke:
            with self.assertRaises(setup.Stop):
                setup.provision(self.home / "Search", "both", self.home, True)
            invoke.assert_not_called()
        self.assertFalse((self.home / "Search").exists())

    def test_model_must_answer_correctly(self):
        with patch.object(setup, "checked"), patch.object(setup, "run", side_effect=[
                "sugar-pilot 0.0.1", '{"answer":1}']):
            with self.assertRaises(setup.Stop):
                setup.check_pilot(self.home / setup.PILOT, True)


@unittest.skipUnless(os.name == "nt", "the scoped client uses a protected Windows profile")
class ScopedClient(unittest.TestCase):
    STUB = """
import json, sys
def main():
    sys.stdin.reconfigure(encoding='utf-8'); sys.stdout.reconfigure(encoding='utf-8')
    for line in sys.stdin:
        ask = json.loads(line)
        query = ask['params'].get('arguments', {}).get('query')
        if query == 'broken':
            print('not json', flush=True)
            continue
        tools = [dict(name='hub_search', inputSchema={})]
        text = json.dumps(dict(error='รอให้สำเนาตรงกับ Git (revision_mismatch)') if query == 'refused' else dict(ok=query),
                          ensure_ascii=False)
        print(json.dumps(dict(result={'initialize': dict(serverInfo=dict(version='7.4.4')), 'tools/list': dict(tools=tools)}.get(
            ask['method'], dict(content=[dict(type='text', text=text)], isError=query == 'refused')))), flush=True)
"""

    @classmethod
    def setUpClass(cls):
        cls.home = Path(tempfile.mkdtemp()).resolve()
        cls.addClassCleanup(shutil.rmtree, cls.home, ignore_errors=True)
        subprocess.run([sys.executable, "-m", "venv", "--without-pip", cls.home / "lcs/.venv"], check=True)
        (cls.home / "lcs/search_mcp.py").write_text(cls.STUB, encoding="utf8")
        cls.workspace = cls.home / "agent-test"
        cls.script = cls.workspace / ".agents/skills/dada/scripts/lcs.py"
        shutil.copytree(SKILL, cls.script.parents[1])
        spec = importlib.util.spec_from_file_location("lcs", cls.script)
        client = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(client)
        profile = cls.home / "Local/DadaLCS/agent-test.bin"
        profile.parent.mkdir(parents=True)
        profile.write_bytes(client.protected(json.dumps(dict(
            workspace=str(cls.workspace), key="test", name="Test", role="qa", home=str(cls.home / "lcs"),
            projects=dict(core=str(cls.home)))).encode(), encrypt=True))

    def ask(self, *args, lines=()):
        result = subprocess.run([sys.executable, "-IB", self.script, "core", *args], cwd=self.workspace,
                                input="".join(json.dumps(line) + "\n" for line in lines).encode(), capture_output=True,
                                env=dict(os.environ, LOCALAPPDATA=str(self.home / "Local")), timeout=20)
        self.assertNotIn(b"Traceback", result.stderr)
        return result.returncode, result.stdout.decode("utf8").splitlines(), result.stderr.decode("utf8")

    def test_refusal_says_why_and_keeps_the_session(self):
        search = lambda query: dict(tool="hub_search", query=query)
        code, out, err = self.ask("session", lines=[search("one"), search("refused"), search("two")])
        self.assertEqual((code, err), (0, ""))
        self.assertEqual([json.loads(line) for line in out], [
            dict(ok="one"), dict(error="รอให้สำเนาตรงกับ Git (revision_mismatch)"), dict(ok="two")])

    def test_single_refusal_still_fails(self):
        code, out, err = self.ask("hub_search", '{"query":"refused"}')
        self.assertEqual((code, out), (1, []))
        self.assertIn("(revision_mismatch)", err)

    def test_broken_connection_or_bad_request_stops_the_session(self):
        for bad in (dict(tool="hub_search", query="broken"), dict(tool="unknown"),
                    dict(tool="hub_search", query="x", project="other")):
            code, out, err = self.ask("session", lines=[bad, dict(tool="hub_search", query="after")])
            self.assertEqual((code, out), (1, []))
            self.assertIn("Dada stopped.", err)


if __name__ == "__main__":
    unittest.main(verbosity=2)
