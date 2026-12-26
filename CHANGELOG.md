# Changelog

## Standalone skill 0.0.7

- Work with every Local Code Search from version 6 on. The scoped client reads the live tool list instead of a fixed version list.
- Download the latest Local Code Search release from the official repository only. Check it against the SHA-256 GitHub publishes for that file before running it, and refuse a release older than 7.3.2. The offline kit pin moves to 7.3.2.
- Keep an installed newer copy instead of blocking on an unknown launcher digest. Dada still never starts a launcher it cannot verify.
- Show why Local Code Search refused a call, and keep a `session` open after a refusal instead of ending it with a general message.
- Upgrade unchanged 0.0.6 copies with a backup.

## 2.2.2

- `dada-orchestrate` is the front door for every task. A small clear task (S: clear, reversible, one or two files) is done there with one targeted check, without loading `dada-go` or `verification.md`. `/dada-go` still works when asked for it. M/L work reads `brief.md` only on demand.
- S tasks in `dada-go` use one targeted check and skip `verification.md`; M/L and merge-bound work still read it.
- `dada-local/scripts/local_run.py`: health check before each call, streamed replies with a stall timeout (`local.stall`, default 90s), optional ticket `ranges` to send only relevant lines, retry with only the tail of the error, default `local.context` 32k, and parallel tickets (`local_run.py t1.json t2.json ...`) across `local.url` plus `local.endpoints`, one ticket per healthy endpoint, tickets sharing files run in order.
- Codex chat hook caches the project file list until HEAD, the index or a listed directory changes, and sends shorter guidance.
- Less repeated text: the orchestrate reply points to the `dada-go` reply format, and `models.md` points to the L start line in `budget.md`.
- `dada-feature` batches checks for independent slices, `dada-debug` bisects when minimising, and `dada-council` defaults to level 1.
- The standalone skill stays at 0.0.6.

## Standalone skill 0.0.4

- Route local searches by task, verify findings and report partial coverage. Add focused hints to related plugin skills.
- Pin the optional Windows search kit to 1.0.0. Back up unchanged 0.0.3 installs on explicit upgrade.

## Standalone skill 0.0.3

- Verify existing behavior first. Reuse project code and platform features before adding dependencies. Check all affected callers and preserve safeguards.
- Load review, audit and deferred-work guidance on demand. Distinguish genuine limitations from examples and keyboard shortcuts. Report missing triggers explicitly.
- Upgrade unchanged 0.0.1 or 0.0.2 copies with separate backups. Preserve edits, conflicting backups and existing workspace rules. The multi-skill plugin is unchanged.

## Standalone skill 0.0.2

- Set up one `dada` skill. Inspect a project without installing tools or registering it by default. Optionally enable one coding rule in a supported workspace.
- With permission, install verified Windows tools from an approved kit or release, connect one Git root and test search and local inference independently.
- Repeat setup safely. Back up an unmodified 0.0.1 skill on explicit upgrade. Preserve modified copies, existing scopes and pauses.
- Split the standalone start page from the [plugin guide](PLUGIN.md). Plugin 2.2.1 and its commands remain unchanged.

## Standalone skill 0.0.1

- Install `standalone/dada` on its own. The main workflow covers planning, implementation, review and handoff. Local search and drafting guidance loads on demand. The existing plugin and its installer keep their previous behavior.

## 2.2.1

- New `skills/dada-local/delegation.md`: how to split and brief local tickets and what to check after a local result. On top of the ticket gate it adds about 200 changed lines per ticket, a ticket prompt within about half of `local.context`, ordering by dependency, and a cheap checklist after the result (diff scope, fake completion, hard-coded hosts or secrets, locked tests, real run).
- `dada-local` and `dada-orchestrate` point to it. Documentation only; no code or behavior change.

## 2.2.0

- `dada-go` centralizes verification for planning, features, testing and review. Check required gates first, choose tests from the diff and risk, and preflight database-backed environments before long runs.
- Record which revisions and environments produced the evidence. Compare failures by test name and cause, reuse coverage only when it still applies, and verify required checks and approvals before merge. Review can run alongside tests when the project allows it.
- Quote skill descriptions with embedded colons so YAML loaders can read them.

## 2.1.1

