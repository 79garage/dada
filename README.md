<p align="center">
  <img src="assets/logo.svg" width="160" alt="dada logo">
</p>

<h1 align="center">dada</h1>

<p align="center">
  <strong>Asks before it guesses. Spends tokens only where they pay. Installs once.</strong>
</p>

<p align="center">
  Say what you want in plain words. dada picks the right playbook, asks only what matters,<br>
  and proves every result with the command that was run and its output.
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-111827?style=flat-square" alt="MIT license"></a>
  <img src="https://img.shields.io/badge/skills-11-111827?style=flat-square" alt="11 skills">
  <img src="https://img.shields.io/badge/version-1.2.0-111827?style=flat-square" alt="version 1.2.0">
  <img src="https://img.shields.io/badge/works%20with-Claude%20Code%20%C2%B7%20Codex%20%C2%B7%20Cursor-111827?style=flat-square" alt="Works with Claude Code, Codex, Cursor">
</p>

<p align="center">
  <sub><strong>English</strong> · <a href="README.th.md">ไทย</a></sub>
</p>

<p align="center">
  <a href="#install"><img src="https://img.shields.io/badge/Get%20started-34d399?style=for-the-badge" alt="Get started" height="40"></a>
</p>

<p align="center">
  <img src="assets/demo.svg" width="880" alt="A plain request, the dada start line, then the result with evidence">
</p>

---

## Why dada

Agent skill sets tend to fail in one of two ways:

- **They burn tokens.** Big instruction files reread by every subagent, mandatory multi-model panels, a fresh subagent for every fix round.
- **They rush.** No sizing, no questions, straight to the smallest diff, then "done" without proof.

dada keeps the rigor and drops the waste:

| | Typical heavy workflow | dada |
| --- | --- | --- |
| Entry file read on every task | 10 KB+ router | ~7 KB router, other skills (1-3 KB each) load only when needed |
| Multi-model panels | mandatory for features | never by default; at most 2 reviewers on risky work |
| Questions to the user | none, or unlimited | up to 3 per round, each with a recommended answer |
| Process | same for every task | sized S / M / L; plans only for L |
| Models | most expensive by default | small / medium / large per task type, mapped to what you have |
| Proof | varies | every report shows the command and its output |

## Install

**Claude Code** (plugin, includes the startup hook):

```bash
/plugin marketplace add 79garage/dada
/plugin install dada@dada
```

**Any agent** (Claude Code, Codex and other Agent Skills harnesses, Cursor):

```bash
git clone https://github.com/79garage/dada && cd dada
bash install.sh                # ~/.claude/skills and ~/.agents/skills
bash install.sh cursor         # ~/.cursor/skills
bash install.sh claude hook    # also add the startup hook (asks first, keeps a backup)
```

Restart the agent after installing.

## Use

**First time.** Nothing to configure. The startup hook notices dada has no config; on your first request dada saves sensible defaults, tells you in one line, and does the task. Say `dada setup` any time to choose models or budgets (one round, at most 3 questions, "yes" accepts all).

**Every task.** Type what you want, or `/dada-go <task>` (`/dada:dada-go` as a plugin). dada classifies the request, picks the playbook, and prints one start line with the task type, size, budget, and models. See [examples](examples/).

## Skills

| Skill | Does | Loaded when |
| --- | --- | --- |
| `dada-go` | Router: understand, clarify, size, budget, build, verify, report | every coding request |
| `dada-plan` | One-page plan: two options, risks, phases, test seams; approved once | L or risky tasks |
| `dada-feature` | New behavior: trace, data shape, test seams, vertical slices | feature requests |
| `dada-refactor` | Pin behavior, subtract first, small green steps, prove equivalence | cleanup, renames, reshaping |
| `dada-debug` | Build a loop that goes red, minimise, ranked hypotheses, regression test | bugs and regressions |
| `dada-perf` | Baseline, explain the number, one change per measurement | slow code, memory, metrics |
| `dada-test` | Behavior at public seams, red first, no tautologies, flaky-test causes | writing or fixing tests |
| `dada-review` | Bug, risk, load, tests, speed, lean; numbered findings with proof; `debt` mode | "review this", after L work |
| `dada-handoff` | Compact the session into a short note for a fresh session | long context, phase change |
| `dada-setup` | Detect models, save config, optional 3 questions | first run, "dada setup" |
| `dada-focus` | Focus mode: result first, ~80 words, one step at a time | `/dada-focus` on/off |

