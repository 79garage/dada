---
name: dada-review
description: Evidence-based review of a diff or design - correct, safe, holds under load, tested, fast, lean. Every finding needs a concrete failing case. Use for /dada-review, "review this", "review my PR", "is this over-engineered", or "/dada-review debt" to list shortcut markers.
---

# dada review

Lists findings; changes no code unless the user asks.

## Scope

What the user names (uncommitted changes, a branch, a PR, files). Otherwise uncommitted changes, else the last commit. State the intent in one sentence from the request, commits, or PR description. Read the diff, then the callers of every changed function, the functions it calls, and the tests. Find the expected load (README, deploy config) and say which load you assumed.

## Depth

- **Default:** single pass in the main session.
- **Deep (L, risky, or on request):** one reviewer subagent with a fresh context, on a different model from the author if available. Never more than 2.

## Look for, in this order

1. **Bug:** wrong result, crash, missed edge (empty, zero, last item, rounding, time zones), a caller broken by the change.
2. **Risk:** injection, secrets, missing input checks, swallowed errors, writes without a transaction.
3. **Load:** check-then-write races, a query per item, O(n^2) on big input, lists that only grow.
4. **Missing test:** risky logic with no test that fails when it breaks.
5. **Speed:** real slowdowns; small wins are suggestions.
6. **Lean:** dead code, unused options, yagni abstraction, near-copies, a helper the repo already has, a new dependency for a few lines.

Two axes, kept separate: **Spec** (missing, partial, or wrong requirements, scope creep; quote the spec line) and **Standards** (the repo's documented rules override generic smells; skip what tooling enforces).

## Proof

Every finding needs a concrete case: "this input leads to this wrong result". Prove it with a run where you can (failing test, repro, command output); otherwise re-read the lines and confirm the caller exists and the value can really occur. No case, no finding. No style taste, no "consider". A `shortcut:` comment that names its limit is a decision, not a finding, unless the expected load already crosses it.

## Output

`What this change does:` two or three sentences. Then numbered findings in **Must fix** (bug, security, data loss, breaks at the expected load), **Should fix**, **Nice to have**; skip empty groups. Each finding:

`N. **Title** (file:lines)` - Problem: the concrete case. Evidence: command and output, or the lines read. Fix: the smallest fix, preferring deletion. If skipped: the consequence.

End with `Verdict: Ship.` or `Verdict: fix 1 and 3 first.`, `Lean: -N lines possible.` when lean findings exist, and `Not checked:` in one line if something mattered.

## Debt mode (`/dada-review debt`)

`git grep -nE '(#|//|/[*]|--) ?shortcut:'` and list one row per marker: `file:line, ceiling, upgrade trigger`. Tag markers with no trigger as `no-trigger`. End with `N markers, M with no trigger.`
