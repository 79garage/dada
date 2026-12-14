---
name: dada
description: "Use for software tasks even without naming Dada. Plan, code, debug, refactor, test, review, audit or hand off. ตั้งค่าโปรเจกต์ แก้บั๊ก ทดสอบ ตรวจโค้ดและหนี้ทางเทคนิค"
metadata:
  version: "0.0.4"
---

# Dada

Use the user's language. Honor scope, budget and local-only rules. Use [first run](references/setup.md) only for setup, upgrades or readiness. Never assume permission to install, index, delete data, publish or deploy.

1. For reviews, audits or debt, read [review.md](references/review.md) before inspecting code. Keep plans and reports read-only unless asked. Define success and checks. Clarify only consequential decisions.
2. Verify workspace, branch and edits. Read known lines directly. Before editing, search for existing implementations and trace affected callers, exports, config, fixtures and tests. When Local Code Search is configured, [choose by task](references/local.md) for lookup, debugging, impact, rules or review. Otherwise use scoped Git or project tools. Respect pauses and exclusions.
3. Requirements met? Verify and stop. Reuse project code first, then platform features or standard libraries, then installed packages. Justify new dependencies. Make the smallest complete, readable change. Skip speculative layers. Preserve unrelated edits, validation, error handling, security and accessibility.
4. Plan larger changes by dependency. Check edge cases and rollback before changing schemas, permissions, money or public contracts.
   - Bugs and flakes: reproduce, isolate, fix the cause once. Show a regression test failing then passing.
   - Features: deliver one behavior at a time. Refactors: compare behavior before and after.
   - Performance: measure equal work, inputs and quality. Claim only measured gains.
5. Add tests for risky logic. Check the entry point and a failure case. Run required checks on final changes. Refresh stale evidence. Reassess after two failed attempts.

Delegate only when authorized. Assign one owner, scope, dependencies and checks per result. Verify returned evidence.

Lead with results. Keep routine replies brief. Separate inspection from tests passed, failed, blocked or skipped. Record shortcut limits and revisit triggers. Hand off revision, pending decisions and next action. Recheck on resume.