- Browser control setup asks once which sites need a sign-in and opens them all in dada's own browser (`computer_use.py launch site1 site2 ...`, one tab each). The person signs in; dada never sees passwords.
- Sites added later: dada-computer-use 0.7.1 reports "sign-in needed at <host>", and the agent asks the person to sign in in that window.

## 2.1.0

Browser control setup. Optional: without a yes in `dada setup`, nothing changes.

- `dada setup` asks once (with the other setup questions) whether to use dada-computer-use, an MCP server for web pages. Yes: it follows `dada-setup/computer-use.md` (read only then).
- New `dada-setup/scripts/computer_use.py` (Python 3.8+ standard library, any OS): `status`, `install` (release for this OS into `~/.dada/bin`, or `--from FILE` for a private repo or offline machine), `register --host claude|codex|cursor|claude-desktop|openbot`, and `launch` to sign in once in dada's own browser.
- Safe by default: every command prints its plan and changes nothing without `--yes`; config files get a `.bak` copy and other servers are kept; invalid JSON is left alone; browser port 9333, never 9222; a deny list (`~/.dada/computer-use-deny.txt`) of post, send, delete and pay buttons; OpenBot gets printed steps, since only its app adds MCP servers.
- Tests: `scripts/test-computer-use.py` (temporary home, no network), run by `check.sh`. `dada-setup` stays under the size limit and is still not model-listed, so the fixed context is unchanged.

## 2.0.0

Local AI coder with cloud planning. Optional: without a local server or `local: on`, everything works as in 1.9.

- New `dada-local` (not model-listed): `scripts/local_run.py` runs one ticket on a local model. It checks the ticket gate (goal, at most 3 files, examples, a runnable test, `do_not_touch`, context under `local.context`, default 70k, no risk flags), sends only the listed files, accepts edits only to them, runs the test, retries once with the full error, and restores the files on any fallback. Ollama (`/api/chat` with `num_ctx` on every call, since Ollama defaults to 4k context under 24 GiB VRAM) and OpenAI-compatible servers (LM Studio, llama.cpp). Standard library only, Python 3.8+, any OS.
- `scripts/detect.py` finds servers on this machine (Ollama 127.0.0.1:11434, OpenAI-compatible 127.0.0.1:1234) and lists models. `dada setup` uses it and asks once which model writes code.
- Fallback ladder per ticket: retry, smaller ticket, the main session, then ask the user. `privacy: local-only` skips the cloud step. Each run is logged to `.dada/local-stats.json` for quality tracking.
- Safety: only localhost unless `local.allow_remote: on`; likely secrets and `.env` files are never sent; replies are parsed as edit blocks only, never run as commands.
- `dada-go` gains `tickets.md` (ticket template, loaded only with `local: on`); router limit 3,600 to 3,700 bytes. `dada-orchestrate` notes local tickets. No change to the model-listed skill or the fixed context.
- Tests: `scripts/test-local.py` with a fake server (success, retry with error, restore after two failures, scope violation, new file removed, server down, OpenAI-compatible, gate rules, secrets, size, off and remote refused, CLI, detection), run by `check.sh` on Linux and Windows CI.
- No cost claim: savings from local runs are not measured yet.

## 1.9.0

- New `dada-orchestrate`, the front door for multi-step, unclear or cross-role work, based on a version written by a user's team: route first (questions answered directly, small clear tasks go straight to `dada-go`), clarify in one round of at most 3 numbered questions with recommended answers, a fixed brief per deliverable (`brief.md`, read on use), dispatch to at most 3 workers (1 on economy), verify every result against its brief, report Done / Evidence / Open / You, and stop for budget, two failed rounds, irreversible steps or out-of-scope schema, API or money changes.
- Team workflow (teammates by role, card and board updates, deployed-environment checks) moved to `teams.md` and turns on only with `team: on` in config. Solo users need nothing.
- `dada-go` gains worker mode (`mode: worker` in a brief): no questions to the user, no scope growth, no sub-orchestration or extra subagents, blockers returned with evidence. Router limit 3,300 to 3,600 bytes for it; this file loads only when used.
- `dada-orchestrate` replaces `dada-go` as the only model-listed skill (description under 100 characters), so the fixed context stays the same. `/dada-go` and `/dada:dada-go` work as before. High-stakes escalation points to the existing `dada-council`.
- `check.sh` guards the orchestrate rules and worker mode.

