# Changelog

## 1.2.1

- Credits moved from the READMEs to `NOTICE`, with the copyright lines and MIT text of pstack, mattpocock/skills, and ponytail.

## 1.2.0

- Renamed `dada` to `dada-go` and `i-have-adhd` to `dada-focus`, so every skill has the dada prefix and none collides with other published skills (checked with GitHub code search: no other `name: dada-*` skills found; `name: dada` and `name: i-have-adhd` already exist elsewhere).
- Config key `adhd_mode` is now `focus_mode`; the hook and `dada-focus` still read the old key.
- `install.sh` moves the old 1.1 folders to a backup, only when they are dada's own.

## 1.1.0

- Core skill renamed `dada-mode` to `dada`; it now routes plain requests to a playbook by itself.
- SessionStart hook: one line of context, read-only, only at session start, clear, or compact.
- `dada-setup` auto mode: saves defaults on first use without questions.
- `install.sh hook`: adds the hook to Claude Code settings after a yes/no prompt, with a backup.
- `dada-review`: priority order, numbered findings with proof, verdict line, `debt` mode for `shortcut:` markers.
- `dada`: smallest-complete-change ladder, never-cut list, risky logic ships with a test.
- `i-have-adhd` focus mode.

## 1.0.0

- First release: `dada`, `dada-plan`, `dada-feature`, `dada-refactor`, `dada-debug`, `dada-perf`, `dada-test`, `dada-review`, `dada-handoff`, `dada-setup`.
- Task sizes S/M/L, token budgets, model tiers per task type.
