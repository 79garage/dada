# dada tickets for a local coder (read only with `local: on`, M or L work)

Plan in this session first. Split the work into tickets that a smaller model can finish without judgment: one behavior each, at most 3 files, a test that proves it. Keep design, debugging and risky logic here (see `../dada-local/SKILL.md`).

```json
{
  "goal": "add() returns the sum of two numbers",
  "files": ["src/calc.py"],
  "examples": ["add(2, 3) == 5", "add(-1, 1) == 0"],
  "test": "python -m pytest tests/test_calc.py -q",
  "do_not_touch": ["tests/test_calc.py"],
  "notes": "keep the signature; no new dependencies",
  "risk": []
}
```

- `test` must run before the change (it may fail). Prefer one focused test file; write or update the test yourself in this session first if none exists.
- Put the test file in `do_not_touch` so the local model cannot weaken it.
- A non-empty `risk` (money, security, schema, migration, concurrency, public API) keeps the ticket here.
- After `done`, review the diff as you would any author's; run the full applicable suite once after all tickets.
