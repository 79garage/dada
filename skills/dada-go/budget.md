# dada budget and models (L tasks and subagents only)

Read the first config that exists, once: `.dada/config.md` in the project, then `~/.dada/config.md`. None: use these defaults and do not block on setup (`/dada-setup` changes them).

Tiers are host-neutral. A tier resolves to: config `<host>.<tier>` (e.g. `openbot.large`), else config `<tier>`, else the host preset in `models.md` (Claude Code: haiku, sonnet, opus, fable; Codex: gpt-6-luna, gpt-6.2-sol, gpt-6.2-astra; max only when asked or large fails), else the session model. Never send one vendor's name to another host. Which tier fits which role: `models.md` in this folder.

| Task | Tier | Budget |
| --- | --- | --- |
| search or summary subagent, handoff | small | 10-20k |
| test, refactor, feature M | medium | 60-80k |
| feature L, plan, debug, perf, review | large | 40-250k |

Limits: M 15 files / 0 subagents / 3 fix attempts; L 40 / 3 / 5.

For L, print one start line, then go:
`dada: feature · L · budget ~250k · main: large = opus (cross-module design) · helpers: small = haiku (search) · review: large, other model`
Name the real model after `=`; when a tier is unresolved write `session model`, e.g. `main: large = session model`.

- Subagents only for L, only for independent read-heavy work or disjoint files, at most 3. Brief each with file paths, never pasted content; pass the tier's model; ask for a report under 150 words.
- The main session cannot switch its own model: if it is two tiers off, say so once.
- User overrides in chat win ("budget 30k", "use large").
- Near the budget, stop and report done, left, and the estimate to finish.
- Reviews use a different model from the author when one is available.
