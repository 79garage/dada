#!/usr/bin/env bash
# Install dada skills by copying them into agent skill folders. Safe to re-run.
# Usage: bash install.sh [claude] [agents] [cursor] [hook]
#   claude  -> ~/.claude/skills   (Claude Code)          default
#   agents  -> ~/.agents/skills   (Codex, other Agent Skills harnesses)   default
#   cursor  -> ~/.cursor/skills   (Cursor)
#   hook    -> also add dada's SessionStart hook to ~/.claude/settings.json (asks first, keeps a backup)
# Existing dada skills are moved to <dir>/.dada-backup-<timestamp>. Nothing else is touched.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")" && pwd)"
SRC="$ROOT/skills"
[ -d "$SRC" ] || { echo "skills/ not found next to install.sh" >&2; exit 1; }
targets=(); want_hook=false
for a in "$@"; do [ "$a" = hook ] && want_hook=true || targets+=("$a"); done
[ ${#targets[@]} -eq 0 ] && targets=(claude agents)
stamp="$(date +%Y%m%d-%H%M%S)"
for t in "${targets[@]}"; do
  case "$t" in
    claude) dest="$HOME/.claude/skills" ;;
    agents) dest="$HOME/.agents/skills" ;;
    cursor) dest="$HOME/.cursor/skills" ;;
    *) echo "unknown target: $t (use claude, agents, cursor, hook)" >&2; exit 1 ;;
  esac
  mkdir -p "$dest"
  # dada 1.1 names, renamed in 1.2: back up only if the file is dada's own (never touch another author's skill)
  for old in dada i-have-adhd; do
    f="$dest/$old/SKILL.md"
    if [ -f "$f" ] && grep -qE 'dada-setup|dada config' "$f"; then
      mkdir -p "$dest/.dada-backup-$stamp"; mv "$dest/$old" "$dest/.dada-backup-$stamp/$old"
      echo "moved old dada 1.1 skill '$old' to $dest/.dada-backup-$stamp"
    fi
  done
  for skill in "$SRC"/*/; do
    name="$(basename "$skill")"
    if [ -e "$dest/$name" ]; then
      mkdir -p "$dest/.dada-backup-$stamp"
      mv "$dest/$name" "$dest/.dada-backup-$stamp/$name"
    fi
    cp -R "$skill" "$dest/$name"
  done
  echo "installed $(ls -d "$SRC"/*/ | wc -l | tr -d ' ') skills into $dest"
done

if $want_hook; then
  mkdir -p "$HOME/.dada/hooks"
  cp "$ROOT/hooks/session-start.sh" "$HOME/.dada/hooks/session-start.sh"
  settings="$HOME/.claude/settings.json"
  cmd="sh \"\$HOME/.dada/hooks/session-start.sh\""
  if ! command -v python3 >/dev/null 2>&1; then
    echo "python3 not found. Add this SessionStart hook to $settings by hand:"
    echo "  {\"matcher\": \"startup|clear|compact\", \"hooks\": [{\"type\": \"command\", \"command\": \"$cmd\", \"timeout\": 5}]}"
  else
    reply="y"
    if [ "${DADA_YES:-}" != 1 ]; then
      printf 'Add dada SessionStart hook to %s (backup kept)? [y/N] ' "$settings"; read -r reply || reply=n
    fi
    case "$reply" in
      y|Y|yes)
        python3 -I - "$settings" "$cmd" <<'PY'
import json, os, shutil, sys, time
path, cmd = sys.argv[1], sys.argv[2]
data = {}
if os.path.exists(path):
    shutil.copy(path, path + ".dada-backup-" + time.strftime("%Y%m%d-%H%M%S"))
    with open(path) as f:
        data = json.load(f)
groups = data.setdefault("hooks", {}).setdefault("SessionStart", [])
if any(h.get("command") == cmd for g in groups for h in g.get("hooks", [])):
    print("dada hook already present, nothing changed")
else:
    groups.append({"matcher": "startup|clear|compact", "hooks": [{"type": "command", "command": cmd, "timeout": 5}]})
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        json.dump(data, f, indent=2)
    print("added dada hook to " + path)
PY
        ;;
      *) echo "hook skipped; settings unchanged" ;;
    esac
  fi
fi
echo "Restart your agent, then just say what you want, or: /dada-go <task>"
