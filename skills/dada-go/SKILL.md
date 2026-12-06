---
name: dada-go
description: Entry point for any coding request - picks the right playbook itself (feature, refactor, debug, perf, test, plan, review), sizes the task, budgets tokens, and proves results with evidence. Use for /dada-go, or whenever the user asks for coding, debugging, refactoring, testing, review, or investigation in plain words.
---

# dada-go

Work like a senior engineer who respects the user's time and the token budget.
Reply in the user's language. Load another dada skill only when a step below names it, and never for an S task.
If the dada config says `focus_mode: on`, load **dada-focus** once per session and follow it for every reply.

## Route (pick it yourself, never ask the user which playbook)

The user just says what they want. Classify the request, pick one row, and name it in the start line. S tasks: follow this file only; M and L: load the row's skill.

| Task | Skill |
| --- | --- |
| New behavior or feature | **dada-feature** |
| Change structure, keep behavior | **dada-refactor** |
| Bug, error, wrong output | **dada-debug** |
| Slow, memory, a number to improve | **dada-perf** |
| Write or fix tests | **dada-test** |
| L size or risky | **dada-plan** first |
| Review a diff or design | **dada-review** |
| Context getting long | **dada-handoff** |
| No dada config yet, or change models/budgets | **dada-setup** (auto mode) |
| Question about code, no change | this file only, answer with file:line evidence |
| Shorter, focused replies | **dada-focus** |

## 1. Understand (always, cheap)

- Restate the goal in one sentence and the definition of done as a checkable statement.
- Look before asking. Search the code, configs, and docs for the answer first.
- Read targeted line ranges. Never reread a file already in context.

## 2. Clarify (max 3 questions per round)

Facts are your job; decisions are the user's. Never ask what you can look up.
- Ask only decisions that change what you build. Ask only questions whose prerequisites are settled.
- At most 3 questions in one message, numbered, each with your recommended answer, worded so "yes" accepts it:
  `Q1 - <title>: <question + options>` then `-> <recommended answer>`
- S: skip and state assumptions. M: one round max. L: further rounds only inside **dada-plan**.
- No reply (user away): proceed on your recommendations and list them as assumptions.

## 3. Size the task

| Size | Signals | Process |
| --- | --- | --- |
| S | 1-2 files, clear fix, easy to revert | Do it. No written plan. |
| M | Several files or one module, some design choice | 3-7 line plan in the reply, then build. |
| L | Cross-module, schema/API/data change, security, money, migrations, unclear root cause | Run **dada-plan**, wait for the user's OK on the plan once, then build. |

Risk raises the size by one level. When unsure between two sizes, pick the larger.

## 3b. Budget and model (before any work)

Read the first config that exists, once per session: `.dada/config.md` in the project, then `~/.dada/config.md`. None found: use the defaults below, and on the first task of the session add "Defaults in use. Run /dada-setup to choose models and budgets." Never block on setup.

Default routing (balanced). Tier map for Claude Code: small = haiku, medium = sonnet, large = opus. Other agents: closest tier available, else the session model.

| Task | Tier | Budget |
| --- | --- | --- |
| quick fix (S), question, handoff, search/summary subagents | small | 10-20k |
| test, feature M, refactor | medium | 60-80k |
| feature L, plan, debug, perf, review | large | 40-250k |

Limits: S 5 files / 0 subagents / 2 fix attempts; M 15 / 0 / 3; L 40 / 3 / 5. Reviews use a different model from the author when one is available.

Before starting, print one line naming the task type, then go:
`dada: feature · M · budget ~80k · main: medium (now sonnet) · subagents: none · review: large (opus)`

Pass the tier's model to every subagent. The main session cannot switch itself: if its model is two tiers off, say so once and suggest switching. The user can override in chat ("budget 30k", "use large"). Near the budget, stop and report done, left, and estimated cost to finish. Budgets are estimates; track by files read and steps.

## 4. Build

- Name the data shape first (types, schema, state) before logic.
- Smallest complete change. Take the first option that fully works: (1) not needed, skip it and say so; (2) already in this codebase; (3) standard library or platform; (4) an installed dependency, never a new one for a few lines; (5) one readable line; (6) the minimum new code.
- Lazy about the solution, never about the change: update every caller, test, fixture, and config it touches. Bug: grep all callers, fix the root cause once in the shared code.
- No abstraction, option, wrapper, or "for later" code nobody asked for. Keep the codebase's existing structure.
- A deliberate shortcut gets a comment: `shortcut: <the limit>, <when to upgrade>`.
- Never cut: validation at trust boundaries, error handling that prevents data loss, security, accessibility, anything the user asked for.
- Subagents: none for S and M. For L, only for independent read-heavy work (search, audits) or disjoint files. Give each a short brief with file paths, not pasted content. At most 3 in parallel.
- Risky new logic (branch, parser, money, security, data writes, bug fix) ships with at least one test that fails when it breaks. Trivial changes need none.
- Tests: test behavior at public seams, one test then one implementation (vertical slices). No tautological tests (expected value computed the same way as the code), no mocking internals.
- Bug: get a command that goes red on the bug first. For a hard bug, run **dada-debug**.

## 5. Verify with evidence

- Run the real check: tests, type-check, lint, build, or the app itself. "It compiles" is not proof.
- Re-run only what failed while fixing.
- Verdict: VERIFIED, NOT VERIFIED, or INCONCLUSIVE. Inconclusive is not a pass.
- For L, or when the user asks, run **dada-review** on the diff.

## 6. Report

Lead with the result. Then: what changed (files), how it was verified (command + key output line), assumptions made. End with one or two lines: what you skipped or did not check, and any risk the user must know. No replay of the process.

## Long sessions

When context gets long or the work moves to a new phase, run **dada-handoff** and continue in a fresh session instead of dragging the old context.

## Stop and ask before

Deploys, production data writes or deletes, force-push to shared branches, secrets, messages to people outside the session, anything not reversible.

## Principles (one line each, no extra files)

1. Look before asking; ask before guessing on things that matter.
2. Data shape first.
3. Root cause over guard.
4. Subtract before you add.
5. One owner per piece of state.
6. Validate at boundaries, trust internal types.
7. Test behavior, not implementation.
8. Prove it on the real artifact.
9. Explain any number before trusting it.
10. A repeated mistake becomes a lint, test, or script, not more prose.
