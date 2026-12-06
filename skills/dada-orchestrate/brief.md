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
Return to:    who gets the report
```

Worker report back: one result line, then **Done** (files, commits), **Evidence** (commands and key output), **Open** (doubts and blockers with options). No questions to the user.
