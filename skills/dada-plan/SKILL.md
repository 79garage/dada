---
name: dada-plan
description: Plan large or risky work before coding. Produces a one-page plan with two design options, risks, phases, and a verification method, then waits for one approval. Use for /dada-plan or when dada sizes a task as L.
---

# dada plan

Output one page, in the reply or in a plan file the user asked for. Keep it under 60 lines.

## Steps

1. **Ground.** Trace the affected modules, data flow, and callers. Note file paths. Read only what the plan needs.
2. **Goal and done.** One sentence goal. A done statement someone can check.
3. **Options.** Sketch two shapes (types, interfaces, module boundaries, schema). Compare in a small table: complexity, blast radius, reversibility, effort. Recommend one and say why.
4. **Risks.** List what could break: callers, data migration, security, performance. Mark each one-way door.
5. **Phases.** Split into units that each end in a check (test, build, screenshot, query). Riskiest unknown first. Each unit can land on its own.
6. **Verification.** How the whole will be proven: commands, test cases, the surface to check. Capture the baseline before changing anything when comparing numbers or visuals.
7. **Test seams.** Name the public interfaces the tests will hit. Prefer existing seams and the highest one possible; fewer is better.
8. **Out of scope.** What this work will not do.
9. **Questions.** Settle open decisions in rounds of at most 3 (format in dada-go). Ask a question only once its prerequisites are answered. Stop when no decision is left silently assumed.

Plan shape: Problem (user's view), Solution (user's view), Decisions (modules, interfaces, schema, API contracts; no file paths or code unless a type or schema states it better), Test seams, Phases, Verification, Out of scope.

## Approval

Ask once: approve, change, or stop. After approval, execute phase by phase without asking again unless a phase fails in a way the plan did not cover, or a step is irreversible.

## Do not

- Run multiple parallel designers for a plan. Two sketched options are enough.
- Write code beyond a throwaway probe that settles a factual question.
