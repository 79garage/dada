"""First run for one Dada skill. No installs, model requests or registration by default."""

import argparse
from contextlib import closing, ExitStack
import hashlib
import http.client
import json
import os
from pathlib import Path
import re
import shutil
import socket
import stat
import subprocess
import sys
import tempfile
import time
from zipfile import ZipFile, BadZipFile


SKILL = Path(__file__).resolve().parents[1]
VERSION = "0.0.7"
RULE = ("## Dada\n\n"
        "- For software work in this workspace, including reviews, use the installed "
        "`dada` skill before reading code or making changes. If a Skill tool is available, "
        "invoke `dada` with it. Otherwise read `{path}/skills/dada/SKILL.md`. "
        "Skip this rule for unrelated questions and setup itself.\n")
FILES = {"SKILL.md", "references/local.md", "references/review.md", "references/setup.md", "scripts/setup.py", "scripts/lcs.py"}
PREVIOUS = {
    "0.0.6": {
        "references/local.md": "0bcc6f6326b9bc58666e81cb5ffca1baa148d536b9b7ac880be6c90171a20906",
        "references/review.md": "9d0c4b5d09a704620fd701f221dac530a0c542748a9f69d09fb93fa58424bc98",
        "references/setup.md": "bd0811fe25140afc002f9c341fadf6df3516ea532b1a8a5ce18e1db09ef1f07e",
        "scripts/lcs.py": "e16dfcc2ecbe7575ac5b228e50bb1b251f565bc104b3970ff3de009c0f8f9622",
        "scripts/setup.py": "fbb28d48cda788598af14554db7b7330adb75686d0c9fd9c94383f55ee490b64",
        "SKILL.md": "2e9eca8173ed0499531f2ea4ed179e693d338167c1d5800b39daf918a54ccc02",
    },
    "0.0.5": {
        "references/local.md": "46a359536bb182e3a2b75c4f548748e92dd968eccf31f41eb1c96166dfb259bb",
        "references/review.md": "9d0c4b5d09a704620fd701f221dac530a0c542748a9f69d09fb93fa58424bc98",
        "references/setup.md": "5b3056091046f57c3bef6c97229a523a494c3389a516de1e76e0a050e27977e2",
        "scripts/lcs.py": "2667a0f0fb1f8288a8665934ee18b402561c1ddcbf75162299460353e576bc72",
        "scripts/setup.py": "8d0e1800aed27d505e4d31eedaf6e602e41dfa239e1352fc6ebd8780eba0b3b3",
        "SKILL.md": "2323deaac858db7075ea8184faf5aa2678e8fa34c4a11a7dde0a94f524b8b339"
},
    "0.0.4": {
        "SKILL.md": "6e31ed972b9f8aa701a08fafc1d75c0728103c996aaab961c7a337d1afcfe0ba",
        "references/local.md": "11ec3a633d6a12aaed7f3a066c40cebcd7bf9a58b7db94b7b7e930cc813e1078",
        "references/review.md": "9d0c4b5d09a704620fd701f221dac530a0c542748a9f69d09fb93fa58424bc98",
        "references/setup.md": "155e26bad9debdabe52e33b3b80544ed7fce754122957f905379c87de4a483c7",
        "scripts/setup.py": "61d2c6005baf0d2edd849d3830160aea2f81e5bf2d7967d4835ae932a5e69c9b"
},
    "0.0.1": {
        "SKILL.md": "7b9ec44eb7f26cccd2a8554e69f77bf6fab4f22543c72c06ede83327f7365316",
        "references/local.md": "ac2650e6a2591d22e41a5ec42a1e9bc84242ff19a5234afcda9afc3fae3504cb",
    },
    "0.0.2": {
        "SKILL.md": "dd2620ed78597a51ee3c18b6bd8c538aad11deadcba0257cecdc8c0fa9e8e0d8",
        "references/local.md": "c4cc72d46fef161d2c3316cb90e9db260026c7325a9367577c6baef627bac70d",
        "references/setup.md": "3651f9fd33d5b47f19282bf24a9343913ee22eec6b87f9326b2424c2aac2317f",
        "scripts/setup.py": "3bf547c9e656120fe030c7d0b1a5b2c0b904bcba132bb8e2e5ddcec7a4cb4fef",
    },
    "0.0.3": {
        "references/local.md": "c4cc72d46fef161d2c3316cb90e9db260026c7325a9367577c6baef627bac70d",
        "references/review.md": "e062db0415a0986e8c79127a88186a08ded171d830033d7221b9f5730a323398",
        "references/setup.md": "26292c39cf972e5969cdabcc889b7cea45944cd079092cfdec9d1f272a9e4ba9",
        "scripts/setup.py": "c4df29c0236147924b1edb473ed2fda4d07f7db0ee884327083c235f231342fb",
        "SKILL.md": "196a53e0b3199edb781a473c59dcf3f3f42ce1012ac0a7dc785fa0bb09e69e66",
    },
}
SEARCH_REPO = "79garage/local-code-search"
INSTALLER = "LocalCodeSearch-Setup-7.3.2-win-x64.exe"  # offline kit; downloads use the latest release
PILOT_ZIP = "SugarBot-Pilot-0.0.1-win-x64.zip"
LAUNCHER = "LocalCodeSearch.exe"
PILOT = "sugar-pilot.exe"
SHA256 = {
    INSTALLER: "7820031fc4c6885771d7b79091adba73df325e4a2bcec301e0b7323377a06943",
    LAUNCHER: "0b5eefea566b02106c56756779ca798454de25f04b87cc34fcdd800548b5e303",
    PILOT_ZIP: "72b5b05e37961f16a75382165be751107536675142c48d22c059061be36ccc79",
    PILOT: "db557eae5fb2a75c8eeb953bbc6f4b8794c1682af3055c0c6f0ec916771b0001",
}