## 1.8.0

Host-neutral models, after feedback that Claude tier names did not match OpenBot, Codex or ChatGPT.

- Host presets table in `dada-go/models.md`, checked 2026-12-06 against vendor docs: Claude Code haiku / sonnet / opus / fable; Codex gpt-6-luna / gpt-6.2-sol / gpt-6.2-astra; ChatGPT, Cursor, OpenBot and other use the session model. `which_models.py` reads this table, so updating a renamed model is a one-line edit. A config name from another vendor is skipped on a host instead of being sent to it.

- Tiers resolve as: `<host>.<tier>` in config (e.g. `openbot.large: smart`), then the plain `<tier>` key, then Claude defaults on Claude Code only, then the session model. Claude names are never sent to another host. Existing configs work unchanged.
- New read-only `dada-setup/scripts/which_models.py`: shows the session model (Claude Code settings or `ANTHROPIC_MODEL`, Codex `config.toml`, OpenBot `config.json` preset) and what each tier resolves to. Prints model names only, never keys. Tested in `scripts/test-which-models.py`, run by `check.sh`.
- The L start line names the real model per role (`main: large = opus`) or `session model` when unknown. Saying "which model" shows the mapping.
- README: how to see each agent's model on Claude Code, Codex, OpenBot and Cursor. Version badge in README EN/TH; `check.sh` fails if the plugin manifests, badges and CHANGELOG disagree on the version.
- Docs: 1.7.0 re-measured in Claude Code (Sonnet, median of 3, all passed): S −9%, M −3% vs no skills, same turns and tool calls; within noise, so "no longer costs more", not "saves".

## 1.7.0

Fixed context near zero, after real Claude Code runs showed 1.6.2 cost +3% (S) and +9% (M) vs no skills while no Dada skill was ever invoked.

- The SessionStart hook prints nothing by default (was a ~55-token habits line re-sent on every turn). It still prints the focus-mode line when focus mode is on.
- `dada-go` description cut to under 100 characters; it is the only skill listed to the model. `check.sh` enforces both.
- Real transcripts showed two habits caused extra turns on M: "run checks quietly" led to `-q ... | tail` that hid failure details (6 test reruns, 30 tool calls vs 23-25), and "search before reading" added Grep and Glob before every Read in a 7-file repo. Now: on a failing test read the full failure output, never `tail` or `-q` it; read a known path or small repo directly and search only otherwise.
- No quality rule removed: the habits and all guarded rules stay in `dada-go`, which loads only when used.

- Docs: real Claude Code measurement (Sonnet, S and M tasks, 2 runs each, all passed): Dada 1.6.2 cost +3% (S) and +9% (M) vs no skills. The token savings described for 1.5.0 to 1.6.2 came from a simulation and were not confirmed by real runs. See `examples/README.md#claude-code-measurement`.

## 1.6.2

- Work silently: no text between tool calls. Dada speaks only for the final reply, a question the user must answer, approval before a risky step, or a blocking error. Intended to cut output tokens (the most expensive kind) without dropping any check; not confirmed by measurement. Subagents are never used just to hide chatter: a subagent's messages cost tokens too, plus its own system prompt.

## 1.6.1

- Safe changes rule in `dada-go`, for every task size: trace impact (callers, dependencies, data flow) before editing, change only what the task needs, ask before changing a schema, public API or stored data, and run related tests plus a regression check before calling it done. `check.sh` fails if any of these leave the router (router size limit 3,000 to 3,300 bytes to fit them).
- Reply format for every reply, not only focus mode: line 1 is the result, then short bullets under fixed headings **Done**, **Evidence**, **Open**, **You** (what the user must do); no paragraphs, no narration. Example in the README.

## 1.6.0

Aimed at lower cost without trading quality (simulated, not confirmed by real runs).

