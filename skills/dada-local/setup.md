# dada local setup (read by dada-setup only)

Run `python3 scripts/detect.py` from this folder (read-only, checks this machine only). None found: say dada works as before and save nothing. Found: ask once which model writes code (recommend the largest coder model listed), then save `local: on`, `local.url`, `local.api` (from the result), `local.coder`, and keep `local.context: 70k` unless the user sets it. Ollama sizes context by VRAM (4k under 24 GiB); dada sends `num_ctx` per call, so warn when the model or memory may not hold 70k. `local: off` turns it off.
