---
name: dada-feature
description: Build new behavior end to end - trace, shape the data, test at seams in vertical slices, and prove it on the real surface. Use for /dada-feature or when adding a feature, endpoint, screen, command, or integration.
---

# dada feature

Run dada-go's Understand, Clarify, and Size steps first. L size: get a dada-plan approved before step 3.

1. **Trace.** Find the entry point, the data flow, and every caller the change touches. Find the closest existing feature and copy its patterns, naming, and file layout.
2. **Shape.** Write the data shape first: types, schema, state, API contract. Pick the structure that removes branches (typed model, state machine, lookup table) over scattered conditionals. Make invalid states unrepresentable where the language allows.
3. **Seams.** Name the public interfaces the tests will hit. Prefer existing seams and the highest one that still isolates the behavior.
4. **Slices.** Build one thin vertical slice at a time: one failing test, the least code to pass it, run it. Then the next slice. Run type-check and the touched test files after each slice.
5. **Boundaries.** Validate input at system edges (HTTP, CLI, file, DB, third-party). Inside, trust the types. Handle errors where you can act on them.
6. **Finish the job.** Wire it in (routes, config, migrations, docs a user needs). No TODO stubs, no dead flags, no unused code.
7. **Prove it.** Full test suite once, lint, type-check, build, then exercise the feature on the real surface (run the CLI, hit the endpoint, open the page) and capture the output.
8. **Review.** M: re-read the diff yourself against the done statement. L: run **dada-review**.

Report: what the user can now do, files changed, the commands and outputs that prove it, decisions made with one-line reasons, follow-ups.