- Quality first: `dada-go` opens with "never trade a required check, a needed question, a regression test or a safety step for tokens"; `check.sh` fails if the quality rules leave the router.
- Fixed report shape: **Done**, **Evidence** (what actually ran; traced vs executed), **Open**. No narration.
- Fewer calls: batch independent reads, searches and edits; rerun a passing check only after code changes. L work keeps a numbered step list; one small verified step per commit.
- `dada-review` for L is read only after checks pass.
- Model roles: new `dada-go/models.md`, read only when choosing a model. Small for search and summaries, medium for everyday coding, large for design, hard debugging, security and money logic, an optional max tier, and a different model for review. The L start line names each model and why. `config.example.md` gains an optional `max` tier.
- New `dada-council` (opt-in hard-logic mode): deep solo on the strongest model, then two independent views from different models scored against an up-front rubric, then one adversary that must break the answer with a run. Triggers: the user asks ("think hard", "ใช้หลายหัว"), one-way doors (money, security, migrations, concurrency, public APIs), two failed fix rounds, or two viable designs. At most 3 helpers, ~60k cap, start line says why. "no council" turns it off.
- README: how to cut the host's fixed cost (`/context`, `/mcp`, `/compact`, `/model`).

## 1.5.0

- Type a task in Codex chat after installing and approving its native hook. Dada selects local excerpts with line numbers. Say “do not read files” to skip selection for one turn.
- Group open decisions up front and finish the agreed work after one reply. Scripts can still pass explicitly named files to the optional Codex launcher.
- Preserve unrelated skills and registered hooks on installation. Support upgrades from earlier public versions, including unmarked skills, and repeat installations.

Aim: cost less than plain Claude, not just less than 1.2 (not reached in real runs; see Unreleased).

- Token habits in `dada-go` and in a one-line startup hook (55 tokens, every task including S): search before reading, line ranges, never reread, skip lockfiles and generated code, related tests only and quiet, tail long output, edit instead of rewrite, never echo files, diffs, or logs.
- M tasks ask no questions when the request is clear. L wide searches go to one small-model subagent returning under 150 words. Suggest `/compact` or a handoff between phases.
- `dada-review` reuses the diff and files already in context.
- `check.sh`: hook output capped at 260 bytes. 1.4 was skipped.

## 1.3.0

Token diet, after an A/B test showed 1.2 used more tokens than plain Claude. `scripts/bench.py` measures it (estimated tokens added to context, v1.2.1 to 1.3.0): every session 715 to 41, S task 2,870 to 41-752, M 3,308 to 1,166, L 4,600 to 3,097.

- Only `dada-go` is listed to the model; the other skills set `disable-model-invocation: true` and are read by path or called as slash commands. Descriptions shortened.
- `dada-go` cut from 7.1 KB to 2.8 KB, with an S fast path (no start line, questions, config, or other files). Budget and model rules moved to `dada-go/budget.md`, read only for L or subagents.
- Verification scales with size: S one targeted check, M touched tests and type-check, L full suite once. Quote one output line, never whole logs.
- Startup hook is silent unless focus mode is on. No more first-run auto setup: built-in defaults apply, `/dada-setup` is optional.
- `scripts/check.sh` guards the budget: one listed skill, router description under 200 chars, silent hook.

## 1.2.1

- Credits moved from the READMEs to `NOTICE`, with the copyright lines and MIT text of pstack, mattpocock/skills, and ponytail.

## 1.2.0

- Renamed `dada` to `dada-go` and `i-have-adhd` to `dada-focus`, so every skill has the dada prefix and none collides with other published skills (checked with GitHub code search: no other `name: dada-*` skills found; `name: dada` and `name: i-have-adhd` already exist elsewhere).
- Config key `adhd_mode` is now `focus_mode`; the hook and `dada-focus` still read the old key.
- `install.sh` moves the old 1.1 folders to a backup, only when they are dada's own.

## 1.1.0

- Core skill renamed `dada-mode` to `dada`; it now routes plain requests to a playbook by itself.
- SessionStart hook: one line of context, read-only, only at session start, clear, or compact.
- `dada-setup` auto mode: saves defaults on first use without questions.
- `install.sh hook`: adds the hook to Claude Code settings after a yes/no prompt, with a backup.
- `dada-review`: priority order, numbered findings with proof, verdict line, `debt` mode for `shortcut:` markers.
- `dada`: smallest-complete-change ladder, never-cut list, risky logic ships with a test.
- `i-have-adhd` focus mode.

## 1.0.0

- First release: `dada`, `dada-plan`, `dada-feature`, `dada-refactor`, `dada-debug`, `dada-perf`, `dada-test`, `dada-review`, `dada-handoff`, `dada-setup`.
- Task sizes S/M/L, token budgets, model tiers per task type.
