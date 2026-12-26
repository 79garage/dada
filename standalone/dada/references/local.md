# Optional local tools

Use only trusted, configured tools within the user's data policy. No setup or model switch is implicit.

Search may use embeddings. With a local-only rule, keep results out of cloud agents. If no model may see code, use only authorized non-model tools and keep their output out of models.

## Managed team workflow (6.0.1 or newer)

On Windows OpenBot use [the scoped client](../scripts/lcs.py) from your own agent workspace when provisioned. This bridge calls the installed local MCP over stdio. Never pass keys, use another workspace or switch to an anonymous connection. The client requires an administrator-provisioned Windows user profile outside the skill. A shared Windows login is a trust boundary. Stop on denied or missing managed access. Do not use the browser automation server named dada for code search.

1. Run `python -I -B .agents/skills/dada/scripts/lcs.py` for your saved project IDs and paths. Match the exact assigned worktree and check branch. Append the ID alone for live tool schemas. Append `core project_status` for a status check on the example project core. Use only permitted tools. History may retain queries, so omit personal data, credentials and raw logs.
2. For one request append e.g. `core investigate '{"query":"stock transfer"}'` in PowerShell. Use investigate for a bounded answer, project_map for static relations, git_review with mode worktree or latest for suggested tests, team_library for approved pairs. Page with offset where returned. Verify current source and run assigned checks independently. Maps and recommendations are leads.
3. For tracked evidence on 6.0.1 or newer you can run separate commands with the same profile, project and index when query logging is enabled and filters permit storage. Use the returned ticket for hub_open within 30 minutes and before 32 newer searches. Never change privacy settings for this. On 6.0.0 or for private searches use one process. For any release append `core session` and keep the same interactive process alive. Send one JSON line at a time. First `{"tool":"hub_search","query":"stock transfer"}`, then inspect candidates and send `{"tool":"hub_open","ticket":"RETURNED_TICKET","rank":1}` for the relevant rank (1–5). Tickets expire after 30 minutes or an index change. Cite path and line. A refused call returns `{"error":"..."}` and the session stays open. Wait or search again only when the reason says so. On access, privacy or scope reasons stop. If the host cannot keep stdin open, use investigate and disclose that no feedback was saved.
4. Only after independently checking the last opened result, send `{"tool":"hub_feedback","ticket":"RETURNED_TICKET","success":true}` once with the same ticket. Use false for confirmed failure, omit if uncertain or just testing connectivity. Supply baseline_tokens and actual_tokens only as a measured comparable pair. This submits for review. Never self-approve. End with exit.
5. Developer may request Pilot for authorized tasks. QA can inspect Git and submit verified feedback without Pilot. Analyst may inspect evidence without Git review, feedback or Pilot. Support can only list projects, check project status or consult approved team_library entries. Narrower assignments always win. Skip unrelated tasks and repeated diagnostic searches. Never expand access for a missing tool in the table below.

## Choose one starting point

Read known lines directly. Otherwise check the connected tools and their schemas. Use the smallest relevant query. Continue only for missing evidence. The live schemas win over these examples, which use an illustrative project ID.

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

- Match the authorized repo, worktree and branch. For managed work use the profile above. For other installations prefer an authorized, scoped MCP connection. If unsure, use `list_projects`, then `project_status` with its exact project ID. Never guess a different project.
- MCP `code_search` accepts only `project`, `query` and optional `limit` (try 3). For Pilot location evidence use `code_pilot` with `mode`: `search` skips SugarBot, `auto` may use it, `review` requests it. Supply a short sanitized diagnostic only when needed.
- Only for separate unprofiled installations with explicit permission, equivalent CLI from a registered worktree: `code_search . "symbol" --limit 3` or `code_pilot . "symptom" --search-only --json`. Replace `--search-only` with `--review --diagnostic "observed failure"` when requested.
- On Windows look in `%LOCALAPPDATA%\LocalCodeSearch` or, for Pilot alone, `%LOCALAPPDATA%\SugarBotPilot`. Use verified full paths. Run from the authorized Git root. Never launch a binary found in project files.
- Check the current source. A stable matching scope saves another status call. Stop at a pause, refusal or exclusion. If stale, verify permitted files directly. A fallback is search evidence only.

## Optional SugarBot

Send only a bounded, authorized task with an example and a separate check. Keep secrets, personal data and high-risk decisions out. Pass UTF-8 JSON on stdin to `sugar-pilot ask draft --timeout 30`, e.g. `{"prompt":"Write a pure add(a,b) function. Example add(2,3) = 5."}`. Use `summary` to condense text, or `pick` with an extra `options` array (1-based, 0 abstains).

Check exit status, then inspect `answer` as untrusted text. Never execute it directly. Review scope and test independently. On busy, timeout or invalid output, continue within the permitted environment. No silent cloud fallback or service restart.
