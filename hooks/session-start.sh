#!/bin/sh
# dada SessionStart hook. Silent unless focus mode is on, so it costs no tokens by default.
for f in "${CLAUDE_PROJECT_DIR:-$PWD}/.dada/config.md" "$HOME/.dada/config.md"; do
  if [ -f "$f" ]; then
    focus=$(sed -n -e 's/^focus_mode: *\([a-z]*\).*/\1/p' -e 's/^adhd_mode: *\([a-z]*\).*/\1/p' "$f" | head -n 1)
    [ "$focus" = on ] && echo "dada focus mode on: line 1 is the result; max ~80 words or 5 bullets; one step at a time; no preamble or narration; show only changed lines and one key output line. /dada-focus off to stop."
    exit 0
  fi
done
exit 0
