# First run

Use the current agent and its permissions. Never switch models, grant access, install the multi-skill plugin or add hooks. Check first. A setup request for Dada alone permits one skill. Indexing, automatic rules and extra software require their own authority.

## Activate once

- In OpenBot, use the shared skill named exactly `dada`. Inspect the target with `read_agent` and match `list_local_skills` and `read_local_skill`. Install the selected revision with `install_local_skill` only if requested and missing or outdated. Enable with `set_skill_enabled` only if requested and disabled. Recheck the target. Do not write into managed folders by hand.
- Other hosts can run the verified bundle's helper with `--install-to "SKILLS_DIR"` for one scope. A repeat is a no-op. Use `--upgrade` only for an authorized upgrade from an unchanged 0.0.1 through 0.0.5. The helper keeps `.dada-backup-<old version>` next to the skills directory. Leave conflicts, older subskills and hooks intact. Report overlapping triggers. Reload skills if needed.

## Automatic use

If the user wants coding requests to use Dada automatically, add `--auto`. It appends one Dada rule in the chosen workspace only, in `AGENTS.md` next to `.agents` or `CLAUDE.local.md` next to `.claude`. In OpenBot run the installed helper in the target agent's workspace, without `--install-to`. Review existing instructions first. Do not add a rule to a shared project without authority. Keep existing rules on conflict. Reload and verify actual skill use on a natural-language task. Discovery alone may skip a skill.

## Check the intended project

Use Python 3.8+ from a trusted runtime and the absolute path to [setup.py](../scripts/setup.py). Replace placeholders. Keep only authorized flags.

```text
python -IB "PATH_TO_DADA/scripts/setup.py" --project "GIT_ROOT"
```

Use the user's specific worktree. Omit the project if unknown. Never infer a root from the first search result. If access is missing, name the folder needed. Without Python, read the skill directly, use Git and existing scoped tools, and mark the automated checks skipped.

- **Local checks** only contact the expected loopback service (default port 8093, override with `--port`). File verification alone does not confirm a working model.
- **Install** missing Windows x64 tools (latest Local Code Search, SugarBot Pilot 0.0.1) only when requested. Choose `--tools search`, `--tools pilot` or `--tools both`. Supply `--packages "FOLDER"` for an authorized offline kit. For authorized downloads instead supply `--search-repo OWNER/REPO` and/or `--pilot-repo OWNER/REPO` using the signed-in GitHub CLI. Search downloads come only from `79garage/local-code-search`: the latest release, checked against its GitHub SHA-256. An offline kit must hold 7.3.2. An installed newer copy is kept; the user starts it from Windows. Never guess private sources or run unverified packages. Add `--start` only to launch the installed search service on request.
- **Connect** with `--connect` only when indexing that exact Git root is authorized. Indexing can include untracked files and use the configured embedding service. Apply any approved `--include "src/**"` or `--exclude "private/**"` rules at registration. Repeat flags for more rules. A subfolder grant never permits indexing its parent. Do not relax existing policies. The scoped CLI works without MCP. For MCP use the host's approved single-project connection and verify it with [local.md](local.md).
- **Test** with `--probe` for an authorized local search and synthetic two-choice model check. The probe never sends code to Pilot. Use `--pilot-exe` for a verified nonstandard location. For a real coding task, follow [local.md](local.md) and read back source evidence.

## Report

Report the skill, worktree, search and model separately. Exit 1 means blocked. Exit 2 means a requested check is incomplete or flags were invalid. Inspect the JSON even on exit 0. Only `ready` with files and a matching branch denotes indexed text. `responded` verifies transport, not relevance. Only `pick-passed` verifies the model. Never use another project after a mismatch or bypass paused or excluded work. If permitted, work directly without missing optional tools. Give one next action for the first missing requirement. For ordinary requests, do not repeat setup.
