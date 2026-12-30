#!/usr/bin/env python3
"""Check the commits that arrived on main against the rules in AGENTS.md.

  check.py OLD NEW      prints one line per problem
"""
import re, subprocess, sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / ".claude/skills/reminders/scripts"))
import remind

DIRECT = ("raw/", "state/now.md")
APPROVED = re.compile(r"me:|Merge pull request #|.*\(#\d+\)$")   # the owner's own edit, or a merged pull request


def git(*args):
    return subprocess.run(["git", "-c", "core.quotepath=off", *args], check=True,
                          capture_output=True, text=True).stdout


def changes(old, new, *paths):
    for line in git("diff", "--no-renames", "--name-status", old, new, "--", *paths).splitlines():
        yield line.split("\t", 1)


old, new = sys.argv[1:]
problems = [f"{path} was changed or deleted. Nothing in raw/ ever is"
            for kind, path in changes(old, new, "raw/") if kind != "A" and path != "raw/.gitkeep"]

for sha in git("rev-list", "--reverse", "--first-parent", f"{old}..{new}").split():
    if not APPROVED.match(git("log", "-1", "--format=%s", sha).strip()):
        problems += [f"{path} went straight to main in {sha[:7]}. It needs a pull request"
                     for _, path in changes(f"{sha}^", sha) if not path.startswith(DIRECT)]

problems += remind.read(git("show", f"{new}:state/now.md"))[2]
print("\n".join(f"- {p}" for p in problems))
sys.exit(bool(problems))
