#!/usr/bin/env bash
# Install dada skills by copying them into agent skill folders. Safe to re-run.
# Usage: bash install.sh [claude] [agents] [cursor] [hook]
#   claude  -> ~/.claude/skills   (Claude Code)          default
#   agents  -> ~/.agents/skills and the Codex prompt hook (Python 3)    default
#   cursor  -> ~/.cursor/skills   (Cursor)
#   hook    -> also add dada's SessionStart hook to ~/.claude/settings.json (asks first, keeps a backup)
# Changed dada skills are preserved in a unique backup directory under the target.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")" && pwd)"
SRC="$ROOT/skills"
[ -d "$SRC" ] || { echo "skills/ not found next to install.sh" >&2; exit 1; }
# shellcheck source=scripts/python3.sh
. "$ROOT/scripts/python3.sh"
targets=(); want_hook=false
for a in "$@"; do [ "$a" = hook ] && want_hook=true || targets+=("$a"); done
[ ${#targets[@]} -eq 0 ] && targets=(claude agents)
owned_skill() {
  local path="$1" digest
  [ -d "$path" ] && [ ! -L "$path" ] || return 1
  [ -f "$path/.dada-installed" ] && return 0
  [ -f "$path/SKILL.md" ] || return 1
  digest=$(tr -d '\r' < "$path/SKILL.md" | cksum)
  grep -Fqx "$(basename "$path") $digest" "$ROOT/scripts/legacy-skills.cksum"
}

backup_skill() {
  if [ -z "$backup" ]; then
    backup=$(mktemp -d "$dest/.dada-backup-XXXXXXXX")
  fi
  mv "$1" "$backup/"
  echo "backed up $1 to $backup"
}

conflicts=0
register_codex=false
for t in "${targets[@]}"; do
  case "$t" in
    claude) dest="$HOME/.claude/skills" ;;
    agents) dest="$HOME/.agents/skills"; register_codex=true ;;
    cursor) dest="$HOME/.cursor/skills" ;;
    *) echo "unknown target: $t (use claude, agents, cursor, hook)" >&2; exit 1 ;;
  esac
  mkdir -p "$dest"
  backup=""
  ready=0
  for old in dada i-have-adhd; do
    if owned_skill "$dest/$old"; then
      backup_skill "$dest/$old"
    fi
  done
  for skill in "$SRC"/*/; do
    name="$(basename "$skill")"
    path="$dest/$name"
    if [ -e "$path" ] || [ -L "$path" ]; then
      if [ -d "$path" ] && [ ! -L "$path" ] && diff -qr -x .dada-installed "$skill" "$path" >/dev/null; then
        ready=$((ready + 1))
        continue
      fi
      if ! owned_skill "$path"; then
        echo "kept existing $path (unrecognized skill); move it aside to install $name" >&2
        conflicts=1
        continue
      fi
      backup_skill "$path"
    fi
    cp -R "$skill" "$path"
    touch "$path/.dada-installed"
    ready=$((ready + 1))
  done
  echo "$ready dada skills ready in $dest"
done

if $want_hook; then
  mkdir -p "$HOME/.dada/hooks"
  cp "$ROOT/hooks/session-start.sh" "$HOME/.dada/hooks/session-start.sh"
  settings="$HOME/.claude/settings.json"
  cmd="sh \"\$HOME/.dada/hooks/session-start.sh\""
  if ! python_cmd=$(find_python3); then
    echo "Python 3 unavailable. Add this entry to hooks.SessionStart in $settings:"
    printf '%s\n' '{"matcher":"startup|clear|compact","hooks":[{"type":"command","command":"sh \"$HOME/.dada/hooks/session-start.sh\"","timeout":5}]}'
  else
    reply="y"
    if [ "${DADA_YES:-}" != 1 ]; then
      printf 'Add dada SessionStart hook to %s (backup kept)? [y/N] ' "$settings"; read -r reply || reply=n
    fi
    case "$reply" in
      y|Y|yes)
        "$python_cmd" -I - "$settings" "$cmd" <<'PY'
import json, os, shutil, sys, tempfile
path, cmd = sys.argv[1], sys.argv[2]
data = {}
if os.path.exists(path):
    with open(path, encoding="utf-8-sig") as f:
        data = json.load(f)
groups = data.setdefault("hooks", {}).setdefault("SessionStart", [])
if any(h.get("command") == cmd for g in groups for h in g.get("hooks", [])):
    print("dada hook already present, nothing changed")
else:
    groups.append({"matcher": "startup|clear|compact", "hooks": [{"type": "command", "command": cmd, "timeout": 5}]})
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=os.path.dirname(path), delete=False) as f:
        json.dump(data, f, indent=2)
        f.write("\n")
    try:
        if os.path.exists(path):
            with tempfile.NamedTemporaryFile(prefix=os.path.basename(path) + ".dada-backup-", dir=os.path.dirname(path), delete=False) as backup:
                backup_name = backup.name
            shutil.copy2(path, backup_name)
            shutil.copymode(path, f.name)
        os.replace(f.name, path)
    finally:
        if os.path.exists(f.name):
            os.unlink(f.name)
    print("added dada hook to " + path)
PY
        ;;
      *) echo "hook skipped; settings unchanged" ;;
    esac
  fi
fi
if [ "$conflicts" -ne 0 ]; then
  echo "Some skills were skipped. Resolve the conflicts above and run the installer again." >&2
  exit 1
fi
if $register_codex; then
  if ! python_cmd=$(find_python3 3.8); then
    echo "Skills installed. Install Python 3.8 or later and rerun the installer to enable automatic Codex chat context." >&2
    exit 1
  fi
  "$python_cmd" -IB -X utf8 "$ROOT/scripts/register-codex-hook.py" "$HOME/.agents/skills/dada-go/scripts/chat_context.py" "${CODEX_HOME:-$HOME/.codex}/hooks.json"
fi
echo "Restart your agent, then just say what you want, or: /dada-go <task> (one task), /dada-orchestrate <work> (multi-step)"
