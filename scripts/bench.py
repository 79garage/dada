#!/usr/bin/env python3
"""Estimate the context tokens dada adds per session and per task size.

Usage:
  python3 scripts/bench.py              # this working tree
  python3 scripts/bench.py 5e2ff49 .    # git ref (5e2ff49 = v1.2.1) vs working tree, for before/after

Method: tokens ~= bytes / 4 (English text). It counts what dada puts into the
model's context: skill descriptions listed every session, the startup hook's
output, and the files the router tells the agent to read for an S, M, or L
task. Baseline (no dada) is 0 for all of these. It does not count the model's
own replies, questions, or check output; see "What this cannot measure" in
the README.
"""
import os, re, subprocess, sys, tempfile, shutil

ROUTE = ["dada-feature", "dada-refactor", "dada-debug", "dada-perf", "dada-test"]


def tree(ref):
    if not ref or ref == ".":
        return os.path.dirname(os.path.dirname(os.path.abspath(__file__))), None
    tmp = tempfile.mkdtemp(prefix="dada-bench-")
    data = subprocess.run(["git", "archive", ref], check=True, capture_output=True).stdout
    subprocess.run(["tar", "-x", "-C", tmp], input=data, check=True)
    return tmp, tmp


def tok(n):
    return (n + 3) // 4


def size(root, rel):
    p = os.path.join(root, rel)
    return os.path.getsize(p) if os.path.exists(p) else 0


def front(root, skill):
    text = open(os.path.join(root, "skills", skill, "SKILL.md"), encoding="utf-8").read()
    fm = text.split("---", 2)[1]
    desc = re.search(r"^description: (.*)$", fm, re.M).group(1)
    hidden = re.search(r"^disable-model-invocation: *true", fm, re.M) is not None
    return desc, hidden


def hook(root, with_config):
    home = tempfile.mkdtemp(prefix="dada-home-")
    try:
        if with_config:
            os.makedirs(os.path.join(home, ".dada"))
            shutil.copy(os.path.join(root, "config.example.md"), os.path.join(home, ".dada", "config.md"))
        env = dict(os.environ, HOME=home, CLAUDE_PROJECT_DIR=home)
        out = subprocess.run(["sh", os.path.join(root, "hooks", "session-start.sh")],
                             capture_output=True, env=env).stdout
        return len(out)
    finally:
        shutil.rmtree(home)


def measure(root):
    skills = sorted(os.listdir(os.path.join(root, "skills")))
    listed = 0
    for s in skills:
        desc, hidden = front(root, s)
        if not hidden:
            listed += len(s) + len(desc) + 6  # "- name: description\n"
    lean = os.path.exists(os.path.join(root, "skills", "dada-go", "budget.md"))
    go = size(root, "skills/dada-go/SKILL.md")
    cfg = size(root, "config.example.md")
    route = sum(size(root, f"skills/{s}/SKILL.md") for s in ROUTE) // len(ROUTE)
    plan = size(root, "skills/dada-plan/SKILL.md") + size(root, "skills/dada-review/SKILL.md")
    budget = size(root, "skills/dada-go/budget.md")
    if lean:  # 1.3+: S reads nothing extra, config only for L budgets
        s_load, m_load, l_load = go, go + route, go + route + plan + budget + cfg
        first = 0
    else:  # 1.2: router reads config every task; first run also loads dada-setup
        s_load, m_load, l_load = go + cfg, go + cfg + route, go + cfg + route + plan
        first = size(root, "skills/dada-setup/SKILL.md") + cfg
    return {
        "skills listed every session": listed,
        "hook output (configured)": hook(root, True),
        "hook output (first run)": hook(root, False),
        "S task: files read": s_load,
        "M task: files read": m_load,
        "L task: files read": l_load,
        "first run extra (setup)": first,
    }


def main():
    refs = sys.argv[1:] or [None]
    results, cleanup = [], []
    for ref in refs:
        root, tmp = tree(ref)
        if tmp:
            cleanup.append(tmp)
        results.append(((ref if ref not in (None, ".") else "working tree"), measure(root)))
    try:
        keys = list(results[0][1])
        head = "| metric (est. tokens) | " + " | ".join(r for r, _ in results) + " |"
        print(head)
        print("|" + " --- |" * (len(results) + 1))
        for k in keys:
            print(f"| {k} | " + " | ".join(str(tok(m[k])) for _, m in results) + " |")
        row = [str(tok(m["skills listed every session"] + m["hook output (configured)"])) for _, m in results]
        print("| **S task, router not triggered** | " + " | ".join(row) + " |")
        for size_key in ("S", "M", "L"):
            row = []
            for _, m in results:
                fixed = m["skills listed every session"] + m["hook output (configured)"]
                row.append(str(tok(fixed + m[f"{size_key} task: files read"])))
            print(f"| **{size_key} task total (router loaded)** | " + " | ".join(row) + " |")
    finally:
        for t in cleanup:
            shutil.rmtree(t)


if __name__ == "__main__":
    main()
