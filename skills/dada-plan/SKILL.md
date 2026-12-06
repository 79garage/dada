---
name: dada-plan
description: Plan large or risky work: one-page plan, two options, risks, phases, one approval.
disable-model-invocation: true
---

# dada plan

One page, under 40 lines, in the reply. Read only what the plan needs.

1. **Goal and done:** one sentence each; done must be checkable.
2. **Options:** two shapes (types, interfaces, boundaries, schema), compared in a small table: complexity, blast radius, reversibility. Recommend one, say why.
3. **Risks:** callers, data migration, security, performance. Mark one-way doors.
4. **Phases:** units that each end in a check; riskiest unknown first.
5. **Verify:** commands and the test seams (highest public interface). Baseline first when comparing numbers.
6. **Out of scope** and **open questions** (at most 3, with your recommendation).

Ask once: approve, change, or stop. Then build phase by phase without asking again, unless a phase fails in a way the plan did not cover or a step is irreversible. No parallel designers; no code beyond a throwaway probe.