class Stop(Exception):
    """Only fixed, non-sensitive messages may be printed."""


def require(condition, reason):
    if not condition:
        raise Stop(reason)


def plain(path):
    path = path.absolute()
    require(not path.drive.startswith("\\\\") and ".." not in path.parts, "use-local-absolute-path")
    for item in reversed([path, *path.parents]):
        try:
            info = item.lstat()
        except FileNotFoundError:
            break
        redirected = getattr(info, "st_file_attributes", 0) & getattr(stat, "FILE_ATTRIBUTE_REPARSE_POINT", 0x400)
        require(not stat.S_ISLNK(info.st_mode) and not redirected, "redirected-path")
    return path


def digest(data):
    return hashlib.sha256(data).hexdigest()


def contents(root):
    result = {}
    for child in root.iterdir():
        plain(child)
        if child.is_dir():
            require(child.name in {"references", "scripts"}, "skill-conflict")
            for entry in child.iterdir():
                require(plain(entry).is_file(), "skill-conflict")
                result[entry.relative_to(root).as_posix()] = entry
        else:
            require(child.is_file(), "skill-conflict")
            result[child.name] = child
    require(set(result) <= FILES, "skill-conflict")
    return {key: digest(path.read_bytes()) for key, path in result.items()}


def install_skill(directory, upgrade):
    source = contents(SKILL)
    require(set(source) == FILES, "incomplete-bundle")
    destination = plain(directory / "dada")
    backup = None
    if destination.exists():
        require(destination.is_dir(), "skill-conflict")
        current = contents(destination)
        if current == source:
            return "unchanged"
        version = next((v for v, files in PREVIOUS.items() if current == files), None)
        require(upgrade and version, "skill-conflict")
        if version == "0.0.1":
            require(not (destination / "scripts").exists(), "skill-conflict")
        backup = plain(destination.parent.parent / f".dada-backup-{version}")
        require(not backup.exists(), "backup-exists")
    destination.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=destination.parent, prefix=".dada-stage-") as folder:
        staged = Path(folder) / "dada"
        for relative in source:
            path = staged / relative
            path.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(SKILL / relative, path)
        require(contents(staged) == source, "copy-failed")
        if backup:
            require(contents(destination) == current, "skill-changed")
            destination.rename(backup)
        try:
            require(not destination.exists(), "skill-conflict")
            staged.rename(destination)
        except (OSError, Stop):
            if backup and not destination.exists():
                backup.rename(destination)
            raise
    return "upgraded-with-backup" if backup else "installed"


