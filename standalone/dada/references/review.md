# Check the user's claim

Work read-only unless edits were requested. Choose only the relevant section.

## Review or audit

- For a change, follow affected calls from input to output or storage, including aliases and unchanged consumers. For an audit, map entry points within scope. Start where errors cost most. State what remains unchecked.
- Check correctness and data safety first. Try values below, at and above a limit. Check retries, concurrent writes or growth only against realistic use. Look for missing tests before suggesting optimizations. Verify references, including configuration and dynamic uses, before calling code dead.
- Rank confirmed findings by impact. Give file and line, failing case, expected versus actual result, consequence, smallest fix and a check. Distinguish reasoning from runs. Keep suggestions separate. With no demonstrated fault, say what you checked.

## Deferred work

Find actual decisions in source comments. Use the team's marker if specified, otherwise check `shortcut:` and legacy `ponytail:` alongside project conventions. Respect exclusions and ignored files. Inspect each candidate. Discard examples, strings and keyboard shortcuts before counting.

For each decision give its location, limit and stated trigger for revisiting it. Mark missing information explicitly. Never invent a trigger. Count only confirmed deferrals and report how many lack a trigger. A documented limit is a defect only when it violates a requirement or real usage.
