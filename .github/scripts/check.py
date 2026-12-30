#!/usr/bin/env python3
"""Check the commits that arrived on main against the rules in AGENTS.md.

  check.py OLD NEW      prints one line per problem
"""
import os, re, subprocess, sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / ".claude/skills/reminders/scripts"))
import remind

TEMPLATE = "agusbegue/second-brain-template"
DIRECT = ("user/raw/", "user/state/now.md")
APPROVED = re.compile(r"me:|Merge pull request #|.*\(#\d+\)$")   # the owner's own edit, or a merged pull request


def git(*args):
    return subprocess.run(["git", "-c", "core.quotepath=off", *args], check=True,
                          capture_output=True, text=True).stdout


def changes(old, new, *paths):
    for line in git("diff", "--no-renames", "--name-status", old, new, "--", *paths).splitlines():
        yield line.split("\t", 1)


old, new = sys.argv[1:]
problems = [f"{path} was changed or deleted. Nothing in user/raw/ ever is"
            for kind, path in changes(old, new, "user/raw/") if kind != "A" and path != "user/raw/.gitkeep"]

for sha in git("rev-list", "--reverse", "--first-parent", f"{old}..{new}").split():
    if not APPROVED.match(git("log", "-1", "--format=%s", sha).strip()):
        problems += [f"{path} went straight to main in {sha[:7]}. It needs a pull request"
                     for _, path in changes(f"{sha}^", sha) if path.startswith("user/") and not path.startswith(DIRECT)]

# Outside user/, every file must be a version that exists in the template.
if os.environ.get("GITHUB_REPOSITORY", "").lower() != TEMPLATE:
    git("fetch", "--quiet", f"https://github.com/{TEMPLATE}.git", "main")
    known = {line.split()[0] for line in git("rev-list", "--objects", "FETCH_HEAD").splitlines()}
    current = set(git("ls-tree", "-r", "--name-only", "FETCH_HEAD").splitlines())
    for kind, path in changes(old, new):
        if path.startswith("user/"):
            continue
        if path in current if kind == "D" else git("rev-parse", f"{new}:{path}").strip() not in known:
            problems.append(f"{path} is not from the template. Only user/ changes here; run Update from template to restore it")

problems += remind.read(git("show", f"{new}:user/state/now.md"))[2]
print("\n".join(f"- {p}" for p in problems))
sys.exit(bool(problems))
