# dada config
# Example of a full config. /dada-setup can save just the choices you change.
# Delete a setting to use the default for your profile.
# Location: ~/.dada/config.md (all projects) or <project>/.dada/config.md (wins for that project).
# profile: balanced

## Model tiers (names your agent accepts)
# Plain keys apply on every host, except a name from another vendor (a Claude name on Codex is skipped).
# Unset tiers use the host preset in skills/dada-go/models.md (Claude Code and Codex; checked date there), else the session model.
small: haiku
medium: sonnet
large: opus
max: fable           # optional top tier, used only when asked or when large fails
# Other hosts: prefix the host. A host key beats the plain key on that host.
# Claude names are never sent to another host; unset tiers use the session model.
# openbot.small: fast        # an OpenBot preset name from ~/.openbot/config.json modelPresets
# openbot.large: smart
# codex.large: gpt-6.2-astra  # Codex preset already: small gpt-6-luna, medium gpt-6.2-sol, large gpt-6.2-astra
# See what each tier resolves to: python3 <dada>/skills/dada-setup/scripts/which_models.py --host openbot

## Task routing
# task         | tier   | budget | why
quick-fix      | small  | 20k    | 1-2 files, clear change; a cheap model is enough
question       | small  | 20k    | read and explain, no code change
test           | medium | 60k    | needs to understand behavior, not design
feature-M      | medium | 80k    | normal coding in one module
refactor       | medium | 80k    | careful but mechanical once the target is named
feature-L      | large  | 250k   | cross-module design and edge cases
plan           | large  | 40k    | design choices are where mistakes cost most
debug          | large  | 150k   | hard reasoning over evidence
perf           | large  | 150k   | measuring and explaining numbers
review         | large  | 60k    | use a different model from the author when possible
handoff        | small  | 10k    | summarise only
search/summary | small  | -      | subagent work: grep, read, condense

## Limits per size
S: 5 files read in full, 0 subagents, 2 fix attempts
M: 15 files, 0 subagents, 3 fix attempts
L: 40 files, 3 subagents, 5 fix attempts

## Team (optional; leave unset for solo use, read by dada-orchestrate)
# team: on
# team_roles: backend = <agent or person>, frontend = <...>, review = <...>
# board_fields: status, assignee      # fields dada may update, only after verified evidence
# environments: uat, prod             # never touched beyond what a brief authorizes

## Local AI (optional; off unless set, written by dada setup)
# local: on
# local.url: http://127.0.0.1:11434   # Ollama; LM Studio: http://127.0.0.1:1234
# local.api: ollama                   # ollama or openai (any OpenAI-compatible server); guessed from the port
# local.coder: <model name the server lists>
# local.context: 32k                  # max context per ticket; sent to Ollama as num_ctx
# local.timeout: 600s                 # per model call
# local.stall: 90s                    # stop a streamed reply when no data arrives for this long
# local.endpoints:                    # extra servers for parallel tickets, comma-separated, same API type
# local.allow_remote: off             # on = allow a server on another machine (code leaves this one)
# privacy: normal                     # local-only = never hand a failed ticket to the cloud session

## Preferences
questions_per_round: 3
focus_mode: off          # on = short, result-first replies (toggle with /dada-focus)
reply_language: same as user
