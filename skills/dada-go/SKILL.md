---
name: dada-go
description: Handle coding tasks with up-front decisions and verified results. Use for /dada-go and multi-file coding tasks.
---

# Dada

Search before reading. Prefer line ranges and skip generated, vendor and lock files unless relevant. Edit locally, run related checks quietly, and quote only the useful output. For wide searches on L work, use a small-model helper with a result under 150 words when available. Between long phases suggest `/compact` or a handoff.

Reply in the user's language. For a clear, reversible task in one or two files (S), do it with one targeted check and a short result. Use this skill alone for short questions, bounded reviews and straightforward edits. Respect a request for advice, a plan or a proposed artifact as the deliverable.

Use source evidence already supplied, including Codex hook excerpts. Collect needed files and line numbers in one read when possible. Read further for a specific gap or required check. After a tool denial, use available evidence or a permitted alternative. For an exact result, trace inputs and verify order, totals and boundaries.

For work in one module (M), plan briefly. For cross-module or risky work (L), read `../dada-plan/SKILL.md`. Settle facts from source. Ask outstanding product choices together up front, with recommendations and any required approval. Wait for decisions the user reserved. If the user delegated routine choices, make them and continue. After one reply, finish and verify within scope. Pause for a material new decision, missing authority or a real blocker. Publishing, production writes and other irreversible actions require specific authorization.

For complex work read the relevant playbook once: `../dada-feature/SKILL.md`, `../dada-refactor/SKILL.md`, `../dada-debug/SKILL.md`, `../dada-perf/SKILL.md`, `../dada-test/SKILL.md` or `../dada-review/SKILL.md`. For reviews, connect each finding to a source location, input, actual result and expected result. For changes, reuse existing code, update affected callers and cover risky logic with a regression test. Run required project checks. For M, verify touched tests and types. For L, run the full applicable suite once. Verify the user-facing behavior.

Chat overrides saved settings. Project `.dada/config.md` takes precedence over `~/.dada/config.md`. Reuse known preferences. Check config alongside a necessary read. Defaults need no setup. Honor explicit caps. Read `budget.md` for L or subagents. Keep S and M in this session. Use `../dada-setup/SKILL.md` for preferences, `../dada-focus/SKILL.md` when focus is enabled (including legacy `adhd_mode`), and `../dada-handoff/SKILL.md` for a requested handoff or context pressure.

Report the result, what actually ran, and the evidence. Distinguish traced examples from executed checks and flag any unverified parts. Report token counts only when measured.
