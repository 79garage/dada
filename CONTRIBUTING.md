# Contributing

dada stays small on purpose. Every line in a skill is read by an agent on every use, so it must change what the agent does.

- **One skill, one job.** Keep each `SKILL.md` under about 3 KB (the `dada-go` router under about 7.5 KB).
- **Frontmatter:** `name` matches the folder, `description` is one line saying what it does and when to use it, no angle brackets.
- **Generic only.** No personal paths, account names, tokens, or tool-specific model names outside the default tier map.
- **Prefer structure over prose.** If agents keep making the same mistake, suggest a check, test, or script before adding a sentence.
- **Show evidence.** A PR that changes behavior says what task you ran before and after, and what changed.

Before opening a PR:

```bash
bash scripts/check.sh
bash scripts/test-install.sh
```

Run the installer checks from a Git checkout with the complete release history. The checks install original skill files into temporary home directories before upgrading.

Add a line to `CHANGELOG.md` under a new version.
