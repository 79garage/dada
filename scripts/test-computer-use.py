#!/usr/bin/env python3
"""Tests for skills/dada-setup/scripts/computer_use.py in a temporary home. No network."""
import io, json, os, subprocess, sys, tarfile, tempfile, zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPT = ROOT / "skills" / "dada-setup" / "scripts" / "computer_use.py"
EXE = "dada-computer-use" + (".exe" if os.name == "nt" else "")
fails = 0


def check(name, ok, info=""):
    global fails
    print(("PASS " if ok else "FAIL ") + name)
    if not ok:
        fails += 1
        print("  " + str(info)[:800])


home = Path(tempfile.mkdtemp(prefix="dada-cu-home-"))
env = dict(os.environ, DADA_HOME_OVERRIDE=str(home), HOME=str(home), USERPROFILE=str(home), APPDATA=str(home / "AppData"),
           CODEX_HOME=str(home / ".codex"), PATH=os.environ.get("PATH", ""))
env.pop("DADA_BIN_DIR", None)


def run(*args):
    r = subprocess.run([sys.executable, "-I", str(SCRIPT)] + list(args), env=env, capture_output=True, text=True, timeout=60)
    return r.returncode, r.stdout + r.stderr


# A fake binary that answers MCP initialize like the real server.
src = Path(tempfile.mkdtemp()) / EXE
if os.name == "nt":
    # Windows: a real .exe is needed to run; use the Python launcher via a tiny .exe is not possible,
    # so only the copy/registration paths are checked there.
    src.write_bytes(b"MZ fake")
else:
    src.write_text("#!/bin/sh\nread l\necho '{\"jsonrpc\":\"2.0\",\"id\":1,\"result\":{\"serverInfo\":{\"name\":\"dada-computer-use\",\"version\":\"9.9.9\"}}}'\n")
pkg = src.parent / "dada-computer-use-test.tar.gz"
with tarfile.open(pkg, "w:gz") as t:
    t.add(src, arcname=EXE)
zpkg = src.parent / "dada-computer-use-test.zip"
with zipfile.ZipFile(zpkg, "w") as z:
    z.write(src, arcname=EXE)

c, o = run("status")
check("status: nothing installed", c == 0 and "not installed" in o, o)
c, o = run("register", "--host", "cursor")
check("register before install says to install first", c == 1 and "install" in o, o)
c, o = run("install", "--from", str(pkg))
binp = home / ".dada" / "bin" / EXE
check("install without --yes only prints the plan", c == 0 and "will copy" in o and not binp.exists(), o)
c, o = run("install", "--from", str(pkg), "--yes")
check("install --from tar.gz", c == 0 and binp.exists(), o)
if os.name != "nt":
    check("installed binary answers with its version", "v9.9.9" in o, o)
c, o = run("install", "--from", str(zpkg), "--yes")
check("install --from zip", c == 0 and binp.exists(), o)
c, o = run("install", "--from", str(home / "missing.zip"), "--yes")
check("install from a missing file fails cleanly", c == 1 and "no such file" in o, o)

cur = home / ".cursor" / "mcp.json"
cur.parent.mkdir(parents=True)
cur.write_text(json.dumps({"mcpServers": {"other": {"command": "x"}}}))
c, o = run("register", "--host", "cursor")
check("register dry run changes nothing", c == 0 and "will set" in o and "dada-computer-use" not in cur.read_text(), o)
c, o = run("register", "--host", "cursor", "--yes")
d = json.loads(cur.read_text())
s = d["mcpServers"].get("dada-computer-use", {})
check("cursor: added, other servers kept, backup made", c == 0 and "other" in d["mcpServers"] and s.get("args") == ["mcp"]
      and Path(str(cur) + ".bak").exists(), o)
check("default port is 9333, never 9222", s.get("env", {}).get("DADA_CU_CDP") == "http://127.0.0.1:9333", s)
deny = home / ".dada" / "computer-use-deny.txt"
check("deny list written and used", deny.exists() and "โพสต์" in deny.read_text(encoding="utf-8") and s["env"].get("DADA_CU_DENY_FILE") == str(deny), s)
c, o = run("register", "--host", "cursor", "--yes")
check("register again is a no-op", c == 0 and "already registered" in o, o)

cx = home / ".codex" / "config.toml"
cx.parent.mkdir(parents=True)
cx.write_text('model = "x"\n')
c, o = run("register", "--host", "codex", "--yes", "--port", "9444")
t = cx.read_text()
check("codex: section appended, old content kept", c == 0 and t.startswith('model = "x"') and "[mcp_servers.dada-computer-use]" in t
      and 'args = ["mcp"]' in t and "9444" in t, t)
c, o = run("register", "--host", "codex", "--yes")
check("codex: no duplicate section", cx.read_text().count("[mcp_servers.dada-computer-use]") == 1, cx.read_text())

c, o = run("register", "--host", "claude-desktop", "--yes")
check("claude desktop config written", c == 0 and "done" in o, o)
bad = home / ".cursor" / "mcp.json"
bad.write_text("{not json")
c, o = run("register", "--host", "cursor", "--yes")
check("invalid JSON is left untouched", c == 1 and bad.read_text() == "{not json", o)
c, o = run("register", "--host", "openbot")
check("openbot prints the app steps", c == 0 and "This computer" in o and "args: mcp" in o, o)
c, o = run("status")
check("status lists hosts", c == 0 and "codex: registered" in o, o)
check("no secrets or tokens printed", "token" not in o.lower() and "key" not in o.lower(), o)

c, o = run("launch", "--help")
check("launch command takes several sites", c == 0 and "--port" in o and "URLS" in o.upper(), o)
print("%d failed" % fails if fails else "all computer_use tests passed")
sys.exit(1 if fails else 0)
