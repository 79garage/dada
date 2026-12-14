# Review only the requested scope

Read-only unless asked to edit. Match the requested depth. Report each fact once, in the user's language.

## Review or audit

For configured projects, [choose a focused search](local.md) for impact, API links or incomplete steps. Confirm candidates before reporting.

Trace real paths from inputs to outputs or storage. Include unchanged callers and aliases. For audits, map entry points and prioritize risk. Test boundaries on both sides and at the limit. Check data loss, retries and concurrency under realistic load before performance or cleanup. Verify dynamic and configuration references before calling code unused.

Rank confirmed issues by impact. Give one short row per finding with file and line, failing input, expected vs actual result, affected callers, smallest fix and check. Omit speculation. End with verification and gaps in one line.

## Deferred work

Inspect source comments using the specified marker or project conventions including `shortcut:` and legacy `ponytail:`. Honor exclusions. Filter out example strings and keyboard shortcuts before counting.

Return only totals (confirmed, missing triggers) and one row per decision with file and line, limit and stated trigger. Mark unknowns explicitly. Never guess triggers. Flag a defect only if the limit breaks a requirement or actual use.
