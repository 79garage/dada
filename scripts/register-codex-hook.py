"""Register Dada's installed prompt hook. Trust is reviewed separately in Codex."""
import hashlib
import json
import os
from pathlib import Path
import re
import shlex
import shutil
import sys
import tempfile


LABEL = "Dada: select project context"
STAMP = re.compile(r" --dada-chat-sha256=[0-9a-f]{64}$")


def command_for(script):
    script = script.resolve(strict=True)
    parts = [Path(sys.executable).resolve().as_posix(), "-IB", "-X", "utf8", script.as_posix()]
    if os.name != "nt":
        command = " ".join(shlex.quote(p) for p in parts)
    else:
        # Native Codex uses PowerShell on Windows. Literal quoting also handles '$' in user paths.
        def literal(s):
            return "'" + s.replace("'", "''") + "'"
        command = "& " + literal(parts[0]) + " -IB -X utf8 " + literal(parts[-1])
    return command + " --dada-chat-sha256=" + hashlib.sha256(script.read_bytes()).hexdigest()


def register(script, path):
    entry = {"type": "command", "command": command_for(script), "timeout": 8, "statusMessage": LABEL}
    if path.is_symlink():
        raise ValueError("the hooks file is a symlink; register in the underlying configuration explicitly")
    original = path.read_bytes() if path.exists() else None
    data = json.loads(original.decode("utf-8-sig")) if original is not None else {}
    groups = data.setdefault("hooks", {}).setdefault("UserPromptSubmit", [])
    if not isinstance(groups, list):
        raise ValueError("hooks.UserPromptSubmit must be an array")
    seen = changed = False
    for group in groups:
        handlers = group["hooks"]
        if not isinstance(handlers, list):
            raise ValueError("each hook group's hooks must be an array")
        retained = []
        for h in handlers:
            if h.get("statusMessage") == LABEL and STAMP.search(h.get("command", "")):
                changed |= seen or h != entry
                if not seen:
                    retained.append(entry)
                    seen = True
            else:
                retained.append(h)
        handlers[:] = retained
    if not seen:
        groups.append({"hooks": [entry]})
    elif not changed:
        return False
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False, mode="w", encoding="utf-8") as f:
        tmp = Path(f.name)
        json.dump(data, f, indent=2, ensure_ascii=False)
        f.write("\n")
    try:
        if (path.read_bytes() if path.exists() else None) != original:
            raise ValueError("the hook file changed during installation; rerun the installer")
        if original is not None:
            with tempfile.NamedTemporaryFile(prefix=path.name + ".dada-backup-", dir=path.parent, delete=False) as f:
                backup = f.name
            shutil.copy2(path, backup)
            shutil.copymode(path, tmp)
        os.replace(tmp, path)
    finally:
        tmp.unlink(missing_ok=True)
    return True


if __name__ == "__main__":
    try:
        script, path = map(Path, sys.argv[1:])
        changed = register(script, path)
    except (OSError, ValueError, TypeError, KeyError, AttributeError) as exc:
        sys.exit(f"Dada could not register its Codex hook: {exc}")
    print(("Registered" if changed else "Already registered") + " Dada UserPromptSubmit in " + str(path))
    print("In Codex, review and trust 'Dada: select project context' once in /hooks. Then type your task normally.")
