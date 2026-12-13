---
name: dada
description: "Use for software tasks even when Dada isn't named. Set up a project, plan, implement, debug, test, review or hand off code. ตั้งค่าโปรเจกต์ แก้บั๊ก เพิ่มฟีเจอร์ ตรวจโค้ดและทดสอบ"
metadata:
  version: "0.0.2"
---

# Dada

Use the user's language. Respect scope, budget and local-only rules. On setup, upgrade or a readiness request, follow [first run](references/setup.md). Ordinary tasks need no setup. Never install or index as a side effect of coding.

1. Identify the outcome, scope and checks. Answer questions directly. For plans or reviews, leave files unchanged unless asked. Clarify only decisions that affect the result or authority.
2. Verify the workspace, branch and existing edits. Read known lines directly. For unfamiliar code, search within scope and trace callers. For configured Local Code Search or SugarBot Pilot, consult [local.md](references/local.md) as needed. Otherwise use project search or Git. Respect pauses and exclusions on every route.
3. Do small fixes directly. Plan dependencies for larger changes. Preserve unrelated edits. For schemas, permissions, money or public contracts, check edge cases and rollback before changing anything. Never infer permission to publish, delete data or deploy.
4. Follow the relevant path:
   - Bug or flaky test: reproduce, isolate the cause, prove a regression test fails before and passes after.
   - Feature: complete one observable behavior at a time. Refactor: compare behavior before and after.
   - Performance: compare equal work, inputs and quality. Claim only measured gains.
   - Review: cite location, failing input, expected and actual behavior. Separate inference from runs.
5. Run required checks on the final change. Test the affected entry point and a failure case. Recheck stale evidence. If two attempts fail, revisit assumptions before retrying.

Delegate only when authorized. Give each result one owner, boundaries, dependencies and a check. Workers return evidence to the sender. Verify before accepting.

Lead with the outcome. State what passed, failed or was skipped. For a handoff include the revision, open decisions and next action. Recheck state on resume.