## Sizes, budgets, and models

| Size | Signals | Process | Default budget |
| --- | --- | --- | --- |
| S | 1-2 files, clear, easy to revert | do it | ~20k tokens, 0 subagents |
| M | one module, a design choice | 3-7 line plan in the reply | ~80k tokens, 0 subagents |
| L | cross-module, schema or API, security, money, migrations | `dada-plan`, approved once | ~250k tokens, up to 3 subagents |

| Task type | Tier | Claude Code default | Why |
| --- | --- | --- | --- |
| Quick fix, question, handoff, search | small | haiku | clear, small work |
| Tests, feature M, refactor | medium | sonnet | normal coding |
| Feature L, plan, debug, perf, review | large | opus | design and hard reasoning |

Reviews run on a different model from the author when one is available. Other agents map tiers to the closest models they offer. Budgets are estimates; near the budget dada stops and reports what is left.

## Config

Optional. `dada setup` writes `~/.dada/config.md` (all projects) or `<project>/.dada/config.md` (wins for that project). Format: [`config.example.md`](config.example.md). Override in chat any time: "budget 30k", "use large", "/dada-focus off".

## Principles

1. Look before asking; ask only decisions.
2. Size before you start; plan only as much as the size needs.
3. Smallest complete change: skip, reuse, standard library, installed dependency, one line, then new code. Update every caller and test.
4. Data shape first. Root cause over guard.
5. Risky logic ships with a test. Never cut validation, security, or data-safety code.
6. Prove it on the real artifact. Verdicts: VERIFIED, NOT VERIFIED, INCONCLUSIVE.
7. Stop before anything irreversible: deploys, data deletes, force-push, secrets, outside messages.

## Upgrading from 1.1

Two skills were renamed so every skill carries the dada prefix and no name collides with other published skills:

| 1.1 | 1.2 |
| --- | --- |
| `dada` (`/dada`) | `dada-go` (`/dada-go`, plugin: `/dada:dada-go`) |
| `i-have-adhd` (`/i-have-adhd`) | `dada-focus` (`/dada-focus`) |
| config `adhd_mode:` | config `focus_mode:` (the old key still works) |

Plugin users: `/plugin update dada@dada`. Copy installs: rerun `bash install.sh`; it moves the old `dada` and `i-have-adhd` folders to a backup, but only when they are dada's own.

## Limits

- Skills are instructions, not enforcement. A model can still skip a step; the start line and evidence lines make that visible.
- dada chooses models for subagents only. It cannot switch the main session's model; it suggests a switch when the gap is large.
- Token budgets are estimates tracked by files read and steps, not exact counts.
- The startup hook needs `sh` (macOS, Linux, Git Bash or WSL on Windows). Without it, dada still works; setup happens on first `/dada-go`.

## Credits

dada is written from scratch. Its ideas draw on these MIT-licensed projects:

- [pstack](https://github.com/cursor/plugins/tree/main/pstack) by Lauren Tan: evidence-based verification, reproduce-first bug fixing, behavior-pinned refactoring, performance mantras, run-proven review.
- [skills](https://github.com/mattpocock/skills) by Matt Pocock: question rounds with recommended answers, tight debugging loops, test seams and vertical slices, two-axis review, spec template, handoff.
- [ponytail](https://github.com/DietrichGebert/ponytail) by Dietrich Gebert: the smallest-complete-change ladder, `shortcut:` debt markers, the never-cut list, review priority and finding format.

## License

[MIT](LICENSE)
