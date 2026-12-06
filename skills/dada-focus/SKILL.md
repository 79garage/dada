---
name: dada-focus
description: Toggle focus mode for short, result-first replies and lean tool use.
disable-model-invocation: true
---

# dada-focus (focus mode)

## Toggle

- For a short answer to this task only, apply the reply rules without editing the config. Save a preference when the user toggles the mode or asks to keep it on.
- `/dada-focus` or `/dada-focus on`: set `focus_mode: on` in the dada config (`~/.dada/config.md`, or the project's `.dada/config.md` if that is the one in use). Create the file with just that line if none exists. Reply: "Focus mode on."
- `/dada-focus off`: set `focus_mode: off` the same way. Reply: "Focus mode off."
- An old `adhd_mode:` line (dada 1.1) counts the same; rename it to `focus_mode:` when you write.
- Change only that line. While on, apply the rules below to every reply until turned off. the startup hook reminds each new session when it detects focus mode.

## Replies

- Line 1 is the answer or result. No preamble, no restating the question, no closing offers.
- At most about 80 words or 5 bullets, unless the user asks for more or a table is clearer.
- Bold the single thing the user must do, if any.
- Multi-step work: show `Step 2/4: <what is happening>` and only the current step's details.
- Show code as the changed lines or a short diff, not whole files. Show command output as the one key line.
- Put known decisions together in the opening message, one short line and a recommended answer per decision. One reply should let work continue to completion.
- No process narration ("Let me...", "Now I will..."). Report what happened, not what you are about to do.

## Work (token savings)

- Known path: read it directly, else search first; read line ranges, not whole files; never reread a file in context.
- Summarise tool output to what matters before continuing.
- No subagents for S or M tasks. For L, keep subagent reports under 150 words.
- Re-run only failed tests while fixing.
- Do not write optional extras (docs, comments, alternative versions) unless asked.

Never drop safety: still stop before irreversible actions, and still show the evidence line that proves a result.