def auto_rule(directory):
    scope = plain(directory).parent
    host = {".claude": "CLAUDE.local.md", ".agents": "AGENTS.md"}
    require(directory.name == "skills" and scope.name in host and
            scope.parent not in (Path.home(), Path(scope.anchor)) and scope.parent.is_dir(),
            "auto-needs-workspace-skills")
    path = plain(scope.parent / host[scope.name])
    prefix = b""
    if path.exists():
        require(path.is_file() and path.stat().st_nlink == 1 and path.stat().st_size < 262144,
                "check-instructions-file")
        prefix = path.read_bytes()
    text = prefix.decode("utf-8-sig")
    rule = RULE.format(path=scope.name)
    if rule in text.replace("\r\n", "\n"):
        return path, prefix, b""
    require(not re.search(r"(?i)\bdada\b", text), "existing-dada-instructions")
    addition = ("\n\n" if text else "") + rule
    if b"\r\n" in prefix:
        addition = addition.replace("\n", "\r\n")
    return path, prefix, addition.encode()


def enable_auto(path, prefix, addition):
    if not addition:
        return "unchanged"
    with plain(path).open("r+b" if path.exists() else "x+b") as handle:
        require(handle.read() == prefix, "instructions-changed")
        handle.write(addition)
    require(path.read_bytes() == prefix + addition, "verify-instructions")
    return path.name


def run(command, *, payload=None, timeout=10):
    result = subprocess.run(command, input=payload or b"", stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
                            timeout=timeout, check=True, creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
    return result.stdout.decode("utf-8").strip()


def checked(path, name):
    path = plain(path)
    allowed = {SHA256[name]}
    if name == LAUNCHER:
        allowed.add("fcab72657b7c10d2c70a59eb78f6790a3ebaf4b646fe8db5518e84ceace2995b")  # existing 6.0.0 installs
    require(path.is_file() and path.stat().st_size < 64 * 1024 * 1024
            and digest(path.read_bytes()) in allowed, "unverified-" + name)
    return path


def github_cli():
    gh = shutil.which("gh")
    require(gh and Path(gh).is_absolute() and Path(gh).parent != Path.cwd(), "github-cli-required")
    return gh


def latest_installer():
    """Name, tag and GitHub-computed SHA-256 of the newest official installer."""
    try:
        release = json.loads(run([github_cli(), "api", f"repos/{SEARCH_REPO}/releases/latest"], timeout=30))
        tag = release["tag_name"]
        require(re.fullmatch(r"v\d+\.\d+\.\d+", tag), "unexpected-search-release")
        name = f"LocalCodeSearch-Setup-{tag[1:]}-win-x64.exe"
        found = [asset["digest"] for asset in release["assets"] if asset["name"] == name]
    except (OSError, subprocess.SubprocessError, ValueError, KeyError, TypeError):
        raise Stop("search-release-unavailable") from None
    require(len(found) == 1 and re.fullmatch(r"sha256:[0-9a-f]{64}", found[0] or ""), "search-release-without-digest")
    number = lambda text: tuple(map(int, re.search(r"(\d+)\.(\d+)\.(\d+)", text).groups()))
    require(number(tag) >= number(INSTALLER), "search-release-too-old")
    return name, tag, found[0][7:]


def package(stack, folder, subfolder, name, repo, tag):
    if repo:
        require(re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9-]*/[A-Za-z0-9_][A-Za-z0-9_.-]*", repo),
                "expected-owner-repository")
        gh = github_cli()
        folder = Path(stack.enter_context(tempfile.TemporaryDirectory()))
        # The source must be supplied explicitly. Trust only bytes matching the expected digest.
        try:
            subprocess.run([gh, "release", "download", tag, "--repo", "github.com/" + repo,
                            "--pattern", name, "--dir", folder], cwd=folder, timeout=120,
                           stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                           env=dict(os.environ, GH_PROMPT_DISABLED="1", GH_NO_UPDATE_NOTIFIER="1"), check=True)
        except subprocess.SubprocessError:
            raise Stop("release-unavailable-" + name) from None
    require(folder is not None, "provide-authorized-packages")
    direct = plain(folder / name)
    return checked(direct if direct.exists() else folder / subfolder / name, name)


def running(port):
    with socket.socket() as handle:
        handle.settimeout(1)
        return handle.connect_ex(("127.0.0.1", port)) == 0


def provision(root, tools, packages, start, search_repo=None, pilot_repo=None):
    with ExitStack() as stack:
        return install_tools(stack, root, tools, packages, start, search_repo, pilot_repo)


