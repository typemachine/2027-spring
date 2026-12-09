#!/usr/bin/env python3
"""Fail if any retired wording shows up in the page, its data or the weekly skill.

Run it from the repo root: python3 tools/check_wording.py
The banned list lives in tools/wording.json.
"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
FILES = ["index.html", "data/course.json", "data/links.json", ".claude/skills/class-week/SKILL.md", "README.md"]


def main():
    rules = json.loads((ROOT / "tools/wording.json").read_text())["banned"]
    found = 0
    for name in FILES:
        path = ROOT / name
        if not path.exists():
            continue
        for n, line in enumerate(path.read_text().splitlines(), 1):
            for rule in rules:
                for m in re.finditer(rule["pattern"], line, re.I):
                    found += 1
                    print(f"{name}:{n}: \"{m.group(0)}\" -> use {rule['use']}")
    if found:
        print(f"\n{found} retired term(s) found. Fix them, or update tools/wording.json if a rule is wrong.")
        sys.exit(1)
    print("Wording check passed.")


if __name__ == "__main__":
    main()
