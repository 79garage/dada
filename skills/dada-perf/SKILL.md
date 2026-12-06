---
name: dada-perf
description: Improve speed, memory, or another metric with measurement - baseline, explain the number, one change per measurement, keep or revert. Use for /dada-perf, slow pages, slow queries, high memory, or a metric to improve.
---

# dada perf

Never claim a win from reading code. Every change is tied to a measurement.

1. **Reproduce.** Pick a realistic workload that shows the user's complaint (data size, concurrency, cold vs warm). No repro, no tuning.
2. **Baseline.** One repeatable command that prints the metric. Take the median of several runs, and note the noise range. Profile (profiler, query plan, trace) to find where time or memory goes.
3. **Explain the number.** Before trusting it: does it measure the work you think (no cache hit, no error path, no dead-code elimination)? Print a count of work done and errors alongside it.
4. **Cheapest idea first.** Don't do it; do it once (cache, memoize); do less (batch, paginate, index); do it later (lazy, defer); do it in the background; do it concurrently; do it cheaper (better algorithm or data structure).
5. **Loop.** One change, measure, run the regression tests. Keep only if the metric moves beyond noise and tests stay green; otherwise revert fully. Log each attempt in one line: hypothesis, before, after, kept or reverted.
6. **Stop** when the target is met or the remaining ideas cost more than they save. Correctness and simplicity beat the number.

Report: metric and workload, baseline to final with percent change, kept changes one line each, reverted attempts count, the command to re-measure.
