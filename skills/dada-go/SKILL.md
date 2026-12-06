---
name: dada-go
description: Size, plan, build, and verify coding work that spans several files (feature, refactor, bug, perf, tests). Use for /dada-go or multi-file coding tasks.
---

# dada-go

Reply in the user's language. Spend the fewest tokens that still prove the result.

## S fast path (1-2 files, clear, easy to revert)

Just do it, as you would without dada: no start line, no questions, no plan, no config, no other file. One-line assumptions if any. One targeted check (the touched test, or the command that shows the fix). Report in 1-3 lines.

## Size the rest

| Size | Signals | Process |
| --- | --- | --- |
| M | several files or one module, a design choice | at most one question round, 3-5 line plan, build |
| L | cross-module, schema/API/data, security, money, migration, unclear cause | read `../dada-plan/SKILL.md`, one approval, build |

Risk raises the size one level.

## Route (M and L: read one playbook by path, once)

feature `../dada-feature/SKILL.md` · refactor `../dada-refactor/SKILL.md` · bug `../dada-debug/SKILL.md` · slow or a metric `../dada-perf/SKILL.md` · tests `../dada-test/SKILL.md` · review a diff `../dada-review/SKILL.md`. A question about code: answer with file:line, no playbook. Never reread a file already in context.

## Clarify (M and L only)

Look it up before asking. Ask only decisions that change what you build: at most 3, each with your recommendation, so "yes" accepts all.
`Q1 - <title>: <question>` then `-> <recommended>`. No reply: go on your recommendations and list them as assumptions.

## Build

- Smallest complete change: not needed > already in the codebase > standard library > installed dependency > minimal new code. Update every caller it touches.
- No abstraction nobody asked for. A deliberate shortcut gets `shortcut: <limit>, <when to upgrade>`.
- Never cut: validation at trust boundaries, error handling that prevents data loss, security, what the user asked for.
- Risky logic (parser, money, security, data writes, bug fix) gets one test that fails when it breaks.

## Verify (scale with size)

S: one targeted check. M: touched tests and type-check. L: full suite, lint, type-check, build, once at the end. Re-run only what failed. Quote the command and its one key output line, never whole logs. Verdict: VERIFIED, NOT VERIFIED, or INCONCLUSIVE.

## Report

Result first, files changed, proof line, assumptions. No replay of the process.

## On demand only

- L task or spawning subagents: read `budget.md` in this folder (models, budgets, limits).
- Focus mode on (session note or `focus_mode: on`): follow the note; for details read `../dada-focus/SKILL.md` once.
- Context getting long: read `../dada-handoff/SKILL.md`.

Stop and ask before deploys, production data, force-push, secrets, messages outside the session, or anything irreversible.
