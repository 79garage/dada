---
name: dada-feature
description: Build a feature in tested vertical slices and prove it on the real surface.
disable-model-invocation: true
---

# dada feature

If Local Code Search is already available and authorized, choose only relevant tools. Use smart_search for a user description or code_search for an exact symbol. Confirm the existing behavior first.

Use the scope and decisions agreed at the start. For L, follow `../dada-plan/SKILL.md` and reuse the approval already given. Follow [Verification](../dada-go/verification.md) to choose checks before the first slice and collect evidence through the final review.

1. **Trace.** Find the entry point, the data flow, and every caller the change touches. Find the closest existing feature and copy its patterns, naming, and file layout.
2. **Shape.** Write the data shape first: types, schema, state, API contract. Pick the structure that removes branches (typed model, state machine, lookup table) over scattered conditionals. Make invalid states unrepresentable where the language allows.
3. **Seams.** Name the public interfaces the tests will hit. Prefer existing seams and the highest one that still isolates the behavior.
4. **Slices.** Build one thin vertical slice at a time: one failing test, the least code to pass it, run it. Then the next slice. Run type-check and the touched test files after each slice; when the next slices are independent, build them together and run those checks once for the batch.
5. **Boundaries.** Validate input at system edges (HTTP, CLI, file, DB, third-party). Inside, trust the types. Handle errors where you can act on them.
6. **Finish the job.** Wire it in (routes, config, migrations, docs a user needs). No TODO stubs, no dead flags, no unused code.
7. **Prove it.** Run the checks selected under Verification. Exercise the feature on the real surface (run the CLI, hit the endpoint, open the page) and quote the key output line.
8. **Review.** M: re-read the diff yourself against the done statement. L: read `../dada-review/SKILL.md` and run it.

Report: what the user can now do, files changed, the commands and outputs that prove it, decisions made with one-line reasons, follow-ups.
