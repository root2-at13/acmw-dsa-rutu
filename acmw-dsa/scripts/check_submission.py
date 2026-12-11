#!/usr/bin/env python3
"""PR check: contributors may only add files inside submissions/<their-username>/,
and each week folder they touch must be complete.

Usage: python scripts/check_submission.py --author <login> --base origin/main
"""
import argparse
import re
import subprocess
import sys
from pathlib import Path

SOLUTION_EXT = {".cpp", ".java", ".c", ".py"}
REQUIRED_SOLUTIONS = 5
WEEK_RE = re.compile(r"^week-\d{2}$")


def maintainers(root: Path) -> set:
    f = root / "MAINTAINERS"
    if not f.exists():
        return set()
    names = set()
    for line in f.read_text().splitlines():
        line = line.split("#")[0].strip()
        if line:
            names.add(line.lower())
    return names


def changed_files(base: str) -> list:
    out = subprocess.run(
        ["git", "diff", "--name-only", base, "HEAD"],
        capture_output=True, text=True, check=True,
    ).stdout
    return [l.strip() for l in out.splitlines() if l.strip()]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--author", required=True)
    ap.add_argument("--base", default="origin/main")
    ap.add_argument("--root", default=".")
    args = ap.parse_args()

    root = Path(args.root)
    author = args.author.lower()

    if author in maintainers(root):
        print(f"{args.author} is a maintainer: check skipped.")
        return 0

    files = changed_files(args.base)
    if not files:
        print("No changed files.")
        return 0

    errors = []
    weeks_touched = set()

    for f in files:
        parts = Path(f).parts
        if len(parts) < 4 or parts[0] != "submissions" or parts[1].lower() != author:
            errors.append(f"`{f}` is outside `submissions/{args.author}/...`")
            continue
        if not WEEK_RE.match(parts[2]):
            errors.append(f"`{f}`: week folder must be named like `week-01`")
            continue
        weeks_touched.add(parts[1:3])

    for user_dir, week in sorted(weeks_touched):
        wdir = root / "submissions" / user_dir / week
        if not wdir.exists():  # files were deleted in this PR
            continue
        if week == "week-00":
            if not (wdir / "hello.md").exists():
                errors.append(f"{wdir}: week-00 needs `hello.md`")
            continue
        sols = [p for p in wdir.iterdir() if p.suffix in SOLUTION_EXT]
        if len(sols) < REQUIRED_SOLUTIONS:
            errors.append(
                f"{wdir}: found {len(sols)} solution file(s), need {REQUIRED_SOLUTIONS} "
                f"(if you only finished some, mention it in the PR and ask a mentor)"
            )
        if not (wdir / "notes.md").exists():
            errors.append(f"{wdir}: missing `notes.md`")

    if errors:
        print("PR check failed:\n")
        for e in errors:
            print(f"  - {e}")
        print("\nSee CONTRIBUTING.md for the expected layout.")
        return 1

    print("PR check passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
