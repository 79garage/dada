---
name: dada-plan
description: Plan large or risky work and settle scope, decisions and checks in one approval.
disable-model-invocation: true
---

# dada plan

Before implementation, inspect the affected entry points, callers and contracts. Identify what the user wants to be able to do and which check will establish it. Investigate with read-only evidence or an isolated probe.

Use [Verification](../dada-go/verification.md) to identify mandatory checks and choose evidence for the plan. State the required gates and what would cause you to expand testing.

Keep the plan short enough for the user to decide in one reply. Include the scope, the consequential trade-off if there is one, your recommendation, implementation steps and verification. Identify external actions or irreversible steps separately so their authorization is explicit.

Collect outstanding product decisions and any required approval **in the same opening message**. Make clear that accepting the recommendations also approves the described local work. If the user has already delegated the whole stated scope and the choices are routine, share the plan and proceed. A request for a plan alone ends with the plan.

Once agreed, carry the work through its checks. Diagnose failed checks and adjust the implementation within scope. Reopen a decision only if new information materially changes the agreed outcome, requires new authority or blocks progress.
