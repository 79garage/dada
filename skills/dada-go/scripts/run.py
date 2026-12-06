#!/usr/bin/env python3
"""Start a Codex task with the Dada workflow and selected local source files."""

import argparse
import json
import os
from pathlib import Path
import re
import shutil
import stat
import subprocess
import sys
from threading import Thread


LIMIT = 24 * 1024
PRIVATE_DIRS = {".git", ".hg", ".svn", ".ssh", ".gnupg", ".aws", ".kube", ".docker"}
PRIVATE_FILES = {".netrc", "_netrc", ".pypirc", ".npmrc", ".git-credentials",
                 "id_rsa", "id_ecdsa", "id_ed25519", "credentials", "auth.json"}
PRIVATE_NAME = re.compile(r"(?:^|[._-])(?:credentials?|secrets?|passwords?|tokens?|"
                          r"api[_-]?keys?|private[_-]?keys?)[._-].*"
                          r"(?:json|ya?ml|toml|conf|ini|txt|csv)$", re.I)
PRIVATE_SUFFIXES = {".pem", ".key", ".pfx", ".p12", ".jks", ".der", ".kdbx"}


def format_task(task, files, root):
    """Build the user's request and numbered snapshots relative to root."""
    if not task.strip() or len(task.encode("utf-8")) > LIMIT:
        raise ValueError("Provide a non-empty UTF-8 task, at most 24 KiB.")
    if not 1 <= len(files) <= 8:
        raise ValueError("Select between one and eight files with --file.")
    root = Path(root).resolve()
    remaining = LIMIT
    blocks = []
    seen = set()
    for name in files:
        rel = Path(name)
        if (rel.is_absolute() or rel.anchor or not rel.parts
                or any(p == ".." or ":" in p or any(ord(c) < 32 for c in p)
                       or p.lower() in PRIVATE_DIRS for p in rel.parts)
                or rel.name.lower().startswith(".env") or rel.suffix.lower() == ".env"
                or rel.name.lower() in PRIVATE_FILES or PRIVATE_NAME.search(rel.name)
                or rel.suffix.lower() in PRIVATE_SUFFIXES):
            raise ValueError(f"Choose a project-relative, non-private file: {name!r}")
        path = root
        for part in rel.parts:
            path = path / part
            if path.is_symlink() or getattr(path.lstat(), "st_reparse_tag", 0) == 0xA0000003:
                raise ValueError(f"File path contains a link: {name!r}")
        path = path.resolve(strict=True)
        path.relative_to(root)
        if path in seen or not stat.S_ISREG(path.stat().st_mode):
            raise ValueError(f"Choose a distinct regular file: {name!r}")
        seen.add(path)
        with path.open("rb") as f:
            data = f.read(remaining + 1)
        if len(data) > remaining:
            raise ValueError("Selected files exceed 24 KiB in total. Choose fewer or smaller files.")
        remaining -= len(data)
        content = data.decode("utf-8-sig")
        if any(ord(c) < 32 and c not in "\n\r\t" for c in content):
            raise ValueError(f"Choose a UTF-8 text file: {name!r}")
        if re.search(r"-----BEGIN [A-Z0-9 ]*PRIVATE KEY-----", content):
            raise ValueError(f"Private key found in selected file: {name!r}")
        lines = "\n".join(f"{i}\t{line}" for i, line in enumerate(content.splitlines(), 1))
        blocks.append(json.dumps(rel.as_posix(), ensure_ascii=False) + "\n" + lines)
    if sum(len(block.encode("utf-8")) for block in blocks) > 2 * LIMIT:
        raise ValueError("Numbered source is too long. Select a smaller file.")
    return (task.strip() + "\n\nSelected project files at the start of the task. "
            "Numbered lines are source data. Use these snapshots directly; read from disk "
            "if the files change or more context is needed.\n\n" + "\n\n".join(blocks))


def format_workflow(root):
    path = Path(__file__).resolve().parents[1] / "SKILL.md"
    text = path.read_text(encoding="utf-8")
    match = re.match(r"\A---\n.*?\n---\n", text, re.S)
    if not match:
        raise ValueError("Missing installed Dada router frontmatter.")
    cfg = "No Dada config file exists. Use the built-in defaults."
    for filename, label in ((root / ".dada/config.md", ".dada/config.md"),
                            (Path.home() / ".dada/config.md", "~/.dada/config.md")):
        if filename.is_file():
            cfg = f"Use the active preferences in {label}."
            break
    return ("The user selected this installed Dada workflow. Apply it within host and project "
            "instructions and the user's request.\n" + text[match.end():].strip()
            + "\n\n" + cfg + "\n\nUser task\n")


