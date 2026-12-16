# dada local delegation (read before splitting local tickets and after a local result)

Adds detail to `SKILL.md` and `../dada-go/tickets.md`. It does not repeat their gate or fallback ladder.

## Before sending
- Check the configured local server answers: `python3 scripts/detect.py` from the dada-local folder. It is read-only; it finds servers and lists models.
- The endpoint comes from `local.url` in config. Never hard-code a host, port or model name.
- Never stop, restart or reconfigure a server you did not start.
- If the server is down, do not fix it here: follow the fallback ladder in `SKILL.md`.

## Size and order tickets
- On top of the gate: aim for about 200 changed lines or fewer per ticket.
- Keep the ticket prompt within about half of `local.context` minus a reserve of about 3k tokens for the reply.
- Every ticket has a `test` that runs.
- Order by dependency: a ticket starts only after the tickets it depends on pass.
- Prepare the interfaces, stubs and the locked test yourself, before sending.

## Ticket brief
Map onto the JSON fields of `../dada-go/tickets.md`:

- `goal`: the behaviour to add or fix, one sentence.
- `files`: the exact files the model may edit (at most 3), nothing else.
- `examples`: at least one concrete input and output.
- `test`: the command that proves it; its test file goes in `do_not_touch`.
- `notes`: interfaces and signatures that must not change, style, no new dependencies.
- The script sends the current content of `files` as context; put extra context only in `notes`, and only what the ticket needs.

## Send
- Use one invocation per goal. Batch only independent tickets with disjoint files as described in `SKILL.md`. Keep the time limit and attempt count in the task record.
- The script sends only the listed files and the ticket; keep the ticket to what it needs.

## After the result: check before accepting
1. `git diff --stat`: only the listed files changed, size near the limit.
2. Grep the diff for fake completion: `TODO`, unimplemented, stub, commented-out code, swallowed errors, deleted or skipped tests.
3. Grep for hard-coded hosts, ports, keys or secrets.
4. No edits to `do_not_touch` files.
5. Run the ticket `test`; run the full applicable suite once after all tickets, as in `../dada-go/verification.md`.
6. Model-written tests must assert the spec, not mirror the code.
7. Run the feature once for real on throwaway data. For UI, look at it yourself.
8. If the script reports a test failure, re-run the test yourself before blaming the model.

## When a ticket fails
- The script can retry once using the error tail. Check the reported attempts.
- Follow the fallback ladder in `SKILL.md`. Never requeue a renamed or subdivided version of the failed goal.
- Check your own ticket first: a wrong path or a missing signature is a frequent cause.

## Keep this session's tokens low
- Review with `git diff --stat`, targeted grep and the tail of test output, not whole files.
- Report per ticket: local or fallback, with the reason (each run is logged to `.dada/local-stats.json`). Report the share of new lines written locally only when you measured it with `git diff --numstat`.

## Quick checklist
- [ ] `scripts/detect.py` says the server answers; nothing restarted.
- [ ] Ticket is about 200 lines or fewer, fits half of `local.context` minus 3k, has a `test`.
- [ ] Interfaces, stubs and the locked test prepared before sending.
- [ ] One ticket per run, in dependency order.
- [ ] Diff scope, no fake completion, no hard-coded values, locked tests and full suite pass.
- [ ] Real run on throwaway data.
- [ ] One retry already spent; then the fallback ladder.