def install_tools(stack, root, tools, packages, start, search_repo, pilot_repo):
    want_search = tools in {"search", "both"}
    want_pilot = tools in {"pilot", "both"}
    launcher = plain(root / LAUNCHER)
    separate = root.parent / "SugarBotPilot" / PILOT
    pilot = plain(root / PILOT if launcher.exists() or want_search else separate)
    installer = worker = None
    if want_search or start:
        if launcher.exists() or not want_search:
            # Newer releases have no pinned launcher digest. Keep them, but never run them from here.
            if start:
                checked(launcher, LAUNCHER)
        else:
            name, tag = INSTALLER, "v7.3.2"
            if search_repo:
                require(search_repo.lower() == SEARCH_REPO, "official-search-repository-required")
                name, tag, SHA256[name] = latest_installer()
            installer = package(stack, packages, "Local-Code-Search", name, search_repo, tag)
    if want_pilot:
        if pilot.exists():
            checked(pilot, PILOT)
        elif separate.is_file():
            worker = checked(separate, PILOT).read_bytes()
        else:
            archive = package(stack, packages, "SugarBot-Pilot", PILOT_ZIP, pilot_repo, "pilot-v0.0.1")
            with ZipFile(archive) as bundle:
                worker = bundle.read(PILOT)
            require(digest(worker) == SHA256[PILOT], "unverified-pilot-payload")

    # Validate all requested artifacts before starting the first installer.
    if installer:
        require(not running(8093), "search-port-in-use")
        run([installer, "/silent"], timeout=120)
        require(plain(launcher).is_file(), "search-install-incomplete")
    if worker:
        pilot.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(dir=pilot.parent) as folder:
            staged = Path(folder) / PILOT
            staged.write_bytes(worker)
            os.link(checked(staged, PILOT), pilot)
    if start:
        run([launcher if installer else checked(launcher, LAUNCHER), "/start", "/silent"], timeout=65)
    return {"search": "installed" if installer else "unchanged",
            "pilot": "installed" if worker else "unchanged", "start_requested": start}


def find_pilot(root):
    if root:
        for path in (root / PILOT, root.parent / "SugarBotPilot" / PILOT):
            if path.is_file():
                return path
    path = shutil.which("sugar-pilot")
    if not path:
        return None
    path = Path(path)
    if path.suffix.lower() == ".cmd":
        # Inspect a simple launcher as text. Never execute a shell wrapper.
        with plain(path).open("rb") as handle:
            match = re.search(rb'(?im)^"([A-Za-z]:\\[^"\r\n]+\\sugar-pilot\.exe)" %\*\r?$', handle.read(2048))
        return Path(match[1].decode("utf-8")) if match else None
    return path if path.is_absolute() and path.name.lower() == PILOT else None


def check_pilot(path, probe):
    if path is None:
        return "not-found"
    path = checked(path, PILOT)
    if not probe:
        return "verified-file"
    require(run([path, "ask", "version"]) == "sugar-pilot 0.0.1", "pilot-version-mismatch")
    prompt = {"prompt": "Which option adds two numbers a and b?", "options": ["a - b", "a + b"]}
    answer = json.loads(run([path, "ask", "pick", "--timeout", "30"],
                            payload=json.dumps(prompt).encode(), timeout=35))
    require(isinstance(answer, dict) and answer.get("answer") == 2, "model-check-failed")
    return "pick-passed"


def request(port, route, **body):
    headers = {"Origin": f"http://127.0.0.1:{port}", "Content-Type": "application/json", "X-Local-Search": "1"}
    with closing(http.client.HTTPConnection("127.0.0.1", port, timeout=5)) as conn:
        conn.request("POST" if body else "GET", "/api/" + route, json.dumps(body) if body else None, headers)
        response = conn.getresponse()
        require(response.status == 200, "service-refused-" + route)
        payload = response.read(4_194_305)
        require(len(payload) < 4_194_305, "oversized-service-response")
        data = json.loads(payload)
        require(isinstance(data, dict), "invalid-service-response")
        return data


def branch(root):
    require(root.is_dir() and plain(root / ".git").exists(), "use-exact-git-root")
    git = shutil.which("git")
    require(git and os.path.isabs(git) and root not in Path(git).resolve().parents
            and Path(git).parent != Path.cwd() and not any(os.environ.get(k) for k in
            ("GIT_DIR", "GIT_WORK_TREE", "GIT_COMMON_DIR")), "check-git-environment")
    command = [git, "-C", root, "rev-parse", "--show-toplevel"]
    require(Path(run(command)) == root, "wrong-git-root")
    name = run([git, "-C", root, "branch", "--show-current"])
    return name or "detached"


