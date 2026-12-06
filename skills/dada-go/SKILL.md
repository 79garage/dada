---
name: dada-go
description: Size, plan, build, and verify coding work that spans several files (feature, refactor, bug, perf, tests). Use for /dada-go or multi-file coding tasks.
---

# dada-go

Reply in the user's language. Fewest tokens that still prove the result.

## S fast path (1-2 files, clear, easy to revert)

Just do it: no start line, questions, plan, config, or other file. One targeted check. Report in 1-3 lines.

## Size the rest

| Size | Signals | Process |
| --- | --- | --- |
| M | several files or one module, a design choice | 3-5 line plan, build |
| L | cross-module, schema/API/data, security, money, migration, unclear cause | read `../dada-plan/SKILL.md`, one approval, build |

Risk raises size one level.

## Route (M and L: read one playbook, once)

feature `../dada-feature/SKILL.md` · refactor `../dada-refactor/SKILL.md` · bug `../dada-debug/SKILL.md` · slow `../dada-perf/SKILL.md` · tests `../dada-test/SKILL.md` · review `../dada-review/SKILL.md` (L: after the build is green). A question about code: answer with file:line.

## Token habits (every size)

- Search (`rg`, glob) before reading. Read line ranges, never whole large files, never twice. Skip lockfiles, generated, vendor, build output.
- Run only the related tests, quiet; pipe long output through `tail -n 30` or `grep`.
- Fewer calls: batch independent reads, searches, and edits in one message; never re-run a passing check.
- Edit, don't rewrite. Never echo a file, diff, or log back in the reply.
- L only: wide searches go to one small-model subagent that returns under 150 words.
- Long session or new phase: suggest `/compact`, or hand off with `../dada-handoff/SKILL.md`.

## Clarify (M and L, only when a decision is open)

Clear request: no questions, one line of assumptions. Never ask what you can look up. At most 3, each with your recommendation, so "yes" accepts all:
`Q1 - <title>: <question>` then `-> <recommended>`. No reply: go on your recommendations.

## Build

- Smallest complete change: not needed > in the codebase > standard library > installed dependency > minimal new code. Update every caller.
- No abstraction nobody asked for. A deliberate shortcut gets `shortcut: <limit>, <when to upgrade>`.
- Never cut: boundary validation, data-loss handling, security, what was asked.
- Risky logic (parser, money, security, data writes, bug fix) gets one test that fails when it breaks.

## Verify and report

S: one targeted check. M: touched tests and type-check. L: full suite, lint, type-check, build, once. Re-run only what failed. Quote the command and one key output line. Verdict: VERIFIED, NOT VERIFIED, or INCONCLUSIVE.
Report in at most 5 lines: result, files, proof line, assumptions. No narration ("Let me..."); the user can ask for more.

## On demand

- L or subagents: `budget.md` in this folder. Focus mode on: `../dada-focus/SKILL.md` once.

Stop and ask before deploys, production data, force-push, secrets, outside messages, anything irreversible.
