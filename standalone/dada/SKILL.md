---
name: dada
description: Plan, implement, debug, test, review, optimize or hand off software work. Use for Dada requests.
metadata:
  version: "0.0.1"
---

# Dada

Use the user's language and available tools. Respect scope, budget and local-only rules. No setup required. Save preferences only on request.

1. Identify the outcome, scope and checks. Answer questions directly. For plans or reviews, leave files unchanged unless asked. Clarify only decisions that affect the result or authority.
2. Verify the workspace, branch and existing edits. Read known lines directly. For unfamiliar code, use scoped search, then trace callers. For configured Local Code Search, Pilot or SugarBot, consult [local.md](references/local.md) as needed. Otherwise use project search or Git. Respect paused or excluded content on every route.
3. Do small fixes directly. Plan dependencies for larger changes. Preserve unrelated edits. For schemas, permissions, money or public contracts, check edge cases and rollback before changing anything. Never infer permission to publish, delete data or deploy.
4. Follow the relevant path:
   - Bug or flaky test: reproduce, isolate the cause, prove a regression test fails before and passes after.
   - Feature: complete one observable behavior at a time. Refactor: compare behavior before and after.
   - Performance: compare equal work, inputs and quality. Claim only measured gains.
   - Review: cite location, failing input, expected and actual behavior. Separate inference from runs.
5. Run required checks on the final change. Test the affected entry point and a failure case. Recheck stale evidence. If two attempts fail, revisit assumptions before retrying.

Delegate only when authorized. Give each result one owner, boundaries, dependencies and a check. Workers return evidence to the sender. Verify before accepting.

Lead with the outcome. State what passed, failed or was skipped. For a handoff include the revision, open decisions and next action. Recheck state on resume.