def check_search(args, root, ref):
    overview = request(args.port, "overview")
    projects = overview.get("projects")
    require(isinstance(overview.get("config"), dict) and type(overview.get("embedding_ok")) is bool and
            isinstance(projects, list) and all(isinstance(row, dict) and
            isinstance(row.get("path"), str) for row in projects), "invalid-service-response")
    if not root:
        return {"state": "service-only"}
    matches = [row for row in projects if Path(row["path"]) == root]
    require(len(matches) <= 1, "ambiguous-worktree")
    if not matches and not args.connect:
        return {"state": "unregistered"}
    if args.probe or not matches:
        require(re.fullmatch(r"http://(?:127\.0\.0\.1|localhost|\[::1\])(?::[0-9]{1,5})?/v1/embeddings",
                             str(overview["config"].get("endpoint", ""))), "check-embedding-scope")
    if not matches:
        name = "dada-" + digest(os.fsencode(os.path.normcase(str(root))))[:12]
        require(not any(row.get("id") == name for row in projects), "project-name-conflict")
        require(branch(root) == ref, "branch-changed")
        row = request(args.port, "register_private", name=name, path=str(root),
                      include=args.include, exclude=args.exclude)
        require(row.get("id") == name and row.get("path") and Path(row["path"]) == root, "registration-mismatch")
    else:
        name = matches[0].get("id")
        require(isinstance(name, str) and re.fullmatch(r"[a-zA-Z0-9_-]{1,255}", name), "invalid-project-id")
        require(not matches[0].get("privacy_paused") and matches[0].get("state") != "paused", "paused")
    if args.include or args.exclude:
        rules = request(args.port, "privacy_status", project=name)
        require(rules.get("project") == name and not rules.get("paused") and
                rules.get("include") == args.include and rules.get("exclude") == args.exclude,
                "existing-scope-differs")

    def verify(status):
        require(isinstance(status, dict), "invalid-service-response")
        require(status.get("id") == name and status.get("path") and Path(status["path"]) == root, "scope-mismatch")
        require(not status.get("privacy_paused") and status.get("state") != "paused", "paused")
        if status.get("state") == "ready":
            require(status.get("branch") == ref and branch(root) == ref, "branch-mismatch")

    deadline = time.monotonic() + (args.wait if args.connect else 0)
    while True:
        state = request(args.port, "project_status", project=name)
        verify(state)
        if state.get("state") not in ("working", "stale", "unknown") or time.monotonic() >= deadline:
            break
        time.sleep(0.5)
    result = {"project": name, "state": state.get("state"), "files": state.get("files", 0),
              "embedding": bool(overview.get("embedding_ok"))}
    require(type(result["files"]) is int and result["files"] >= 0, "invalid-index-count")
    if result["state"] != "ready":
        require(result["state"] in ("working", "unknown", "stale", "missing", "error"), "invalid-index-state")
        return result
    if not result["files"]:
        result["state"] = "empty"
    elif args.probe:
        answer = request(args.port, "search", project=name, query="function", limit=1)
        verify(answer["status"])
        require(answer["status"].get("state") == "ready" and state.get("index_snapshot_id") and
                answer["status"].get("index_snapshot_id") == state.get("index_snapshot_id") and
                isinstance(answer.get("results"), list), "unstable-search")
        result["probe"] = "responded"
    return result


