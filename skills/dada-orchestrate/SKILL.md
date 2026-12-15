---
name: dada-orchestrate
description: 'Coding tasks of any size: do small clear tasks, or clarify, brief, dispatch, verify, report.'
---

# dada orchestrate

Front door for every task. Quality first: never trade a required check, a needed question, a regression test or a safety step for tokens.

## Route first
- Question or chat: answer directly. Stop.
- Small, clear task inside your own role (S: clear, reversible, one or two files): do it here, from this file only. Before editing, trace the impact (callers, data flow). Change only what the task needs. Ask before changing a schema, a public API or stored data. Run one targeted check that covers the change and confirm existing behavior still works; do not open `verification.md`. Short result in the reply format below. Stop here.
- `/dada-go` or an explicit request for it: follow `../dada-go/SKILL.md`.
- Anything else (multi-step, cross-role, unclear): Clarify → Brief → Dispatch → Verify → Report.

## Clarify (max 3 questions, one round)
- Check facts first (issue or card if any, handoff notes, git, code, the running environment) before asking.
- Decide routine choices inside the approved scope yourself. Ask only what changes the outcome, exceeds scope or needs missing authority.
- Number at most 3 questions in one round, each with a recommended answer; "yes" accepts all.

## Brief
Write one brief per deliverable with the template in `brief.md` (M/L only, read on demand). Size it S/M/L as in `../dada-go/SKILL.md`.

## Dispatch
- Teammates (other agents or people the host can reach by role) only if config has `team: on`: read `teams.md`. Otherwise use local `dada-go` workers, or do the work yourself.
- Run workers concurrently only when parts are independent and files do not overlap. Queue dependent parts in brief order. Max 3 concurrent workers (1 with `# profile: economy`). S and M work: no workers.
- With `local: on` in config, `dada-go` may hand clear M/L code tickets to a local model (`../dada-local/SKILL.md`); review its diffs like any worker's. Before splitting and after the result, follow `../dada-local/delegation.md`.
- Every worker brief says `mode: worker` (worker mode in `../dada-go/SKILL.md`).
- Local workers get a model tier per role (explore = small, code = medium, design or review = large), resolved for this host as in `../dada-go/budget.md`.

## Verify and report
- Check every result against its brief and allowed scope before accepting it; reject scope creep.
- Local workers: merge results, resolve conflicts, run the full applicable check once.
- Teammates: verify as in `teams.md`; update cards or handoff notes only after the evidence is verified.
- Reply: the reply format of `../dada-go/SKILL.md`.

## Limits: stop and ask the user when
- the budget is exceeded;
- 2 rounds fail on the same point (pause that part, keep independent work moving; for high-stakes logic offer `../dada-council/SKILL.md`);
- a step is destructive or irreversible (data delete, shared or production environment, unrequested board or sprint change);
- it changes a schema, a public API, or money or tax logic outside the approved scope.
