---
name: dada-debug
description: Diagnose a hard bug or performance regression with a tight feedback loop, ranked hypotheses, and a regression test. Use for /dada-debug, "debug this", or when a bug resists a quick fix.
---

# dada debug

Redact secrets in every command and output you show.

## 1. Build a loop that goes red (most of the work)

Get ONE command, already run once, that fails on the user's exact symptom and will pass once fixed. Try in order: failing test at the closest seam, curl against a dev server, CLI with a fixture diffed against known-good output, headless browser script, replayed captured payload, throwaway harness, fuzz loop, `git bisect run`, old-vs-new differential.
Make it fast (seconds), deterministic (pin time, seed, isolate), and sharp (asserts the symptom, not "didn't crash"). Flaky bug: raise the reproduction rate until it is debuggable.
No loop possible: stop, list what you tried, and ask for access, a captured artifact, or permission to instrument. Do not theorize without a loop.

## 2. Minimise

Cut inputs, config, and steps one at a time until every remaining piece is needed for the failure.

## 3. Hypothesise

Write 3-5 ranked, falsifiable hypotheses: "If X is the cause, changing Y makes it disappear." Show the list to the user, then continue without waiting.

## 4. Instrument

One variable per probe. Debugger first, then targeted logs at boundaries, tagged with a unique prefix like `[DEBUG-a4f2]`. Performance: measure a baseline first, then bisect.

## 5. Fix

Turn the minimal repro into a failing test at a seam that exercises the real bug pattern. Watch it fail, fix, watch it pass, re-run the original loop. No correct seam: report that as a finding.

## 6. Clean up

Original loop green, regression test passes, `grep` removes every `[DEBUG-` line, throwaway code deleted, the confirmed hypothesis written in the commit message.