def arguments():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("--install-to", type=Path, metavar="SKILLS_DIR", help="Install just the dada directory")
    parser.add_argument("--upgrade", action="store_true", help="Back up and replace an unmodified 0.0.1 through 0.0.5 copy")
    parser.add_argument("--auto", action="store_true", help="Add one workspace instruction for coding tasks")
    parser.add_argument("--project", type=Path, help="Exact authorized local Git worktree root")
    parser.add_argument("--connect", action="store_true", help="Allow indexing the specified root if missing")
    parser.add_argument("--include", action="append", help="Approved relative glob for new registration (repeatable)")
    parser.add_argument("--exclude", action="append", help="Excluded glob for new registration (repeatable)")
    parser.add_argument("--wait", type=int, default=20, help="Maximum seconds to wait for indexing (0-120)")
    parser.add_argument("--port", type=int, default=os.environ.get("LOCAL_CODE_SEARCH_PORT", "8093"))
    parser.add_argument("--probe", action="store_true", help="Try a scoped search and a synthetic local model question")
    parser.add_argument("--pilot-exe", type=Path, help="Explicit trusted Pilot binary")
    parser.add_argument("--tools", choices=["search", "pilot", "both"], help="Install missing Windows components")
    parser.add_argument("--packages", type=Path, help="Approved directory containing the optional installers")
    parser.add_argument("--search-repo", help="Download the pinned search release from an approved OWNER/REPO")
    parser.add_argument("--pilot-repo", help="Download the pinned Pilot release from an approved OWNER/REPO")
    parser.add_argument("--start", action="store_true", help="Start the verified Windows search launcher")
    args = parser.parse_args()
    if ((args.connect and not args.project) or (args.upgrade and not args.install_to)
            or ((args.include or args.exclude) and not args.connect) or (args.packages and not args.tools)
            or (args.search_repo and args.tools not in ("search", "both"))
            or (args.pilot_repo and args.tools not in ("pilot", "both"))
            or (args.packages and (args.pilot_repo or args.search_repo))
            or not 1024 <= args.port <= 65535 or not 0 <= args.wait <= 120):
        parser.error("Check scope, installation flags, port and wait time.")
    for key in ("include", "exclude"):
        values = getattr(args, key) or []
        if any(not s.strip() or s != s.strip() or "\n" in s or "\r" in s for s in values):
            parser.error("Each scope rule must be a non-empty single line.")
        rules = [s.replace("\\", "/").rstrip("/") for s in values]
        if any(not s or set(s.split("/")) & {"", ".", ".."} for s in rules):
            parser.error("Scope rules must be relative to the worktree.")
        setattr(args, key, "\n".join(dict.fromkeys(rules)))
    return args


def main():
    args = arguments()
    result = {"dada": VERSION}
    root = Path(os.environ["LOCALAPPDATA"]) / "LocalCodeSearch" if os.name == "nt" and os.environ.get("LOCALAPPDATA") else None
    try:
        require(set(contents(SKILL)) == FILES, "incomplete-bundle")
        worktree = plain(args.project) if args.project else None
        ref = branch(worktree) if worktree else None
        if ref:
            result["git"] = ref
        if args.auto:
            rule = auto_rule(args.install_to or SKILL.parent)
        if args.install_to:
            result["skill"] = install_skill(args.install_to, args.upgrade)
        if args.auto:
            result["auto"] = enable_auto(*rule)
        skills = args.install_to or SKILL.parent
        if skills.name == "skills":
            siblings = sum(1 for path in skills.glob("dada-*") if path.is_dir())
            if siblings:
                result["other_dada_folders"] = siblings
        if args.tools or args.start:
            require(root and root.is_absolute() and sys.maxsize > 2**32, "windows-x64-required")
            require(not (args.start or args.tools in ("both", "search")) or args.port == 8093, "use-installed-port")
            result["tools"] = provision(root, args.tools, args.packages, args.start,
                                        args.search_repo, args.pilot_repo)
        try:
            result["search"] = check_search(args, worktree, ref)
        except (ConnectionRefusedError, socket.timeout, TimeoutError):
            result["search"] = {"state": "unavailable"}
        except (http.client.HTTPException, ValueError, KeyError, TypeError):
            raise Stop("invalid-service-response") from None
        try:
            result["pilot"] = check_pilot(args.pilot_exe or find_pilot(root), args.probe)
        except (OSError, ValueError, subprocess.SubprocessError):
            result["pilot"] = "model-or-pilot-unavailable"
        if ((args.start and result["search"]["state"] == "unavailable") or
                (args.connect and result["search"]["state"] != "ready") or
                (args.probe and (result["pilot"] != "pick-passed" or
                 (worktree and result["search"].get("probe") != "responded")))):
            return 2
        return 0
    except Stop as exc:
        result["blocked"] = str(exc)
    except (OSError, ValueError, KeyError, BadZipFile, subprocess.SubprocessError) as exc:
        result["blocked"] = type(exc).__name__
    finally:
        print(json.dumps(result, ensure_ascii=True))
    return 1


if __name__ == "__main__":
    sys.exit(main())
