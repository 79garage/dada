# dada model roles (read only when choosing a model: L work, subagents, reviewers)

Pick by role, not only by size. Use tiers; the config maps each tier to a model the host accepts (`<host>.<tier>` beats `<tier>`, see `budget.md`). Unmapped on another host: map by capability within what it offers (cheapest/fastest = small, everyday = medium, most capable = large, top = max if present). Unsure what a model is good at: use the session model and say so.

| Role | Tier | Why |
| --- | --- | --- |
| Search, read, summarize, list callers, mechanical edits, handoff notes | small | fast and cheapest; the work needs reading, not judgment |
| Everyday coding: features, tests, refactors in one module | medium | good speed and capability for routine code |
| Design, cross-module features, hard debugging, perf analysis, security or money logic, migrations | large | deeper reasoning where a mistake costs most |
| The hardest long-horizon or highest-stakes work, only when asked or large fails | max | most capable, slowest, most expensive |
| Reviewer | large, a different model from the author | a second model catches what the author's model misses |

Claude defaults (Anthropic's positioning): small = Haiku (fastest, lowest cost), medium = Sonnet (speed and capability for everyday coding and agent work), large = Opus (default high-capability model), max = Fable (most capable, for the most demanding reasoning and long-horizon work).

- Prefer a lower effort or reasoning setting on the same model for simple subagent work before dropping a tier.
- Judge cost per finished task: a cheaper model that needs a second fix round is not cheaper.
- Start line for L names each real model and the reason, e.g. `dada: debug · L · main: large = opus (hard reasoning) · helpers: small = haiku (search) · review: large, other model`; unknown: `session model`.
- "Which model?": run `python3 ../dada-setup/scripts/which_models.py --host <host>` and show its lines.
