#!/usr/bin/env python3
"""Find local model servers on this machine and list their models. Read-only.

Checks Ollama (127.0.0.1:11434) and OpenAI-compatible servers such as LM Studio (127.0.0.1:1234),
plus --url if given. Prints JSON. Sends no code, no prompts, no keys.
Usage: python3 detect.py [--url http://127.0.0.1:8080] [--timeout 2]
"""

import argparse
import json
import sys
import urllib.error
import urllib.request

CANDIDATES = [("ollama", "http://127.0.0.1:11434"), ("openai", "http://127.0.0.1:1234")]


def get(url, timeout):
    try:
        with urllib.request.urlopen(url, timeout=timeout) as r:
            return json.loads(r.read().decode("utf-8"))
    except (urllib.error.URLError, OSError, ValueError):
        return None


def models(api, base, timeout):
    base = base.rstrip("/")
    if api == "ollama":
        data = get(base + "/api/tags", timeout)
        if isinstance(data, dict):
            return [m.get("name") for m in data.get("models", []) if isinstance(m, dict) and m.get("name")]
        return None
    data = get((base if base.endswith("/v1") else base + "/v1") + "/models", timeout)
    if isinstance(data, dict):
        return [m.get("id") for m in data.get("data", []) if isinstance(m, dict) and m.get("id")]
    return None


def detect(extra=None, timeout=2.0):
    found = []
    candidates = list(CANDIDATES)
    if extra:
        candidates.insert(0, ("ollama" if ":11434" in extra else "openai", extra))
    seen = set()
    for api, url in candidates:
        if url in seen:
            continue
        seen.add(url)
        names = models(api, url, timeout)
        if names is None and api == "ollama" and url == extra:
            api, names = "openai", models("openai", url, timeout)
        if names is not None:
            found.append({"api": api, "url": url, "models": names})
    return found


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--url")
    ap.add_argument("--timeout", type=float, default=2.0)
    args = ap.parse_args(argv)
    found = detect(args.url, args.timeout)
    print(json.dumps({"servers": found, "note": "none found: dada works as before without local AI"
                      if not found else "pick one model for local.coder"}, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
