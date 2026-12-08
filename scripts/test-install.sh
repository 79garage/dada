#!/usr/bin/env bash
# Smoke-test real installations and upgrades in disposable homes.
set -euo pipefail
cd "$(dirname "$0")/.."
. scripts/python3.sh
python_cmd=$(find_python3)
original_python=$(command -v "$python_cmd")
export original_python

temp_root=$(cd "${TMPDIR:-/tmp}" && pwd -P)
trial=$(mktemp -d "$temp_root/dada-install.XXXXXXXX")
trap 'case "$trial" in "$temp_root"/dada-install.????????) rm -rf -- "$trial";; esac' EXIT
test_home="$trial/first user"
skills="$test_home/.claude/skills"
settings="$test_home/.claude/settings.json"
mkdir -p "$skills/dada" "$skills/i-have-adhd"
codex_dir="$trial/config for codex"
mkdir -p "$codex_dir"
echo '{"hooks":{"Stop":[{"hooks":[{"type":"command","command":"my_other_hook"}]}]}}' > "$codex_dir/hooks.json"
# Use the actual released router. A foreign focus skill may also mention dada.
git show 850a90b:skills/dada/SKILL.md > "$skills/dada/SKILL.md"
echo 'short replies; works with dada config' > "$skills/i-have-adhd/SKILL.md"
echo '{"language":"ไทย","hooks":{"SessionStart":[]}}' > "$settings"
(
  # Model a Windows Store stub even on a machine with a good python3.
  python3() { return 1; }
  python() { "$original_python" "$@"; }
  export -f python3 python
  HOME="$test_home" CODEX_HOME="$codex_dir" DADA_YES=1 bash install.sh hook
  HOME="$test_home" CODEX_HOME="$codex_dir" DADA_YES=1 bash install.sh hook
)
for f in skills/*/SKILL.md; do
  cmp "$f" "$test_home/.claude/$f"
  cmp "$f" "$test_home/.agents/$f"
done
cmp skills/dada-go/verification.md "$test_home/.claude/skills/dada-go/verification.md"
cmp skills/dada-go/verification.md "$test_home/.agents/skills/dada-go/verification.md"
[ ! -e "$skills/dada" ]
grep -qx 'short replies; works with dada config' "$skills/i-have-adhd/SKILL.md"
shopt -s nullglob
skill_backups=("$skills"/.dada-backup-*)
[ "${#skill_backups[@]}" -eq 1 ]
cmp "${skill_backups[0]}/dada/SKILL.md" <(git show 850a90b:skills/dada/SKILL.md)
settings_backups=("$settings".dada-backup-*)
[ "${#settings_backups[@]}" -eq 1 ]
codex_backups=("$codex_dir"/hooks.json.dada-backup-*)
[ "${#codex_backups[@]}" -eq 1 ]
"$python_cmd" -IB - "$codex_dir/hooks.json" "$test_home/.agents/skills/dada-go/scripts/chat_context.py" <<'PY'
import hashlib, json, sys
from pathlib import Path
cfg = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))["hooks"]
assert cfg["Stop"][0]["hooks"][0]["command"] == "my_other_hook"
assert len(cfg["UserPromptSubmit"]) == len(cfg["UserPromptSubmit"][0]["hooks"]) == 1
handler = cfg["UserPromptSubmit"][0]["hooks"][0]
assert handler["command"].endswith("--dada-chat-sha256=" + hashlib.sha256(Path(sys.argv[2]).read_bytes()).hexdigest())
assert "state" not in cfg
PY
"$python_cmd" -I - "$settings" "${settings_backups[0]}" <<'PY'
import json, sys
current, backup = (json.load(open(p, encoding="utf-8")) for p in sys.argv[1:])
assert current["language"] == backup["language"] == "ไทย"
assert backup["hooks"]["SessionStart"] == []
groups = current["hooks"]["SessionStart"]
assert len(groups) == 1 and len(groups[0]["hooks"]) == 1
assert groups[0]["hooks"][0]["command"] == 'sh "$HOME/.dada/hooks/session-start.sh"'
PY
HOME="$test_home" CLAUDE_PROJECT_DIR="$trial" sh "$test_home/.dada/hooks/session-start.sh" > "$test_home/hook-out"
[ ! -s "$test_home/hook-out" ]
echo 'focus_mode: on' > "$test_home/.dada/config.md"
HOME="$test_home" CLAUDE_PROJECT_DIR="$trial" sh "$test_home/.dada/hooks/session-start.sh" | grep -qi 'focus mode on'

# Public 1.3 and the first 1.5 installations have no ownership marker.
for old_revision in 7612ba3 a7dc0e9; do
  upgrade_home="$trial/upgrade-$old_revision"
  mkdir -p "$upgrade_home/.agents"
  git archive "$old_revision" skills | tar -x -C "$upgrade_home/.agents"
  HOME="$upgrade_home" CODEX_HOME="$upgrade_home/.codex" bash install.sh agents
  for f in skills/*/SKILL.md; do cmp "$f" "$upgrade_home/.agents/$f"; done
  cmp skills/dada-go/verification.md "$upgrade_home/.agents/skills/dada-go/verification.md"
  [ -f "$upgrade_home/.agents/skills/dada-go/scripts/chat_context.py" ]
  [ -f "$upgrade_home/.codex/hooks.json" ]
done

# Verify the manual settings snippet with both aliases unavailable.
(
  python3() { return 1; }
  python() { return 1; }
  export -f python3 python
  HOME="$trial/manual" CODEX_HOME="$trial/manual/.codex" bash install.sh cursor hook > "$trial/manual-output"
)
grep '^{' "$trial/manual-output" | "$python_cmd" -I -c 'import json,sys; assert json.load(sys.stdin)["hooks"][0]["command"] == sys.argv[1]' 'sh "$HOME/.dada/hooks/session-start.sh"'
[ -f "$trial/manual/.cursor/skills/dada-go/SKILL.md" ]
cmp skills/dada-go/verification.md "$trial/manual/.cursor/skills/dada-go/verification.md"
[ ! -e "$trial/manual/.claude/settings.json" ]
[ ! -e "$trial/manual/.codex/hooks.json" ]

foreign="$trial/conflict/.agents/skills/dada-go/SKILL.md"
mkdir -p "$(dirname "$foreign")"
echo "another author's skill" > "$foreign"
if HOME="$trial/conflict" CODEX_HOME="$trial/conflict/.codex" bash install.sh agents > "$trial/conflicts" 2>&1; then
  echo "expected a same-name conflict" >&2; exit 1
fi
grep -qx "another author's skill" "$foreign"
grep -q 'kept existing' "$trial/conflicts"
[ ! -e "$trial/conflict/.codex/hooks.json" ]
echo "installer checks passed (first install, repeat, unmarked upgrades, conflicts, hooks and Python fallback)"
