---
name: dada-orchestrate
description: 'Multi-step, unclear or cross-role work: clarify, brief, dispatch, verify, report.'
---

# dada orchestrate

Front door for work bigger than one clear task. Quality and safety rules of `../dada-go/SKILL.md` apply throughout.

## Route first
- Question or chat: answer directly. Stop.
- Small, clear task inside your own role: follow `../dada-go/SKILL.md` directly. Stop here.
- Anything else (multi-step, cross-role, unclear): Clarify → Brief → Dispatch → Verify → Report.

## Clarify (max 3 questions, one round)
- Check facts first (issue or card if any, handoff notes, git, code, the running environment) before asking.
- Decide routine choices inside the approved scope yourself. Ask only what changes the outcome, exceeds scope or needs missing authority.
- Number at most 3 questions in one round, each with a recommended answer; "yes" accepts all.

## Brief
Write one brief per deliverable with the template in `brief.md` (read it once per task). Size it S/M/L as in `../dada-go/SKILL.md`.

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
- Reply: one result line, then short bullets under **Done** / **Evidence** / **Open** / **You**, skipping empty ones.

## Limits: stop and ask the user when
- the budget is exceeded;
- 2 rounds fail on the same point (pause that part, keep independent work moving; for high-stakes logic offer `../dada-council/SKILL.md`);
- a step is destructive or irreversible (data delete, shared or production environment, unrequested board or sprint change);
- it changes a schema, a public API, or money or tax logic outside the approved scope.
