---
name: dada-debug
description: Investigate a hard bug with a reproducible failing check and a regression test.
disable-model-invocation: true
---

# dada debug

If Local Code Search is already available and authorized, choose only relevant tools. Use trace_flow for the failing path or trace_api for a route mismatch. Verify against source and reproduce.

If the cause is already clear and the fix is small and reversible, confirm the symptom, fix it and rerun the relevant check. Finish there. For financial or other high-risk changes, settle scope up front with `../dada-plan/SKILL.md` before implementation. Redact secrets from shared evidence.

## 1. Build a loop that goes red (most of the work)

Get ONE command, already run once, that fails on the user's exact symptom and will pass once fixed. Try in order: failing test at the closest seam, curl against a dev server, CLI with a fixture diffed against known-good output, headless browser script, replayed captured payload, throwaway harness, fuzz loop, `git bisect run`, old-vs-new differential.
Make it fast (seconds), deterministic (pin time, seed, isolate), and sharp (asserts the symptom, not "didn't crash"). Flaky bug: raise the reproduction rate until it is debuggable.
No loop possible: stop, list what you tried, and ask for access, a captured artifact, or permission to instrument. Do not theorize without a loop.

## 2. Minimise

Bisect: drop half of the inputs, config, or steps at once; if it still fails keep the smaller half, else restore that half and split the other. Finish one at a time only for the last few pieces, until every remaining piece is needed for the failure.

## 3. Hypothesise

Use the evidence to pick the most likely cause and a probe that distinguishes it from the next plausible cause. Continue until the probe explains the failure.

## 4. Instrument

One variable per probe. Debugger first, then targeted logs at boundaries, tagged with a unique prefix like `[DEBUG-a4f2]`. Performance: measure a baseline first, then bisect.

## 5. Fix

Turn the minimal repro into a failing test at a seam that exercises the real bug pattern. Watch it fail, fix, watch it pass, re-run the original loop. No correct seam: report that as a finding.

## 6. Clean up

Rerun the original check and regression test, remove temporary instrumentation, and report the confirmed cause with the result.
