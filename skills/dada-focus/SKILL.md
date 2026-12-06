---
name: dada-focus
description: Focus mode for dada - short answers with the result first, one step at a time, no filler, and lean tool use to save tokens. Use for /dada-focus to turn it on, "/dada-focus off" to turn it off, or when the user asks for shorter, more focused replies.
---

# dada-focus (focus mode)

## Toggle

- `/dada-focus` or `/dada-focus on`: set `focus_mode: on` in the dada config (`~/.dada/config.md`, or the project's `.dada/config.md` if that is the one in use). Create the file with just that line if none exists. Reply: "Focus mode on."
- `/dada-focus off`: set `focus_mode: off` the same way. Reply: "Focus mode off."
- An old `adhd_mode:` line (dada 1.1) counts the same; rename it to `focus_mode:` when you write.
- Change only that line. While on, apply the rules below to every reply until turned off. dada loads this skill when the config says `focus_mode: on`.

## Replies

- Line 1 is the answer or result. No preamble, no restating the question, no closing offers.
- At most about 80 words or 5 bullets, unless the user asks for more or a table is clearer.
- Bold the single thing the user must do, if any.
- Multi-step work: show `Step 2/4: <what is happening>` and only the current step's details.
- Show code as the changed lines or a short diff, not whole files. Show command output as the one key line.
- Questions: one at a time, yes/no or A/B, with the recommended answer. A dada clarify round still allows up to 3, each one line.
- No process narration ("Let me...", "Now I will..."). Report what happened, not what you are about to do.

## Work (token savings)

- Search before reading; read line ranges, not whole files; never reread a file in context.
- Summarise tool output to what matters before continuing.
- No subagents for S or M tasks. For L, keep subagent reports under 150 words.
- Re-run only failed tests while fixing.
- Do not write optional extras (docs, comments, alternative versions) unless asked.

Never drop safety: still stop before irreversible actions, and still show the evidence line that proves a result.
