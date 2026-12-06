# dada teams (only when config has `team: on`)

Teammates are other agents or people the host can message, listed by role in config (`team_roles`). Solo users skip this file.

## Dispatch
- One owner per independent deliverable; send the brief from `brief.md`.
- Let author and reviewer iterate directly; step in only for blockers, scope changes or decisions the user reserved.
- Use a local `dada-go` worker only when no teammate owns the step.

## Verify before accepting
- The reviewed commit SHA is on the target branch (not only on a feature branch).
- If the brief targets a running environment: the deployed version matches that SHA and its health check passes.
- Acceptance checks ran in the real environment named in the brief, with output quoted.
- Only then update the card, board or handoff notes, and only the fields the brief allows (`board_fields`).

## Never without the user's explicit go
- Touching a shared or production environment (UAT, staging, prod) beyond what the brief authorizes.
- Moving cards between sprints or changing fields outside `board_fields`.
