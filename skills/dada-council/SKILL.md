---
name: dada-council
description: 'Hard-logic mode: deeper reasoning or two independent model views plus a proof-by-run check, for high-stakes decisions.'
disable-model-invocation: true
---

# dada council

Opt-in escalation for decisions where a wrong answer is expensive. Never the default; never for routine S or M work.

## When (any one)

- The user asks: `/dada-council`, "think hard", "ใช้หลายหัว", "รวมหัว".
- A one-way door: schema or data migration, money, accounting or tax logic, auth or security, concurrency, a public API contract.
- Two fix rounds failed on the same problem, or the root cause is still unknown.
- Two viable designs with real trade-offs and no evidence to pick one.

Off: "no council" or "ปิดหลายหัว" ends it for the task.

## Levels (default: level 1 only; escalate only if it stays unresolved or the user asks)

1. **Deep solo.** Largest available model at high effort. List hypotheses or options, and the check that would kill each; run the checks.
2. **Two heads.** Write a 3-6 point rubric first. Give the same brief (goal, file paths, constraints, rubric; no pasted files, no hint of your answer) to two helpers on different models, each returning under 300 words with evidence. Score both against the rubric, then settle each disagreement by running a test or a probe, never by vote.
3. **Adversary.** One helper on a model other than the author's tries to break the chosen answer with a concrete failing input. A claim counts only with a run or exact lines.

## Limits

At most 2 helpers plus 1 adversary, one round each, cap ~60k tokens unless the user sets another. Stop when the evidence agrees. Print one start line:
`dada: council · level 2 · why: money logic, irreversible · helpers: large (opus) + large (other model) · cap ~60k`

## Output

Decision and why, the rubric scores in a small table, the run that settled each disagreement, what stays uncertain. Then return to the playbook to build and verify as usual.
