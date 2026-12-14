# Dada

![Plan, code and verify](assets/dada-banner.png)

**One skill for coding tasks.** Ask your agent to plan a feature, fix a bug or verify a change. Dada guides the work and reports what was tested.

[![dada skill](https://img.shields.io/badge/skill-0.0.4-16885e)](https://github.com/79garage/dada/releases/tag/skill-v0.0.4) [![plugin](https://img.shields.io/badge/version-2.2.1-blue)](PLUGIN.md) [![Checks](https://github.com/79garage/dada/actions/workflows/check.yml/badge.svg?branch=main)](https://github.com/79garage/dada/actions/workflows/check.yml) [![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

[ภาษาไทย](README.th.md) · [Download dada-0.0.4.zip](https://github.com/79garage/dada/releases/download/skill-v0.0.4/dada-0.0.4.zip) · [SHA-256](https://github.com/79garage/dada/releases/download/skill-v0.0.4/dada-0.0.4.zip.sha256) · [First run](standalone/README.md) · [Plugin guide](PLUGIN.md)

<a id="install-for-codex"></a>
## Start with a new agent

In **OpenBot** with a shared `dada` skill, send this once in the new agent’s chat.

> Install and enable the standalone dada skill from the shared library for yourself. Use it automatically for coding tasks in this agent's workspace. Check this project's existing tools and tell me what works. Leave the project files unchanged.

The agent can use its own workspace instructions. If working in a shared repository, get permission before changing shared instructions. The skill uses the agent’s current model and access.

For **Claude Code, Codex or another host**, verify the ZIP against the SHA-256 above. Extract it outside your project and install only `dada/` in one scope. See the [setup guide](standalone/README.md) for commands, upgrades and rollback.

## Your first task

In a new session, try this in a project you can read.

> Review the last change. Show the file, line and a failing example. Do not edit anything.

A useful answer distinguishes source inspection from tests actually run. If the host skips automatic skill selection, say **“Use dada”** or opt into the workspace instruction. No automatic selection works on every host.

**New in 0.0.4** · Choose a [local search tool](standalone/dada/references/local.md) by task with Local Code Search 1.0.0. Try “Trace checkout from the UI to the API and cite each confirmed link.”

Dada checks what already works before editing. Ask “Which temporary fixes still lack a condition for revisiting them?” to load the [review guide](standalone/dada/references/review.md). The standalone skill needs no extra plugin.

## What first run can do

- Check the Git root and branch. Detect a matching Local Code Search project and verify a known SugarBot Pilot executable.
- On request, install missing Windows tools from approved packages or authorized GitHub releases. Register only the approved worktree. Keep existing index restrictions.
- Test a scoped search and a synthetic model question separately. Work with ordinary project tools when optional services are unavailable and the scope permits.

The public ZIP contains one skill, an optional Python helper and documentation. It does not contain private software, a model, login details or a server. No extra permissions are granted.

<a id="skills"></a>
## Already using the plugin?

The [multi-skill plugin](PLUGIN.md) keeps its own version, commands and hooks. Its `install.sh` installs the plugin suite. Skip that script for the single skill. Existing installations stay in place.

[Workflow](standalone/dada/SKILL.md) · [Local tools](standalone/dada/references/local.md) · [Wiki](https://github.com/79garage/dada/wiki) · [Changelog](CHANGELOG.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [Credits](NOTICE) · [License](LICENSE)

Created by **Tapakorn Chuabanlue** · [Hi-Tech Updates](https://www.facebook.com/hi.tech.updates/) · [YouTube](https://www.youtube.com/@tapakornchuabanlue)
