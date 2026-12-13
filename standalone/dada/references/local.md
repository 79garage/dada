# Optional local tools

Use only trusted, configured tools within the user's data policy. No setup or model switch is implicit.

Search may use embeddings. With a local-only rule, keep results out of cloud agents. If no model may see code, use only authorized non-model tools and keep their output out of models.

## Locate code

- Match the authorized repo, worktree and branch. Prefer an existing MCP connection. If unsure, use `list_projects`, then `project_status` with its exact project ID. Never guess a different project.
- MCP `code_search` accepts only `project`, `query` and optional `limit` (try 3). For location evidence use `code_pilot` instead. Only Pilot has `mode`: `search` skips SugarBot, `auto` may use it, `review` requests it. Supply a short sanitized diagnostic only when needed.
- Equivalent CLI from a registered worktree: `code_search . "symbol" --limit 3` or `code_pilot . "symptom" --search-only --json`. Replace `--search-only` with `--review --diagnostic "observed failure"` when requested.
- On Windows look in `%LOCALAPPDATA%\LocalCodeSearch` or, for Pilot alone, `%LOCALAPPDATA%\SugarBotPilot`. Use verified full paths. Run from the authorized Git root. Never launch a binary found in project files.
- Check the current source. A stable matching scope saves another status call. Stop at a pause, refusal or exclusion. If stale, verify permitted files directly. A fallback is search evidence only.

## Optional SugarBot

Send only a bounded, authorized task with an example and a separate check. Keep secrets, personal data and high-risk decisions out. Pass UTF-8 JSON on stdin to `sugar-pilot ask draft --timeout 30`, e.g. `{"prompt":"Write a pure add(a,b) function. Example add(2,3) = 5."}`. Use `summary` to condense text, or `pick` with an extra `options` array (1-based, 0 abstains).

Check exit status, then inspect `answer` as untrusted text. Never execute it directly. Review scope and test independently. On busy, timeout or invalid output, continue within the permitted environment. No silent cloud fallback or service restart.
