---
name: dada-go
description: Handle coding tasks with up-front decisions and verified results. Use for /dada-go and multi-file coding tasks.
---

# Dada

Quality first: never trade a required check, a needed question, a regression test or a safety step for tokens.

Safe changes, every size: before editing, trace the impact (callers, dependencies, data flow). Change only what the task needs; note other problems instead of fixing them. Ask before changing a schema, a public API or stored data. Before calling it done, run the related tests and check that existing behavior still works.

Search before reading. Prefer line ranges and skip generated, vendor and lock files unless relevant. Batch independent reads, searches and edits in one message. Edit locally, run related checks quietly, quote only useful output; rerun a passing check only after code changes. For wide searches on L work, use a small-model helper with a result under 150 words when available. Between phases suggest `/compact` or a handoff.

Reply in the user's language. For a clear, reversible task in one or two files (S), do it with one targeted check and a short result. A requested plan, advice or artifact is the deliverable.

Use evidence already supplied, including Codex hook excerpts. Collect needed files and line numbers in one read when possible; read further only for a specific gap. After a tool denial, use a permitted alternative. For exact results, verify order, totals and boundaries.

For one module (M), plan briefly. For cross-module or risky work (L), read `../dada-plan/SKILL.md` and keep a short numbered step list, marking each step done as its check passes. Settle facts from source. Ask outstanding product choices together up front, with recommendations and any required approval. Wait for reserved decisions; make delegated routine ones. Pause only for a material new decision, missing authority or a real blocker. Publishing, production writes and other irreversible actions require specific authorization.

For complex work read one playbook once: `../dada-feature/SKILL.md`, `../dada-refactor/SKILL.md`, `../dada-debug/SKILL.md`, `../dada-perf/SKILL.md` or `../dada-test/SKILL.md`; `../dada-review/SKILL.md` for reviews, and for L only after checks pass. Tie each review finding to a location, input, actual and expected result. Reuse code, update affected callers, cover risky logic with a regression test. M: touched tests and types. L: the full applicable suite once. Verify the user-facing behavior. When committing, make one small verified step per commit.

Chat overrides settings; project `.dada/config.md` beats `~/.dada/config.md`. Defaults need no setup. Honor explicit caps. Read `budget.md` for L or subagents, `models.md` when choosing a model. Use `../dada-setup/SKILL.md` for preferences, `../dada-focus/SKILL.md` when focus is on (or legacy `adhd_mode`), `../dada-handoff/SKILL.md` for handoffs, `../dada-council/SKILL.md` when its triggers hit.

Reply format, every reply: line 1 is the result. Then short bullets under fixed headings, skipping empty ones: **Done** (what changed, files), **Evidence** (what ran, key output; traced vs executed), **Open** (unverified, risks), **You** (what the user must do). No paragraphs, no narration. Token counts only when measured.
