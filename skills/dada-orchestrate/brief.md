# dada brief template (read once per orchestrated task)

One brief per independent deliverable. Leave a field out when it does not apply; never invent a card, board or environment the user does not have.

```
Ref:          issue, card or chat message the work comes from (if any)
Goal:         the outcome in one sentence
Done when:    tests or evidence that prove it (commands, expected output)
Target state: branch, PR or environment the result must reach (if any)
Scope:        repos, files or modules allowed; board fields allowed (if any)
Do not touch: files, data, environments and settings that stay unchanged
Authority:    commit / push / PR / merge / deploy: which are allowed
User answers: decisions already made, quoted
Size:         S / M / L
Risk flags:   schema, public API, money or tax, security, data migration, concurrency
Model:        tier and resolved model for a local worker (e.g. medium = sonnet)
Mode:         worker
Assignee:     who owns this piece
Depends on:   pieces that must pass before this one starts, if any
Return to:    who gets the report and resolves blockers
```

## Role and handoff

Identify the sender and assignee from the authorized dispatch, the host's delivery details, or the addressed brief. Use `Return to` for blockers and evidence. The model's location does not identify its role.

- **Confirm first:** A pasted brief for another assignee with no new assignment is reference material. Ask the sender to confirm who should act before editing or dispatching.

- **Dispatcher:** Read the source card or request. Use [Dispatch and Verify](SKILL.md) and honor existing team and local settings. Give each piece a result that can be checked independently. Send only the ready piece's brief to its assignee. Send a brief only when every prerequisite has passing evidence. For example, if migration B depends on review A and A has no passing evidence, send A now and queue B. Check evidence against the brief and card before accepting each piece.
- **Worker:** Check the assigned outcome, scope, access, and required checks before editing. If the whole piece exceeds your capacity, say what you can take and what needs to go back to the sender, with reasons. Split in-scope work into checkable steps you can do yourself. Send blockers and questions about scope or authority only to the return contact. Keep authorized pieces moving while waiting. Workers skip the start line and report **Done**, **Evidence**, and **Open** to that contact.
- **Direct:** Own the work and report to the user when they ask you to do it yourself. Use Worker mode only when an addressed worker brief exists. Apply the same handoff rules if the work needs multiple steps and must pause.

For split work, record verified pieces and evidence, pending pieces in order, blockers, and the next ready piece in the existing card or task record. Use the [handoff note](../dada-handoff/SKILL.md) if the record is unavailable, and pass its location to the next session. Update the record after each check and before pausing. On resume, read it, recheck the current files and prerequisites, and take the next ready piece. Keep the card open until all required pieces and checks pass. Report out-of-scope findings without editing them.
