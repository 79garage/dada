#!/bin/sh
# dada SessionStart hook: prints one short line into the session context. Reads only; writes nothing.
cfg=""
for f in "${CLAUDE_PROJECT_DIR:-$PWD}/.dada/config.md" "$HOME/.dada/config.md"; do
  if [ -f "$f" ]; then cfg="$f"; break; fi
done
if [ -z "$cfg" ]; then
  echo "dada: not set up yet. On the user's first request, run the dada-setup skill in auto mode (save defaults, no questions), then handle the request with the dada-go skill."
  exit 0
fi
profile=$(sed -n 's/^# profile: *//p' "$cfg" | head -n 1)
focus=$(sed -n -e 's/^focus_mode: *\([a-z]*\).*/\1/p' -e 's/^adhd_mode: *\([a-z]*\).*/\1/p' "$cfg" | head -n 1)
echo "dada active (profile ${profile:-balanced}, focus mode ${focus:-off}, config $cfg). For any coding request, use the dada-go skill; it picks the playbook."
