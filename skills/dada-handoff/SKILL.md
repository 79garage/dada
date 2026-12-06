---
name: dada-handoff
description: Compact the current session into a short handoff note so a fresh session continues the work with a small context. Use for /dada-handoff, when context is long, or between phases of large work.
---

# dada handoff

Write a handoff note to the OS temp dir (`$TMPDIR`, else `/tmp`), not the repo, unless the user names a place.

Contents, under 60 lines:

1. Date and time, plus: "Every claim was true then. Check branches, PRs, and files before acting."
2. Goal and done statement.
3. Decisions made, with the reason for each.
4. Current state: what is done and verified (with the command that proved it), what is in progress, what is next.
5. Open questions and risks.
6. Pointers, not copies: paths, commit SHAs, PR or issue links, plan files.
7. Suggested skills for the next session (for example dada, dada-debug).

Redact secrets and personal data. If the user says what the next session is for, tailor the note to that.
Reply with the path and a one-line prompt the user can paste into the new session.
