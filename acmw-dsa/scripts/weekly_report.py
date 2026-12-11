#!/usr/bin/env python3
"""Print a markdown report of who completed a given week.

Usage: python scripts/weekly_report.py 1
"""
import re
import sys
from pathlib import Path

SOLUTION_EXT = {".cpp", ".java", ".c", ".py"}
REQUIRED_SOLUTIONS = 5
ROOT = Path(__file__).resolve().parent.parent


def roster() -> list:
    names = {}
    f = ROOT / "members.txt"
    if f.exists():
        for line in f.read_text().splitlines():
            line = line.split("#")[0].strip()
            if line:
                names[line.lower()] = line
    sub = ROOT / "submissions"
    if sub.exists():
        for d in sub.iterdir():
            if d.is_dir() and not d.name.startswith("_"):
                names[d.name.lower()] = d.name
    return sorted(names.values(), key=str.lower)


def main() -> int:
    if len(sys.argv) != 2 or not re.fullmatch(r"\d{1,2}", sys.argv[1]):
        print("Usage: weekly_report.py <week number>")
        return 1
    week = f"week-{int(sys.argv[1]):02d}"

    complete, partial, missing = [], [], []
    for user in roster():
        wdir = ROOT / "submissions" / user / week
        if not wdir.is_dir():
            missing.append(user)
            continue
        n = len([p for p in wdir.iterdir() if p.suffix in SOLUTION_EXT])
        notes = (wdir / "notes.md").exists()
        if n >= REQUIRED_SOLUTIONS and notes:
            complete.append(user)
        else:
            partial.append(f"{user} ({n} solutions, notes: {'yes' if notes else 'no'})")

    total = len(complete) + len(partial) + len(missing)
    print(f"# Report for {week}\n")
    print(f"**{len(complete)} of {total}** members completed. "
          f"{len(partial)} partial, {len(missing)} not submitted.\n")
    print("_Only merged PRs are counted. Merge open PRs first._\n")
    for title, items in (("✅ Completed", complete), ("🟡 Partial", partial), ("❌ Not submitted", missing)):
        print(f"## {title} ({len(items)})")
        for i in items:
            print(f"- {i}")
        print()
    return 0


if __name__ == "__main__":
    sys.exit(main())
