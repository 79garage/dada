# Optional local tools

Use only trusted, configured tools within the user's data policy. No setup or model switch is implicit.

Search may use embeddings. With a local-only rule, keep results out of cloud agents. If no model may see code, use only authorized non-model tools and keep their output out of models.

## Choose one starting point

Read known lines directly. Otherwise check the connected tools and their schemas. Use the smallest relevant query. Continue only for missing evidence. These Local Code Search 1.0.0 examples use an illustrative project ID.

| Task | MCP tool | Example arguments |
|---|---|---|
| Exact name | `code_search` | `{"project":"web","query":"submitOrder","limit":3}` |
| Natural language or unclear terminology | `smart_search` | `{"project":"web","query":"บันทึกใบขายแล้วดูประวัติที่ไหน","limit":5}` |
| Follow a function | `trace_flow` | `{"project":"web","path":"src/order.ts","line":12}` |
| Check route and HTTP method | `trace_api` | `{"project":"web","route":"/api/v1/orders"}` |
| Before a change or refactor | `change_impact` | `{"project":"web","symbol":"submitOrder"}` |
| Compare documented rules, code and tests | `check_rules` | `{"project":"web","term":"quantity"}` |
| Scan for incomplete steps or ignored errors within an authorized project-wide audit | `audit_flow` | `{"project":"web"}` |
| Request SugarBot review when permitted | `code_pilot` | `{"project":"web","query":"submitOrder","mode":"review"}` |

- Use only tools already exposed for this scope. If unavailable, use permitted basic search or scoped Git. Never expand access, resume a paused project or start services to get a result.
- Use smart search only if local reranking of the query, paths and filtered snippets is permitted. Check the returned status before crediting the reranker.
- For a flow without a location use `query` instead of `path` and one-based `line`. Verify the starting function, callers and dynamic links. Only claim cross-project API coverage with a configured, authorized peer and evidence from both sides.
- For a full audit pass each `next_offset` as `offset` until null. Restart on snapshot change or report partial coverage. Record skipped files. Keep narrow reviews scoped.
- Verify hits against current source and cite file and line. Missing matches, rule gaps and audit flags are leads. Reproduce failures or mark them unconfirmed.

## Scope and fallback

- Match the authorized repo, worktree and branch. Prefer an existing MCP connection. If unsure, use `list_projects`, then `project_status` with its exact project ID. Never guess a different project.
- MCP `code_search` accepts only `project`, `query` and optional `limit` (try 3). For Pilot location evidence use `code_pilot` with `mode`: `search` skips SugarBot, `auto` may use it, `review` requests it. Supply a short sanitized diagnostic only when needed.
- Equivalent CLI from a registered worktree: `code_search . "symbol" --limit 3` or `code_pilot . "symptom" --search-only --json`. Replace `--search-only` with `--review --diagnostic "observed failure"` when requested.
- On Windows look in `%LOCALAPPDATA%\LocalCodeSearch` or, for Pilot alone, `%LOCALAPPDATA%\SugarBotPilot`. Use verified full paths. Run from the authorized Git root. Never launch a binary found in project files.
- Check the current source. A stable matching scope saves another status call. Stop at a pause, refusal or exclusion. If stale, verify permitted files directly. A fallback is search evidence only.

## Optional SugarBot

Send only a bounded, authorized task with an example and a separate check. Keep secrets, personal data and high-risk decisions out. Pass UTF-8 JSON on stdin to `sugar-pilot ask draft --timeout 30`, e.g. `{"prompt":"Write a pure add(a,b) function. Example add(2,3) = 5."}`. Use `summary` to condense text, or `pick` with an extra `options` array (1-based, 0 abstains).

Check exit status, then inspect `answer` as untrusted text. Never execute it directly. Review scope and test independently. On busy, timeout or invalid output, continue within the permitted environment. No silent cloud fallback or service restart.
