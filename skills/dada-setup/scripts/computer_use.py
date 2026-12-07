#!/usr/bin/env python3
"""Install dada-computer-use and register it as an MCP server in an agent host.

Standard library only, Python 3.8+, Windows / macOS / Linux.
Nothing changes without --yes: without it every command only prints what it would do.

  computer_use.py status
  computer_use.py install [--from FILE] [--tag v0.7.0] [--yes]
  computer_use.py register --host claude|codex|cursor|claude-desktop|openbot [--port 9333] [--yes]
  computer_use.py launch [URL ...] [--port 9333]   (dada's own browser, one tab per site to sign in to once)

Files: binary in ~/.dada/bin (DADA_BIN_DIR to change). Every config file edited gets a
.bak copy first. Never reads or prints keys or tokens.
"""
import argparse, io, json, os, platform, shutil, subprocess, sys, tarfile, tempfile, urllib.request, zipfile
from pathlib import Path

REPO = os.environ.get("DADA_CU_REPO", "79garage/dada-computer-use")
NAME = "dada-computer-use"
EXE = NAME + (".exe" if os.name == "nt" else "")
HOSTS = ["claude", "codex", "cursor", "claude-desktop", "openbot"]


def home():
    return Path(os.environ.get("DADA_HOME_OVERRIDE") or Path.home())


def bin_dir():
    return Path(os.environ.get("DADA_BIN_DIR") or home() / ".dada" / "bin")


def exe_path():
    return bin_dir() / EXE


def asset():
    s = platform.system()
    if s == "Windows":
        return NAME + "-windows-x64.zip"
    if s == "Darwin":
        return NAME + "-macos-universal.tar.gz"
    if s == "Linux" and platform.machine().lower() in ("x86_64", "amd64"):
        return NAME + "-linux-x64.tar.gz"
    return None


def version(exe):
    """Ask the server itself (MCP initialize). None when it does not answer."""
    try:
        p = subprocess.run([str(exe), "mcp"], input='{"jsonrpc":"2.0","id":1,"method":"initialize","params":{}}\n',
                           capture_output=True, text=True, timeout=10)
        for line in p.stdout.splitlines():
            v = json.loads(line).get("result", {}).get("serverInfo", {}).get("version")
            if v:
                return v
    except Exception:
        pass
    return None


# ---------- hosts ----------

def codex_file():
    return Path(os.environ.get("CODEX_HOME") or home() / ".codex") / "config.toml"


def cursor_file():
    return home() / ".cursor" / "mcp.json"


def desktop_file():
    s = platform.system()
    if s == "Windows":
        return Path(os.environ.get("APPDATA") or home() / "AppData" / "Roaming") / "Claude" / "claude_desktop_config.json"
    if s == "Darwin":
        return home() / "Library" / "Application Support" / "Claude" / "claude_desktop_config.json"
    return home() / ".config" / "Claude" / "claude_desktop_config.json"


DENY = ["Post", "Publish", "Send", "Delete", "Remove", "Comment", "Share", "Pay", "Place order",
        "โพสต์", "เผยแพร่", "ส่ง", "ลบ", "แสดงความคิดเห็น", "แชร์", "ชำระเงิน"]


def deny_file():
    return home() / ".dada" / "computer-use-deny.txt"


def server_env(port):
    # Buttons the agent may never press (exact label or "label ..."); the person presses them.
    return {"DADA_CU_CDP": "http://127.0.0.1:%d" % port, "DADA_CU_DENY_FILE": str(deny_file())}


def write_deny():
    f = deny_file()
    if not f.exists():
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text("\n".join(DENY) + "\n", encoding="utf-8")
        print("wrote %s (buttons the agent never presses; edit it as you like)" % f)


def registered(host):
    try:
        if host == "codex":
            f = codex_file()
            return f.exists() and "[mcp_servers.%s]" % NAME in f.read_text(encoding="utf-8")
        if host in ("cursor", "claude-desktop"):
            f = cursor_file() if host == "cursor" else desktop_file()
            return f.exists() and NAME in json.loads(f.read_text(encoding="utf-8") or "{}").get("mcpServers", {})
        if host == "claude":
            if not shutil.which("claude"):
                return None
            return subprocess.run(["claude", "mcp", "get", NAME], capture_output=True, text=True, timeout=20).returncode == 0
    except Exception:
        return None
    return None


def backup(f):
    if f.exists():
        shutil.copy2(f, str(f) + ".bak")


