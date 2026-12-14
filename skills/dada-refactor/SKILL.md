---
name: dada-refactor
description: Restructure code in small steps and verify that behavior stays the same.
disable-model-invocation: true
---

# dada refactor

If Local Code Search is already available and authorized, choose only relevant tools. Use change_impact on the changed symbol. Verify callers and tests in current source.

The structure changes; the behavior does not. A bug or missing feature found on the way is split out and reported, not fixed in the same change.

1. **Pin behavior first.** Find the tests that cover the area. If coverage is thin, write characterization tests or a snapshot of current outputs before moving anything. Type-check and lint are not a pin.
2. **Name the target.** State the module layout, types, and call graph you would build today. The reshape must remove branches, layers, or invalid states, not add indirection.
3. **Subtract.** Delete dead code, one-caller wrappers, duplicate validation, and unused exports first, in their own step.
4. **Move in small steps.** Each step keeps the pin green; run it after every step. For an API change, migrate every caller and delete the old API in the same change. No compatibility shims or parallel old and new paths.
5. **Check renames.** Search for the old name in strings, config, docs, and dynamic lookups, not only imports.
6. **Prove equivalence.** Pin tests green and type-check; L also full suite and build, once. For larger reshapes, diff old vs new outputs on the same inputs.
7. **Keep only if simpler.** If the result is not easier to read (fewer layers, less hidden state, shorter call chains), revert it.

Report: what structure changed, the pin used, the equivalence evidence, what got simpler, anything split out.
