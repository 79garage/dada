# Dada plugin 2.2.2

[![plugin](https://img.shields.io/badge/version-2.2.2-blue)](CHANGELOG.md#222) [![Checks](https://github.com/79garage/dada/actions/workflows/check.yml/badge.svg?branch=main)](https://github.com/79garage/dada/actions/workflows/check.yml) [![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

[Install](#install-for-codex) · [First task](#your-first-task) · [Skills](#skills) · [Wiki](https://github.com/79garage/dada/wiki) · [ภาษาไทย](PLUGIN.th.md)

[Start with the standalone skill](README.md) · **This guide covers the multi-skill plugin only.**

---

## Why Dada

Dada is a set of coding skills for Codex, Claude Code, and Cursor. Describe the result you want in plain language. Dada reads the project, raises decisions that need your input, and verifies the agreed changes. You can start with the built-in defaults.

**Before Dada:**
```
You: Fix the typo on the signup button
Agent: Changed "Recieve" to "Receive" [ends without verification]
```

**With Dada:**
```
You: Fix the typo on the signup button
Agent: Changed "Recieve" to "Receive"
Evidence: button label assertion passed
```

- **Decides what needs your input** — factual questions are resolved from code; product decisions are grouped into one message with recommendations
- **Verifies the result** — runs appropriate tests, reports what passed and what's untested
- **Works within agreed scope** — asks before changing schemas, public APIs, or money logic outside the brief

---

## Install for Codex

Use a local Git project, Git, Python 3.8 or later, and a Codex version with hooks. Run once in a terminal (Git Bash on Windows):

```bash
git clone https://github.com/79garage/dada.git
cd dada
bash install.sh agents
```

If you downloaded the [repository ZIP](https://github.com/79garage/dada/archive/refs/heads/main.zip), extract it and run the installer in the folder containing `install.sh`. Restart Codex, open **Settings → Hooks** (CLI: `/hooks`), and approve **Dada: select project context**. Open your project and type what you want in its normal chat. Codex asks for a fresh review if an update changes the hook. [Codex hook settings](https://developers.openai.com/codex/hooks#review-and-trust-hooks)

## Other agents

<details>
<summary><strong>Install for Claude Code</strong></summary>

In Claude Code, enter:

```
/plugin marketplace add 79garage/dada
/plugin install dada@dada
```

For a local installation, run:

```bash
bash install.sh claude hook
```

Then restart Claude Code.

</details>

<details>
<summary><strong>Install for Cursor</strong></summary>

Run once in a terminal:

```bash
git clone https://github.com/79garage/dada.git
cd dada
bash install.sh cursor
```

Then restart Cursor.

</details>

---

## Your first task

### Simple fix

```
Fix the spelling of "Recieve" on the signup button and check the result.
```

For a clear change like this, Dada goes straight to work. You get what changed and the check that proved it. Codex users can just type the request. In Claude Code, the explicit plugin command is `/dada:dada-go`.

For a job you want to leave running, tell Dada what counts as done.

### Unattended run

```
Add a CSV export to the orders screen. Ask me up front about any product decisions, then work through implementation and tests until the export is verified.
```

Dada reads enough of the project to resolve factual questions itself. It groups the decisions you own into one opening message, normally up to three questions, each with a recommendation. For a large or high-risk change it includes the proposed scope and checks in the same message. Once you settle those choices or delegate them, it handles routine implementation decisions, retries recoverable failures, and verifies the result. A new material decision, missing access, or an external action outside that scope can still require your input.

**Example conversation:** See [examples/README.md](examples/README.md) for detailed walkthroughs.

<p align="center"><img src="assets/demo.svg" width="880" alt="Illustrated example of a request, a decision and a verification result"></p>

---

## Skills

| What you need | Skills |
| --- | --- |
| Multi-step, unclear or cross-role work: clarify, brief, dispatch, verify | `dada-orchestrate` |
| Hand clear tickets to a local model, with fallback | `dada-local` |
| Decide how to approach a coding task | `dada-go`, `dada-plan` |
| Build or change code | `dada-feature`, `dada-refactor` |
| Track down a bug, measure performance, or add tests | `dada-debug`, `dada-perf`, `dada-test` |
| Review changes or continue in another chat | `dada-review`, `dada-handoff` |
| Set preferences or shorten replies | `dada-setup`, `dada-focus` |
| Get a better answer on hard logic (money, security, migrations, a bug that won't die) | `dada-council` |

For detailed workflow descriptions, see the [Wiki](https://github.com/79garage/dada/wiki).

---

## Evidence: Measured token usage

### Claude Code measurement (December 2026)

On 6 December 2026 we ran two tasks twice per setup with `claude -p` on Sonnet, each setup in its own empty config: no skills and Dada 1.6.2. S was a one-line bug fix and M a small feature with a test. All runs passed hidden tests. Medians:

| Task | Setup | Cost | Total tokens | vs no skills |
| --- | --- | ---: | ---: | ---: |
| S | No skills | $0.041 | 91.7k | |
| S | Dada | $0.042 | 92.4k | +3% |
| M | No skills | $0.084 | 163.3k | |
| M | Dada | $0.092 | 204.0k | +9% |

Dada cost slightly more than no skills, not less. No run invoked a Dada skill, so the difference came from the startup line and the skill listing that ride along on every turn, plus turn count (M: 15.5 turns with Dada, 14 without). The two Dada M runs cost $0.077 and $0.106, so a few percent is within run-to-run noise. Earlier "cheaper than plain Claude" figures for 1.5 and 1.6 came from a cost simulation, not from runs, and this measurement does not support them. L tasks are not measured yet.

1.7.0 removed the default startup line and fixed the two habits that added turns (hidden test failures, search before every read). Re-measured the same way, median of 3 runs, all passed:

| Task | No skills | Dada 1.7.0 |
| --- | ---: | ---: |
| S | $0.041 | $0.037 (−9%) |
| M | $0.085 | $0.082 (−3%) |

Turns and tool calls were the same as with no skills. The Dada difference is within run-to-run noise, so the honest reading is "no longer costs more", not "saves". No run invoked a Dada skill, so this measures the cost of having Dada installed, not of its playbooks.

### Codex benchmark (1.5.0 preview)

Eight paired runs of four tasks on Codex CLI 0.144.6 with gpt-5.6-luna at low effort:

| Configuration | Passed | Total tokens |
| --- | ---: | ---: |
| Ordinary Codex chat | 5/8 | 696,415 |
| Dada with file selection | 7/8 | 191,625 |

Total tokens fell 72.5% across all attempts and 70.1% on the five jointly successful pairs where both configurations passed.

**Limitations:**
- Measurements are from specific task types (bug fixes, small features, reviews, returned artifacts)
- Results vary by task scope, caching, and model
- These counts measure tokens, not money or subscription quota
- Dada does not claim savings until real benchmarks consistently show them

For complete methodology, task descriptions, and per-run evidence, see [examples/README.md](examples/README.md#ordinary-codex-chat).

---

## How Dada uses your budget

<details>
<summary><strong>Automatic file selection</strong></summary>

In a normal Codex chat, describe the result you want. A local hook uses Git and Python 3.8+ to select up to three files and attach at most 6,600 bytes of source evidence with line numbers. It marks each excerpt as complete or partial. It works in a Git checkout and in workspace folders containing two to eight immediate Git checkouts. Codex can read further when it needs more evidence.

The chosen text goes into the current model conversation. The selector skips ignored files, hidden paths, and recognizable credentials. To use only pasted text for a task, say "do not read files". You can disable the hook in Codex settings.

</details>

<details>
<summary><strong>CLI file selection (optional)</strong></summary>

For automation or precise control over the input, pass specific files from your project. The launcher sends their numbered contents and the Dada workflow in the first message. For example, if your project has `report.py` and `totals.py`:

```bash
python "$HOME/.agents/skills/dada-go/scripts/run.py" --file report.py --file totals.py --task "Review the totals and show me any calculation errors."
```

Use `python3` if that is your Python 3 command. Select up to eight project-relative UTF-8 text files, at most 24 KiB in total. A terminal continues in the same Codex session so you can answer questions. For a one-shot run or automation, append `-- exec` and any normal Codex exec options. For everyday work, simply describe the task in chat.

</details>

<details>
<summary><strong>Task sizing</strong></summary>

- **Small** — a clear, reversible edit uses the main agent and the entry skill. Read-only questions get an answer with file references.
- **Medium** — work within a module uses the relevant skill and a short plan where needed.
- **Large** — changes involving money, permissions, migrations, or multiple modules get a plan and the checks they need. Dada can use subagents for independent work.

Estimated budgets help Dada choose how much to read, delegate, and recheck. A hard limit you give takes priority. Dada picks models by role: a small, fast model for searching and summarizing, a medium one for everyday coding, a large one for design, hard debugging, security or money logic, and a different model for review. The start line of large work names each model and why. Model selection applies where the host supports it; the main chat keeps its current model.

**Resources:**
- [Model roles](skills/dada-go/models.md)
- [Default tiers, budgets and limits](config.example.md)

</details>

<details>
<summary><strong>Quality first</strong></summary>

Dada never drops a required check, a needed question, a regression test for risky logic, or a safety step to save tokens, and `scripts/check.sh` fails if those rules disappear.

**Hard logic:** For money, accounting or tax logic, security, migrations, concurrency, a root cause that survives two fix rounds, or when you say "think hard", Dada can escalate with `dada-council`: first the strongest model at high effort, then if needed two independent views from different models scored against a rubric written up front, and one adversary that must break the answer with a real run. Disagreements are settled by running a test, never by vote. It is never on by default, uses at most 3 helpers, and states why it turned on. Say "no council" to turn it off.

</details>

<details>
<summary><strong>Reply format</strong></summary>

Replies are always short bullets, never long paragraphs: the result on line 1, then fixed headings, skipping empty ones. For example:

```
Added CSV export to the orders page.
**Done**
- `orders/export.ts`: new `toCsv()`; `OrdersPage.tsx`: Export button
**Evidence**
- `npm test orders` → 14 passed (2 new)
- Exported 3 sample orders; totals match the screen
**Open**
- Not tried with more than 10,000 orders
**You**
- Choose: semicolon or comma separator for Excel users
```

**The part Dada can't shrink:** In small tasks most tokens are the host's own system prompt and tool definitions, re-sent on every call, and each MCP server adds its tools to that. In Claude Code, `/context` shows the split; disable servers you don't use in a project with `/mcp`, `/compact` between phases, and use `/model` for routine work.

</details>

---

## Preferences

<details>
<summary><strong>Setting preferences</strong></summary>

For a one-off change, say "keep this answer short" or "use a 30k token limit for this task." To save preferences, say `dada setup`. Dada uses `.dada/config.md` in your project first, then `~/.dada/config.md` for your account. Setup shows which file it will update and keeps unrelated preferences. With neither file, you can already do your first task. Use `/dada-focus` for short replies across tasks and `/dada-focus off` to switch back.

</details>

---

## Which model is each agent using?

<details>
<summary><strong>Model tiers and configuration</strong></summary>

Dada thinks in tiers (small, medium, large, max), not in one vendor's names. Each host has a preset, checked 2026-12-06 against the vendors' docs:

| Host | small | medium | large | max |
| --- | --- | --- | --- | --- |
| Claude Code | haiku | sonnet | opus | fable |
| Codex | gpt-6-luna | gpt-6.2-sol | gpt-6.2-astra | session model |
| ChatGPT, Cursor, OpenBot, other | session model | session model | session model | session model |

ChatGPT and Cursor pick the model in their own picker, so Dada cannot switch it. Model names change often: the table lives in [`skills/dada-go/models.md`](skills/dada-go/models.md), and a name from another vendor in your config is skipped instead of being sent to the wrong host. If a name is rejected or you want another model, set it with a host prefix in `.dada/config.md` (it wins over the preset):

```
openbot.small: fast     # OpenBot preset names from ~/.openbot/config.json
openbot.large: smart
codex.large: gpt-6.2-astra
claude.max: claude-fable-5-2
```

To see what each tier resolves to, say "which model" to Dada, or run `python3 skills/dada-setup/scripts/which_models.py --host codex` from the Dada folder (`claude`, `codex`, `chatgpt`, `openbot`, `cursor` or `other`; without `--host` it guesses from the environment). It reads config files only and prints model names, never keys. The host itself shows the live model: `/model` in Claude Code, `/model` in Codex, `openbot status` or the WebUI model timeline in OpenBot, and the model picker in Cursor. The L start line names the real model per role, for example `main: large = opus`, or `main: large = session model` when unmapped.

</details>

---

## Bigger work: dada-orchestrate

<details>
<summary><strong>Multi-step workflow orchestration</strong></summary>

`dada-orchestrate` is the front door for every task, including multi-step, unclear or cross-role work (`/dada-orchestrate`, plugin: `/dada:dada-orchestrate`). It answers questions directly and does a small clear task (S: clear, reversible, one or two files) itself, with one targeted check and without loading `dada-go` or `verification.md`. `/dada-go` still works when you ask for it. Otherwise it:

- **Clarifies** in one round of at most 3 numbered questions, each with a recommended answer ("yes" accepts all), after checking facts itself.
- **Briefs** each deliverable with a fixed template: goal, done when, scope, do not touch, authority, size, risk flags, model ([brief.md](skills/dada-orchestrate/brief.md)).
- **Dispatches** independent parts to at most 3 workers (1 on the economy profile). Workers run `dada-go` in worker mode: no questions to you, no scope growth, no extra subagents; doubts come back with evidence.
- **Verifies** every result against its brief, runs the full applicable check once, and reports Done / Evidence / Open / You.
- **Stops and asks** when the budget runs out, the same point fails twice, a step is irreversible, or it would change a schema, public API or money logic outside scope.

**Teams:** Set `team: on` and `team_roles` in `.dada/config.md` to dispatch to other agents or people by role, verify the merged commit and the deployed environment, and update cards only after evidence ([teams.md](skills/dada-orchestrate/teams.md)). Solo use needs none of this. `dada-orchestrate` is now the only skill the model sees automatically (one short description, same fixed cost as before); `/dada-go` works as before.

</details>

---

## Local AI coder (optional, 2.0)

<details>
<summary><strong>Using local models for clear tickets</strong></summary>

If you run a local model server (Ollama, LM Studio, llama.cpp or any OpenAI-compatible server), Dada can hand clear coding tickets to it while your main agent plans and reviews. Without one, nothing changes.

- **Setup:** Say `dada setup`. It checks this machine only (`dada-local/scripts/detect.py`), lists the models, and asks once which one writes code.
- **Flow:** `dada-orchestrate` clarifies, `dada-go` plans and writes tickets, `dada-local` runs each ticket on the local model and its test, `dada-go` reviews the diff and runs the full suite.
- **Ticket gate:** One goal, at most 3 files, an example, a runnable test, files it must not touch, under `local.context` tokens of context (default 32k). Design, unknown-cause debugging, security, money or tax, schema and migrations never go local. Only M and L work uses it.
- **Speed:** Before each call `local_run.py` health-checks the server (a down server falls back at once), streams the reply and stops it if no data arrives for `local.stall` (default 90s). A ticket can set `"ranges"` to send only the relevant lines of a file, and the retry sends only the tail of the error.
- **Parallel tickets:** List more servers of the same API type as `local.endpoints: <url>,<url>` in `.dada/config.md`. `python3 scripts/local_run.py t1.json t2.json ... --project <repo>` runs independent tickets at the same time, one per healthy endpoint; tickets that share files run one after another.
- **Fallback per ticket:** Retry once with the tail of the error, then a smaller ticket, then your main agent does it, then Dada asks you. Files are restored before each fallback, and the report says which tickets ran locally and why others fell back.
- **Safety:** Only `127.0.0.1` or `localhost` unless you set `local.allow_remote: on`; likely secrets and `.env` files are never sent; edits outside the ticket's files are rejected; the model's reply is data, never a command.
- **Portable:** Python 3.8+ standard library on Windows, macOS and Linux, from any agent that can run a shell command. ChatGPT in the browser has no shell, so it keeps the 1.9 behavior.
- **Cost:** Not measured yet. Dada does not claim savings from local runs until real benchmarks show them.

</details>

---

## Browser control (optional, 2.1)

<details>
<summary><strong>Web automation with dada-computer-use</strong></summary>

`dada setup` can also install [dada-computer-use](https://github.com/79garage/dada-computer-use), an MCP server that lets your agent open, read and click web pages with far fewer tokens than screenshots.

- **Setup:** Say `dada setup` and answer yes to browser control. It runs `dada-setup/scripts/computer_use.py`: `install` (release for your OS into `~/.dada/bin`, or `--from FILE`), `register --host claude|codex|cursor|claude-desktop` (OpenBot: prints the values for its MCP screen), then `launch` to sign in to your sites once.
- **Safe defaults:** Every step prints its plan before changing anything, config files get a `.bak` copy, the browser uses its own profile on port 9333 (never an everyday Chrome on 9222), and `~/.dada/computer-use-deny.txt` lists buttons the agent never presses (post, send, delete, pay).
- **Needs:** Python 3.8+ and a downloadable release. While the dada-computer-use repository is private, give setup the release file with `install --from FILE`.

</details>

---

## How Dada chooses tests

Dada checks what the task and CI require before choosing tests for the change. For database-backed work, it checks the setup with a representative test before starting a long run.

**For detailed examples of test selection logic:** [See three practical examples](https://github.com/79garage/dada/wiki/Choosing-Tests#english) on the Wiki.

---

## Upgrading from 1.1

Two skill names and one preference key changed in 1.2:

| 1.1 | 1.2 |
| --- | --- |
| `dada` (`/dada`) | `dada-go` (`/dada-go`, plugin: `/dada:dada-go`) |
| `i-have-adhd` (`/i-have-adhd`) | `dada-focus` (`/dada-focus`) |
| config `adhd_mode:` | config `focus_mode:` (the old key still works) |

If you use the Claude Code plugin, run `/plugin update dada@dada`. If you installed from a clone, update the clone and rerun the install command for your agent.

---

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines on contributing to Dada.

---

## Security

For security concerns or vulnerability reports, see [SECURITY.md](SECURITY.md).

---

## Credits

For credits and upstream license notices, see [NOTICE](NOTICE).

---

## License

[MIT](LICENSE)

---

## About the author

**Tapakorn Chuabanlue** is the creator of Dada and shares updates on AI and technology.

- Facebook: [Hi-Tech Updates](https://www.facebook.com/hi.tech.updates/)
- YouTube: [@tapakornchuabanlue](https://www.youtube.com/@tapakornchuabanlue)