def register(host, port, yes):
    exe = exe_path()
    env = server_env(port)
    if not exe.exists():
        print("not installed yet: run `install` first (%s)" % exe)
        return 1
    if yes:
        write_deny()
    if host == "openbot":
        # OpenBot adds MCP servers in its own app only.
        print("OpenBot: Settings > MCP > Add > This computer (stdio)")
        print("  name: %s\n  command: %s\n  args: mcp" % (NAME, exe))
        for k, v in env.items():
            print("  env: %s=%s" % (k, v))
        print("  then Save and start a new chat")
        return 0
    if registered(host):
        print("%s: already registered, nothing to do" % host)
        return 0
    if host == "claude":
        if not shutil.which("claude"):
            print("claude CLI not found; in Claude Code run: claude mcp add --scope user %s -- \"%s\" mcp" % (NAME, exe))
            return 1
        cmd = ["claude", "mcp", "add", "--scope", "user"] + sum([["-e", "%s=%s" % kv] for kv in env.items()], []) + [NAME, "--", str(exe), "mcp"]
        print("will run: " + " ".join(cmd))
        if yes:
            r = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
            print(r.stdout.strip() or r.stderr.strip())
            return r.returncode
        return 0
    if host == "codex":
        f = codex_file()
        block = '\n[mcp_servers.%s]\ncommand = %s\nargs = ["mcp"]\nenv = { %s }\n' % (
            NAME, json.dumps(str(exe)), ", ".join('%s = %s' % (k, json.dumps(v)) for k, v in env.items()))
        print("will append to %s:%s" % (f, block))
        if yes:
            f.parent.mkdir(parents=True, exist_ok=True)
            backup(f)
            with open(f, "a", encoding="utf-8") as h:
                h.write(block)
            print("done; restart Codex")
        return 0
    f = cursor_file() if host == "cursor" else desktop_file()
    try:
        data = json.loads(f.read_text(encoding="utf-8") or "{}") if f.exists() else {}
    except ValueError:
        print("%s is not valid JSON; not touching it" % f)
        return 1
    data.setdefault("mcpServers", {})[NAME] = {"command": str(exe), "args": ["mcp"], "env": env}
    print("will set mcpServers.%s in %s" % (NAME, f))
    if yes:
        f.parent.mkdir(parents=True, exist_ok=True)
        backup(f)
        f.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
        print("done; restart the app")
    return 0


# ---------- install ----------

def extract(blob, name, dest):
    if name.endswith(".zip"):
        with zipfile.ZipFile(io.BytesIO(blob)) as z:
            member = next(m for m in z.namelist() if m.endswith(EXE))
            dest.write_bytes(z.read(member))
    elif name.endswith((".tar.gz", ".tgz")):
        with tarfile.open(fileobj=io.BytesIO(blob), mode="r:gz") as t:
            member = next(m for m in t.getmembers() if m.isfile() and m.name.endswith(EXE))
            dest.write_bytes(t.extractfile(member).read())
    else:
        dest.write_bytes(blob)


def install(src, tag, yes):
    dest = exe_path()
    if src:
        p = Path(src).expanduser()
        if not p.exists():
            print("no such file: %s" % p)
            return 1
        name, how = p.name, "copy from %s" % p
    else:
        name = asset()
        if not name:
            print("no prebuilt binary for this machine; build it: cargo build --release in %s" % REPO)
            return 1
        url = ("https://github.com/%s/releases/latest/download/%s" % (REPO, name)) if not tag else \
              ("https://github.com/%s/releases/download/%s/%s" % (REPO, tag, name))
        how = "download " + url
    print("will %s\n  -> %s" % (how, dest))
    if not yes:
        return 0
    try:
        blob = p.read_bytes() if src else urllib.request.urlopen(url, timeout=60).read()
    except Exception as e:
        print("download failed (%s). If the repository is private, download the file yourself and use --from FILE." % e)
        return 1
    dest.parent.mkdir(parents=True, exist_ok=True)
    tmp = Path(tempfile.mkdtemp()) / EXE
    try:
        extract(blob, name, tmp)
    except (StopIteration, zipfile.BadZipFile, tarfile.TarError):
        print("no %s inside %s" % (EXE, name))
        return 1
    if os.name != "nt":
        tmp.chmod(0o755)
    shutil.move(str(tmp), str(dest))
    if platform.system() == "Darwin":
        # Ad-hoc signed builds are quarantined when downloaded.
        subprocess.run(["xattr", "-d", "com.apple.quarantine", str(dest)], capture_output=True)
    v = version(dest)
    print("installed %s%s" % (dest, " (v%s)" % v if v else " (does not answer yet)"))
    print("next: register for your agent, then `computer_use.py launch` once and sign in to your sites there")
    return 0


def status():
    exe = exe_path()
    v = version(exe) if exe.exists() else None
    print("binary: %s" % (("%s (v%s)" % (exe, v)) if v else ("%s (not answering)" % exe if exe.exists() else "not installed")))
    for h in HOSTS[:-1]:
        r = registered(h)
        print("%s: %s" % (h, {True: "registered", False: "not registered", None: "unknown (not installed here)"}[r]))
    print("openbot: add in the app (register --host openbot prints the steps)")
    return 0


def launch(urls, port):
    exe = exe_path()
    if not exe.exists():
        print("not installed yet: run `install` first")
        return 1
    e = dict(os.environ, **server_env(port))
    urls = [u if "://" in u else "https://" + u for u in urls]
    return subprocess.run([str(exe), "launch"] + urls, env=e).returncode


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("status")
    i = sub.add_parser("install")
    i.add_argument("--from", dest="src")
    i.add_argument("--tag")
    i.add_argument("--yes", action="store_true")
    r = sub.add_parser("register")
    r.add_argument("--host", required=True, choices=HOSTS)
    r.add_argument("--port", type=int, default=9333, help="browser debug port (not 9222, which an everyday Chrome may hold)")
    r.add_argument("--yes", action="store_true")
    l = sub.add_parser("launch")
    l.add_argument("urls", nargs="*", default=["https://example.com"])
    l.add_argument("--port", type=int, default=9333)
    a = ap.parse_args()
    if a.cmd == "launch":
        return launch(a.urls, a.port)
    if a.cmd == "status":
        return status()
    if a.cmd == "install":
        return install(a.src, a.tag, a.yes)
    return register(a.host, a.port, a.yes)


if __name__ == "__main__":
    sys.exit(main())
