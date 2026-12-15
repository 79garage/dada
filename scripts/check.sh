#!/usr/bin/env bash
# Validate skills, manifests, and hook script. No dependencies beyond bash, sed, python3 (for JSON).
set -euo pipefail
cd "$(dirname "$0")/.."
. scripts/python3.sh
python_cmd=$(find_python3 3.8) || { echo "Python 3.8 or later is required for Codex chat checks" >&2; exit 1; }
fail=0
for f in skills/*/SKILL.md; do
  dir="$(basename "$(dirname "$f")")"
  [ "$(sed -n 1p "$f")" = "---" ] || { echo "FAIL $f: missing frontmatter"; fail=1; continue; }
  name="$(sed -n 's/^name: //p' "$f" | head -n 1)"
  desc="$(sed -n 's/^description: //p' "$f" | head -n 1)"
  [ "$name" = "$dir" ] || { echo "FAIL $f: name '$name' != folder '$dir'"; fail=1; }
  [ -n "$desc" ] || { echo "FAIL $f: empty description"; fail=1; }
  case "$desc" in *"<"*|*">"*) echo "FAIL $f: angle brackets in description"; fail=1 ;; esac
  size=$(wc -c < "$f"); limit=3200; [ "$dir" = dada-go ] && limit=3700
  [ "$size" -le "$limit" ] || { echo "FAIL $f: $size bytes > $limit"; fail=1; }
done
# Token budget guards: only the router is listed every session, the hook prints nothing by default.
listed=$(grep -L '^disable-model-invocation: true' skills/*/SKILL.md | tr '\n' ' ')
[ "$listed" = "skills/dada-orchestrate/SKILL.md " ] || { echo "FAIL only dada-orchestrate may be model-invoked, got: $listed"; fail=1; }
dlen=$(sed -n 's/^description: //p' skills/dada-orchestrate/SKILL.md | wc -c)
[ "$dlen" -le 100 ] || { echo "FAIL dada-orchestrate description $dlen chars > 100"; fail=1; }
out=$(HOME=/nonexistent CLAUDE_PROJECT_DIR=/nonexistent sh hooks/session-start.sh)
[ -z "$out" ] || { echo "FAIL hook must print nothing without focus mode"; fail=1; }
# Quality guards: token cuts must never remove these rules from the router.
for rule in 'Quality first' 'trace the impact' 'Change only what the task needs' 'Ask before changing a schema' 'existing behavior still works' 'regression test' 'full applicable suite' 'Verify the user-facing behavior' 'Ask outstanding product choices' 'irreversible actions require specific authorization' '\*\*Evidence\*\*' 'line 1 is the result' 'Work silently' 'Worker mode'; do
  grep -q "$rule" skills/dada-go/SKILL.md || { echo "FAIL dada-go lost quality rule: $rule"; fail=1; }
done
for rule in 'max 3 questions' 'mode: worker' 'destructive or irreversible' 'Check every result against its brief' 'only if config has `team: on`' 'Max 3 concurrent workers'; do
  grep -qF "$rule" skills/dada-orchestrate/SKILL.md || { echo "FAIL dada-orchestrate lost rule: $rule"; fail=1; }
done
for j in .claude-plugin/plugin.json .claude-plugin/marketplace.json .cursor-plugin/plugin.json hooks/hooks.json; do
  "$python_cmd" -I -c "import json,sys; json.load(open(sys.argv[1], encoding='utf-8'))" "$j" || { echo "FAIL $j: invalid JSON"; fail=1; }
done
ver=$(sed -n 's/.*"version": *"\([0-9.]*\)".*/\1/p' .claude-plugin/plugin.json)
grep -q "\"version\": \"$ver\"" .cursor-plugin/plugin.json || { echo "FAIL cursor plugin version != $ver"; fail=1; }
for f in PLUGIN.md PLUGIN.th.md; do grep -q "badge/version-$ver-" "$f" || { echo "FAIL $f version badge != $ver"; fail=1; }; done
skill_ver=$(awk -F'"' '/^  version: / {print $2}' standalone/dada/SKILL.md)
for f in README.md README.th.md; do
  if [ -z "$skill_ver" ] || ! grep -qF "badge/skill-$skill_ver-" "$f" || grep -qF "badge/version-" "$f"; then
    echo "FAIL $f should show only the skill version $skill_ver"; fail=1
  fi
done
grep -Eq "^## $ver[[:space:]]*$" CHANGELOG.md || { echo "FAIL CHANGELOG has no ## $ver"; fail=1; }
[ -f NOTICE ] && grep -q "Lauren Tan" NOTICE && grep -q "Matt Pocock" NOTICE && grep -q "DietrichGebert" NOTICE || { echo "FAIL NOTICE missing or incomplete"; fail=1; }
sh -n hooks/session-start.sh || { echo "FAIL hook syntax"; fail=1; }
bash -n install.sh || { echo "FAIL install.sh syntax"; fail=1; }
"$python_cmd" -IB scripts/test-standalone.py || { echo "FAIL standalone first run"; fail=1; }
"$python_cmd" -IB scripts/test-context.py || { echo "FAIL Codex file-input tests"; fail=1; }
"$python_cmd" -IB scripts/test-chat-context.py || { echo "FAIL automatic Codex chat context tests"; fail=1; }
"$python_cmd" -IB scripts/test-which-models.py || { echo "FAIL which_models tests"; fail=1; }
"$python_cmd" -IB scripts/test-local.py || { echo "FAIL dada-local tests"; fail=1; }
"$python_cmd" -IB scripts/test-local-speed.py || { echo "FAIL dada-local speed tests"; fail=1; }
"$python_cmd" -IB scripts/test-computer-use.py || { echo "FAIL computer_use tests"; fail=1; }
for rule in 'local: on' 'at most 3 files' 'Never:' 'restores the files' 'Fallback ladder' 'Never claim savings'; do
  grep -qF "$rule" skills/dada-local/SKILL.md || { echo "FAIL dada-local lost rule: $rule"; fail=1; }
done
if grep -rnE '(/Users/|/home/[a-z]|C:\\\\Users)' skills hooks install.sh README.md >/dev/null; then echo "FAIL personal path found"; fail=1; fi
[ $fail -eq 0 ] && echo "all checks passed ($(ls -d skills/*/ | wc -l | tr -d ' ') skills)"
exit $fail
