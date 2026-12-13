# Contributing

dada stays small on purpose. Every line in a skill is read by an agent on every use, so it must change what the agent does.

- **One skill, one job.** Keep each `SKILL.md` under about 3 KB (the `dada-go` router under about 7.5 KB).
- **Frontmatter:** `name` matches the folder, `description` is one line saying what it does and when to use it, no angle brackets.
- **Generic only.** No personal paths, account names, tokens, or tool-specific model names outside the default tier map.
- **Prefer structure over prose.** If agents keep making the same mistake, suggest a check, test, or script before adding a sentence.
- **Show evidence.** A PR that changes behavior says what task you ran before and after, and what changed.

The standalone entry lives under `standalone/dada`. Keep optional setup details in its references. Match its release version across the helper, skill, guides and release notes. The plugin follows its own version.

Before opening a PR:

```bash
bash scripts/check.sh
bash scripts/test-install.sh
```

Run checks from a Git checkout with the full release history and tags. The standalone checks use a loopback fixture and temporary copies of the published skill. For an isolated run use `python -IB scripts/test-standalone.py`. Document each new executable digest and recheck against a downloaded release before updating any pin.

Add a line to `CHANGELOG.md` under a new version.

For a standalone release, run `python -IB scripts/package-standalone.py dist` with a fresh output directory. Verify the ZIP and its SHA-256, then test the extracted helper in a disposable workspace. Only the standalone ZIP and checksum belong on the public skill release.
