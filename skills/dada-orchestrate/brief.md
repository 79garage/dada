# dada brief template (M/L only, read on demand)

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
mode: worker
Baseline:     revision, caller and verified example or API
Cases:        normal input and failure boundary with expected observations
Local limit:  time limit, original goal, attempts already used (including automatic retries)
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

## Local handoff
- Track the original goal, revision, time limit, attempts and evidence in the existing task across sessions. Count automatic retries. A missing edit, failed build or wrong outcome consumes an attempt. Renaming or splitting never resets the count.
- On timeout or two failed local attempts, stop local dispatch for that goal. Check for active writers before taking over. Follow the [fallback ladder](../dada-local/SKILL.md) within existing permissions and privacy limits. Ask only for a real blocker.


- A worker result closes only its brief. For a fix, trace the caller and verify the normal case and original failure boundary on the target build. Distinguish mock results from observed behavior.

- The primary developer owns design, sensitive changes, integration and acceptance. Delegate only when authorized and when the independent result saves more time than briefing and review. Keep working on the main path. Never turn a single fix into a chain of dependent local prompts.

Worker mode: stay in the assigned files, verify the exact API against the target revision and return discrepancies to the owner. No recursive delegation, self-retries or weaker assertions. Report actual changes, expected and observed results, redacted failures and any running writer. A test-only reproduction must reach the expected assertion. A build error proves no regression.
