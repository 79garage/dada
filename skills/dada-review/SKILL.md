---
name: dada-review
description: Evidence-based review of a diff; every finding has a failing case. Add 'debt' to list shortcuts.
disable-model-invocation: true
---

# dada review

Lists findings; changes no code unless asked.

**Scope:** what the user names, else uncommitted changes, else the last commit. Intent in one sentence. Use the diff and files already in context; read only what is missing (callers of changed functions, callees, tests). State the load you assumed.

**Depth:** one pass in the main session. Deep (L, risky, or asked): one fresh reviewer subagent on a different model if available; never more than 2.

**Look for, in order:** 1 bug (wrong result, crash, missed edge, broken caller) · 2 risk (injection, secrets, missing input checks, swallowed errors, writes without a transaction) · 3 load (races, query per item, O(n^2), unbounded growth) · 4 missing test on risky logic · 5 real slowdowns · 6 lean (dead code, unused options, needless abstraction, near-copies, a new dependency for a few lines). Keep spec gaps (quote the spec) apart from standards (repo rules beat generic smells; skip what tooling enforces).

**Proof:** every finding has a concrete case, "this input gives this wrong result", proven by a run where possible, else by re-read lines with a real caller. No case, no finding. No style taste. A `shortcut:` comment naming its limit is a decision, not a finding, unless the load already crosses it.

**Output:** `What this change does:` 1-2 sentences. Numbered findings under **Must fix**, **Should fix**, **Nice to have** (skip empty groups): `N. **Title** (file:lines) - Problem. Evidence. Fix (smallest, prefer deletion).` End with `Verdict: Ship.` or `Verdict: fix 1 and 3 first.`, plus `Not checked:` if something mattered.

**Debt mode** (`/dada-review debt`): `git grep -nE '(#|//|/[*]|--) ?shortcut:'`, one row per marker: `file:line, ceiling, upgrade trigger`; tag `no-trigger`. End with `N markers, M with no trigger.`
