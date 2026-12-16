---
name: dada-local
description: Hand one clear coding ticket to a local model, test it, and fall back to cloud on failure.
disable-model-invocation: true
---

# dada local

Used only when config has `local: on` and a `local.coder` model. Without them dada works exactly as before. The cloud session plans and reviews; the local model only writes code for tickets that pass the gate.

## Which tickets
- Only independent tickets from L work when delegation saves time. S and M work stays in the session.
- Never: design or API choices, debugging an unknown cause, security or auth, money, accounting or tax, schema, migrations or stored data, concurrency, anything `../dada-council/SKILL.md` would take.
- Gate (the script checks it too): one-sentence goal, at most 3 files, at least one example, a test command that runs, `do_not_touch`, and the whole ticket under `local.context` (default 32k).

## Run
1. Write the ticket as JSON with the template in `../dada-go/tickets.md`.
2. Run `python3 scripts/local_run.py <ticket.json> --project <repo root>` from this folder. It health-checks the server first (`server: health` fallback if down), streams the reply and stops when no data arrives for `local.stall` (default 90s), sends only the listed files (or only the line ranges in the optional ticket `ranges`) to the local server, applies edits only to them, runs the test, retries once with the tail of the error, and restores the files if it still fails.
   Independent tickets: `python3 scripts/local_run.py t1.json t2.json ... --project <repo root>` runs them in parallel, one per healthy endpoint from `local.url` plus `local.endpoints` (comma-separated); tickets that share files run one after another. It prints a JSON list; exit 0 only if all are done.
3. Read the JSON result. `done`: review the diff like any author's work before accepting it. `fallback`: files are already restored; follow the ladder below.
4. Before splitting tickets and after a local result, use `delegation.md`: sizing, ticket brief and the checks before accepting.

## Fallback ladder, per ticket
1. One invocation per original goal. The runner already allows two attempts. Record its attempts and redacted evidence in the existing task. Do not relaunch a failed goal under a new brief or in a new session.
2. On fallback, timeout or rejected output, verify the actual diff and that no writer remains. Preserve unrelated changes. The primary developer takes over with `../dada-go/SKILL.md` only within existing authority and budget. With `privacy: local-only`, never transfer work to cloud.
3. If no permitted route remains, report the specific blocker and keep independent tickets moving.

Report per ticket: local or fallback, and the reason. Never claim savings from local runs without measured numbers.