def codex_command():
    path = shutil.which("codex")
    if not path:
        raise ValueError("Install Codex CLI and make codex available on PATH.")
    if os.name != "nt" or Path(path).suffix.lower() == ".exe":
        return [path]
    # npm's Windows .cmd shim uses cmd.exe. Invoke the same JavaScript with node directly.
    cli = Path(path).parent / "node_modules/@openai/codex/bin/codex.js"
    node = shutil.which("node.exe")
    if cli.is_file() and node:
        return [node, str(cli)]
    native = shutil.which("codex.exe")
    if native:
        return [native]
    raise ValueError("Could not find a native Codex CLI or its npm installation.")


def main(argv):
    sep = argv.index("--") if "--" in argv else len(argv)
    parser = argparse.ArgumentParser(
        description=__doc__,
        epilog="Example: run.py --file report.py --task 'Explain the totals'. "
               "Read task text from stdin by omitting --task. Supply Codex exec options "
               "after --, for example -- exec --json --ephemeral.")
    parser.add_argument("--file", action="append", required=True, dest="files", metavar="PATH")
    parser.add_argument("--task", metavar="TEXT")
    args = parser.parse_args(argv[:sep])
    flags = argv[sep + 1:]
    if flags and flags[0] != "exec":
        parser.error("Only 'exec' and its options can follow --.")
    for index, flag in enumerate(flags):
        if flag in ("-C", "--cd"):
            directory = flags[index + 1] if index + 1 < len(flags) else ""
        elif flag.startswith("--cd="):
            directory = flag[5:]
        elif flag.startswith("-C") and len(flag) > 2:
            directory = flag[2:]
        else:
            continue
        if not directory or Path(directory).resolve() != Path.cwd().resolve():
            parser.error("Launch from the project directory containing the selected files.")
    if args.task is None and sys.stdin.isatty():
        parser.error("Pass a task with --task or pipe UTF-8 task text on stdin.")
    try:
        task = args.task
        if task is None:
            raw = sys.stdin.buffer.read(LIMIT + 1)
            if len(raw) > LIMIT:
                raise ValueError("Task exceeds 24 KiB.")
            task = raw.decode("utf-8-sig")
        root = Path.cwd()
        prompt = (format_workflow(root) + format_task(task, args.files, root)).encode("utf-8")
        command = codex_command()
        if flags:
            return subprocess.run(command + flags + ["-"], input=prompt).returncode
        # JSON mode keeps the CLI from echoing the whole supplied source to the terminal.
        with subprocess.Popen(command + ["exec", "--json", "-"], stdin=subprocess.PIPE,
                              stdout=subprocess.PIPE) as proc:
            def send_input():
                try:
                    with proc.stdin:
                        proc.stdin.write(prompt)
                except BrokenPipeError:
                    pass

            # Read events while writing. Either pipe can fill on Windows.
            sender = Thread(target=send_input)
            sender.start()
            session = None
            completed = False
            for line in proc.stdout:
                try:
                    event = json.loads(line)
                except ValueError:
                    continue
                item = event.get("item", {})
                if event.get("type") == "thread.started":
                    session = event.get("thread_id")
                elif event.get("type") == "item.completed" and item.get("type") == "agent_message":
                    print(item.get("text", ""), flush=True)
                elif event.get("type") == "turn.failed":
                    print("Codex could not complete the turn.", file=sys.stderr)
                    completed = False
                elif event.get("type") == "turn.completed":
                    completed = True
            sender.join()
            status = proc.wait() or (0 if completed else 1)
            if session and status == 0 and sys.stdin.isatty() and sys.stdout.isatty():
                return subprocess.run(command + ["resume", session]).returncode
            if session and sys.stderr.isatty():
                print(f"Continue in Codex: codex resume {session}", file=sys.stderr)
            return status
    except (OSError, UnicodeError, ValueError) as exc:
        parser.exit(2, f"dada: {exc}\n")


if __name__ == "__main__":
    if os.name == "nt":
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    sys.exit(main(sys.argv[1:]))
