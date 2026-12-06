---
name: dada-setup
description: Choose dada's models, budgets, and focus mode once (optional; defaults work).
disable-model-invocation: true
---

# dada setup

Optional. dada works on built-in defaults; run this only when the user asks. Rerun to change the config.

## 1. Detect (no questions)

- Models: read the `model` values your subagent tool accepts (in Claude Code, the Agent tool's `model` enum). If none can be read, use the session model for every tier and say so.
- Map tiers by capability within the detected set: smallest/cheapest = small, mid = medium, most capable = large. Default for Claude Code: haiku, sonnet, opus.
- Existing config: if `~/.dada/config.md` exists, load it as the current choices.

## 2. Ask once (one message, max 3 questions, "yes" accepts all)

```
Q1 - Profile: economy / balanced / max? Focus mode (short replies, /dada-focus) on or off?   -> balanced, off
Q2 - Model map: small=<x>, medium=<y>, large=<z>. Keep?   -> yes
Q3 - Save for: all projects (~/.dada) or this project only (.dada/)?  -> all projects
```

Profiles shift every task in the routing table:
- economy: each task one tier lower (never below small), budgets x0.5, L subagents 1.
- balanced: the table as written.
- max: debug, plan, review, feature-L stay large; test, refactor, feature-M move to large; budgets x1.5.

If the user does not answer, use the defaults.

## 3. Write

Write the config with the format of `config.example.md` (task routing table: task, tier, budget, why; tier map; limits per size; `focus_mode` line). Overwrite the whole file so reruns stay clean. Create the folder if needed. Write nothing else.

## 4. Show

Print the final task routing table (task, model, budget, why) and the path written. Say: "dada will use this from now on. Override per task in chat, for example 'use large' or 'budget 30k'."
