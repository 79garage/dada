#!/usr/bin/env python3
"""Show which model each dada tier resolves to, read-only.

Prints model names only. Never prints API keys, tokens or other settings.
Usage: python3 which_models.py [--host claude|codex|chatgpt|openbot|cursor|other] [--project DIR]
Tier presets per host come from ../../dada-go/models.md (edit there when names change).
"""

import argparse
import json
import os
import re
import sys
from pathlib import Path

TIERS = ("small", "medium", "large", "max")
HOSTS = ("claude", "codex", "chatgpt", "openbot", "cursor", "other")
VENDOR = {"claude": "anthropic", "codex": "openai", "chatgpt": "openai"}
MODELS_MD = Path(__file__).resolve().parents[2] / "dada-go" / "models.md"


def read_text(path):
    try:
        return Path(path).read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        return None


def read_json(path):
    text = read_text(path)
    if text is None:
        return None
    try:
        data = json.loads(text)
    except ValueError:
        return None
    return data if isinstance(data, dict) else None


def clean(value):
    """Keep a model name printable and short; drop anything that is not a plain name."""
    if not isinstance(value, str):
        return None
    value = value.strip().strip('"').strip("'")
    if not value or len(value) > 120 or not re.fullmatch(r"[\w.:/@\[\]+-]+", value):
        return None
    return value


def dada_config(project, home):
    """Return (path, {key: value}) of the first dada config that exists."""
    for path in (Path(project) / ".dada/config.md", Path(home) / ".dada/config.md"):
        text = read_text(path)
        if text is None:
            continue
        keys = {}
        for line in text.splitlines():
            m = re.match(r"^\s*((?:[a-z]+\.)?(?:small|medium|large|max))\s*:\s*([^\s#]+)", line)
            if m and clean(m.group(2)):
                keys[m.group(1)] = clean(m.group(2))
        return str(path), keys
    return None, {}


def claude_session(project, home):
    model = clean(os.environ.get("ANTHROPIC_MODEL"))
    if model:
        return model, "ANTHROPIC_MODEL"
    for path in (Path(project) / ".claude/settings.local.json", Path(project) / ".claude/settings.json",
                 Path(home) / ".claude/settings.json"):
        data = read_json(path)
        if data and clean(data.get("model")):
            return clean(data["model"]), str(path)
    return None, None


def codex_session(home):
    path = Path(os.environ.get("CODEX_HOME") or Path(home) / ".codex") / "config.toml"
    text = read_text(path)
    if text is None:
        return None, None
    for line in text.splitlines():
        if line.strip().startswith("["):
            break  # only the top-level model, not profiles
        m = re.match(r'^\s*model\s*=\s*"([^"]+)"', line)
        if m and clean(m.group(1)):
            return clean(m.group(1)), str(path)
    return None, None


def openbot_session(home):
    path = Path(home) / ".openbot/config.json"
    data = read_json(path)
    if not data:
        return None, None, []
    defaults = (data.get("agents") or {}).get("defaults") or {}
    presets = data.get("modelPresets") or {}
    names = []
    if isinstance(presets, dict):
        for name, preset in presets.items():
            if isinstance(preset, dict) and clean(name):
                names.append("%s = %s" % (clean(name), clean(preset.get("model")) or "?"))
    active = clean(defaults.get("modelPreset"))
    if active and isinstance(presets, dict) and isinstance(presets.get(active), dict):
        model = clean(presets[active].get("model"))
        return ("%s (preset %s)" % (model, active) if model else "preset " + active), str(path), names
    model = clean(defaults.get("model"))
    return model, (str(path) if model else None), names


def guess_host(project, home):
    if os.environ.get("CLAUDECODE") or os.environ.get("CLAUDE_PROJECT_DIR"):
        return "claude"
    if any(k.startswith("CODEX_") for k in os.environ):
        return "codex"
    if (Path(home) / ".openbot/config.json").exists():
        return "openbot"
    return "other"


def load_presets(path=MODELS_MD):
    """Host -> {tier: model} from the 'Host presets' table in dada-go/models.md."""
    presets = {}
    text = read_text(path) or ""
    for line in text.splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) >= 5 and cells[0] in HOSTS:
            presets[cells[0]] = {t: clean(v) for t, v in zip(TIERS, cells[1:5]) if v != "-" and clean(v)}
    return presets


def foreign(host, name, presets):
    """True when name belongs to another vendor's preset or naming and would be rejected here."""
    for other, tiers in presets.items():
        if other != host and name in tiers.values() and VENDOR.get(other) != VENDOR.get(host, host):
            return True
    vendor = VENDOR.get(host)
    if vendor == "openai" and name.startswith("claude"):
        return True
    if vendor == "anthropic" and name.startswith(("gpt-", "o1", "o3", "o4")):
        return True
    return False


def resolve(host, keys, presets=None):
    """Tier -> (model, where). Host key > plain key (if not another vendor's) > host preset > session model."""
    presets = load_presets() if presets is None else presets
    out = {}
    for tier in TIERS:
        name, where = None, "not set"
        if keys.get(host + "." + tier):
            name, where = keys[host + "." + tier], "config %s.%s" % (host, tier)
        elif keys.get(tier) and not foreign(host, keys[tier], presets):
            name, where = keys[tier], "config " + tier
        else:
            skipped = keys.get(tier)
            if presets.get(host, {}).get(tier):
                name, where = presets[host][tier], "%s preset" % host
            if skipped:
                where += "; config %s: %s is another vendor's name, set %s.%s" % (tier, skipped, host, tier)
        out[tier] = (name, where)
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--host", choices=HOSTS)
    ap.add_argument("--project", default=os.environ.get("CLAUDE_PROJECT_DIR") or os.getcwd())
    args = ap.parse_args(argv)
    home = os.environ.get("HOME") or os.path.expanduser("~")
    host = args.host or guess_host(args.project, home)

    path, keys = dada_config(args.project, home)
    print("host: %s%s" % (host, "" if args.host else " (guessed; pass --host to set)"))
    print("dada config: %s" % (path or "none, defaults"))

    if host == "claude":
        model, src = claude_session(args.project, home)
    elif host == "codex":
        model, src = codex_session(home)
    elif host == "openbot":
        model, src, presets = openbot_session(home)
        if presets:
            print("openbot presets: " + "; ".join(presets))
    else:
        model, src = None, None
    if host in ("chatgpt", "cursor"):
        print("note: %s picks the model in its own picker; dada cannot switch it" % host)
    print("session model: %s" % ("%s (from %s)" % (model, src) if model else
                                 "not found in config; the agent's own picker or status command shows it"))

    print("presets: %s (checked date in that file; names change often)" % MODELS_MD.name)
    for tier, (name, where) in resolve(host, keys).items():
        print("%-6s -> %s  [%s]" % (tier, name or "session model", where))
    return 0


if __name__ == "__main__":
    sys.exit(main())
