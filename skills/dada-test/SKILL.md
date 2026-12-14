---
name: dada-test
description: Write or fix tests that catch real regressions, including flaky ones.
disable-model-invocation: true
---

# dada test

If Local Code Search is already available and authorized, choose only relevant tools. Use check_rules to compare a documented term with code and tests. Confirm expectations independently.

Use the project's existing test framework, file layout, naming, and helpers. Do not add a new test library without asking.

Apply [Verification](../dada-go/verification.md) when selecting tests, setting up integration runs and recording results. Compare failures to the base when deciding whether the change introduced them.

## Where to test

Test through public seams (exported function, module API, HTTP endpoint, CLI, UI as the user sees it). Pick the highest seam that is still fast and deterministic. Tests must survive a refactor that keeps behavior.

## How

- Red first: write the test, run it, see it fail for the expected reason, then make it pass.
- One behavior per test. Name it as a spec: "rejects checkout when cart is empty".
- Expected values come from an independent source (a literal, a worked example, the spec), never recomputed the way the code does.
- Cover edges that matter: empty, null, max, invalid input, error path, permission denied, concurrency where relevant.
- Mock only system boundaries: network, clock, randomness, filesystem, paid third parties. Never mock your own internal modules.
- Build vertical slices: one test, then the code for it. Do not write a pile of tests for imagined behavior first.

## Failing or flaky tests

- Failing: decide whether the test or the code is wrong from the spec or the user's intent, not from which is easier to change. Never skip, delete, or loosen an assertion to get green.
- Flaky: find the cause (time, order, shared state, network, race) and fix it there. Pin time, seed randomness, isolate state. Prove it with many repeated runs.

Report: tests added or fixed, what each catches, the run output (pass count, and the red run for new tests).
