---
name: dada-setup
description: Choose dada's models, budgets, and focus mode once, or show which model each tier uses.
disable-model-invocation: true
---

# dada setup

Ordinary tasks work with the balanced defaults in `../dada-go/budget.md`. Configure only when requested. A one-task override stays in chat.

When setting a profile, balanced estimates in thousands of tokens are 20 for a quick fix or question, 10 for a handoff, 60 for tests or review, 80 for a medium feature or refactor, 40 for a plan, 150 for debugging or performance, and 250 for a large feature. Economy halves the estimates, lowers the model tier by one and uses up to one worker. Max multiplies estimates by 1.5 and promotes medium tasks to large models. Apply estimates only where the user has not set a value.

1. Identify the effective file: project `.dada/config.md` wins over `~/.dada/config.md`. Read the effective file and show its path. If both are absent, use the user file for a new preference unless the user requests this project only. Show current settings without writing for an inspection request.
2. Honor named settings directly. For an open-ended setup request, ask once about the desired changes together: cost profile (economy, balanced or max), optional focus mode, scope, and dada-computer-use (browser control; recommend it for web work). Recommend keeping the active choices; offer a different model map only when the user wants one. Use model identifiers accepted by the host, falling back to its current model. Wait for the choice.
3. Save only requested changes in the chosen file. A partial file is valid. For example, selecting economy for the current project only needs one line, `# profile: economy`, in the project file. Use `focus_mode: on` or `off`; accept the legacy `adhd_mode` key and migrate it when editing that setting. Preserve other keys, comments, custom models and explicit budget overrides. Support existing full task tables and size-limit sections. When switching profiles in a full table, update former preset values to the new preset and retain custom values. If the user explicitly edits the global file while a project file takes precedence, explain which file this project will read.
4. Report the path and changed values. No-op requests need no rewrite.

Models: tiers are small, medium, large, max. On a non-Claude host save `<host>.<tier>: <name>` (hosts: claude, codex, chatgpt, openbot, cursor, other; presets and their checked date live in `../dada-go/models.md`) and keep plain keys. For "which model" or before mapping, run `python3 scripts/which_models.py --host <host>` from this folder (read-only, prints model names only, never keys) and show its lines. If it finds no session model, ask the user once to read it from the host (Claude Code `/model`, Codex `/model`, OpenBot `openbot status` or the WebUI, Cursor or ChatGPT model picker), then save it. If a preset name is rejected, save the host key with the name the host lists.

Local AI (only when the user runs setup or asks): follow `../dada-local/setup.md`.

Browser control (yes, or asked): follow `computer-use.md` here.
