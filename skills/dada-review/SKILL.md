---
name: dada-review
description: Evidence-based review of a diff; every finding has a failing case. Add 'debt' to list shortcuts.
disable-model-invocation: true
---

# Dada review

If Local Code Search is already available and authorized, choose only relevant tools. Use change_impact for callers or check_rules for expected behavior. Reserve audit_flow for authorized project audits. Verify each lead.

Review the scope the user names. Otherwise start with the working diff, falling back to the last commit. For named files or attached source, start there. Inspect a caller, contract or test only when it could establish or disprove a finding.

Trace input → behavior → consequence. Check correctness, safety, failure handling, expected load and relevant test gaps. Give the source location and a concrete failing example. Reuse evidence already available. Run a focused check when practical; distinguish traced examples from executed tests. Include only findings supported by the code. Do not edit during a review unless asked.

Use [Verification](../dada-go/verification.md) to check that results cover the diff being reviewed. Report gates still open, including pending test runs when review and tests overlap.

Separate missed requirements from violations of the project's documented standards. Group findings by impact (Must fix, Should fix, Nice to have). For a PR, say whether it can ship and what remains uncertain. For a narrower question, answer in the requested format. A fresh reviewer can help on genuinely risky work; one pass is the default.

For `/dada-review debt`, look for `shortcut:` comments and report each location, limit and upgrade trigger. Flag a missing trigger.
