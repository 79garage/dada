---
name: dada-setup
description: One-time dada setup - detect available models, pick a cost profile, and write the dada config with a task-to-model table. Use for /dada-setup, "configure dada", or to change dada's models or budgets.
---

# dada setup

Runs once. Afterwards dada reads the config and never asks again. Rerun only to change it.

## Auto mode (first run, triggered by the session hook or a missing config)

Do not block the user's task. Detect (step 1), write the balanced defaults (step 3) at once, then add one line to your first reply: "dada is set up with defaults (balanced, focus mode off). Say 'dada setup' to change models or budgets." Then do the user's task. Only run the questions below when the user asks.

## 1. Detect (no questions)

- Models: read the `model` values your subagent tool accepts (in Claude Code, the Agent tool's `model` enum). If none can be read, use the session model for every tier and say so.
- Map tiers by capability within the detected set: smallest/cheapest = small, mid = medium, most capable = large. Default for Claude Code: haiku, sonnet, opus.
- Existing config: if `~/.dada/config.md` exists, load it as the current choices.

## 2. Ask once (one message, max 3 questions, "yes" accepts all)

```
Q1 - Profile: economy / balanced / max? Focus mode (short replies, /i-have-adhd) on or off?   -> balanced, off
Q2 - Model map: small=<x>, medium=<y>, large=<z>. Keep?   -> yes
Q3 - Save for: all projects (~/.dada) or this project only (.dada/)?  -> all projects
```

Profiles shift every task in the routing table:
- economy: each task one tier lower (never below small), budgets x0.5, L subagents 1.
- balanced: the table as written.
- max: debug, plan, review, feature-L stay large; test, refactor, feature-M move to large; budgets x1.5.

If the user does not answer, use the defaults.

## 3. Write

Write the config with the format of `config.example.md` (task routing table: task, tier, budget, why; tier map; limits per size; `adhd_mode` line). Overwrite the whole file so reruns stay clean. Create the folder if needed. Write nothing else.

## 4. Show

Print the final task routing table (task, model, budget, why) and the path written. Say: "dada will use this from now on. Override per task in chat, for example 'use large' or 'budget 30k'."
