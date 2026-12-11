#!/usr/bin/env python3
"""Generate LEADERBOARD.md from the merged contents of submissions/."""
import re
from pathlib import Path

SOLUTION_EXT = {".cpp", ".java", ".c", ".py"}
REQUIRED_SOLUTIONS = 5
WEEK_RE = re.compile(r"^week-(\d{2})$")
ROOT = Path(__file__).resolve().parent.parent


def completed_weeks(user_dir: Path) -> tuple:
    done, total = [], 0
    for w in sorted(user_dir.iterdir()):
        m = WEEK_RE.match(w.name)
        if not (w.is_dir() and m) or m.group(1) == "00":
            continue
        sols = [p for p in w.iterdir() if p.suffix in SOLUTION_EXT]
        total += len(sols)
        if len(sols) >= REQUIRED_SOLUTIONS and (w / "notes.md").exists():
            done.append(int(m.group(1)))
    return done, total


def best_streak(weeks: list) -> int:
    best = run = 0
    prev = None
    for w in sorted(weeks):
        run = run + 1 if prev is not None and w == prev + 1 else 1
        best = max(best, run)
        prev = w
    return best


def main() -> None:
    rows = []
    sub = ROOT / "submissions"
    for u in sorted(sub.iterdir()) if sub.exists() else []:
        if not u.is_dir() or u.name.startswith("_"):
            continue
        weeks, total = completed_weeks(u)
        rows.append((u.name, len(weeks), total, best_streak(weeks)))

    rows.sort(key=lambda r: (-r[1], -r[2], -r[3], r[0].lower()))

    lines = [
        "# Leaderboard",
        "",
        "_Auto-generated after each merged PR. A week counts when it has "
        f"{REQUIRED_SOLUTIONS}+ solutions and a `notes.md`._",
        "",
    ]
    if not rows:
        lines.append("Nothing here yet. Be the first!")
    else:
        lines += [
            "| Rank | Member | Weeks completed | Solutions | Best streak |",
            "|---|---|---|---|---|",
        ]
        medals = {1: "🥇", 2: "🥈", 3: "🥉"}
        for i, (name, wk, sol, st) in enumerate(rows, 1):
            lines.append(
                f"| {medals.get(i, i)} | [@{name}](https://github.com/{name}) | {wk} | {sol} | {st} |"
            )
    (ROOT / "LEADERBOARD.md").write_text("\n".join(lines) + "\n")
    print(f"Leaderboard updated for {len(rows)} member(s).")


if __name__ == "__main__":
    main()
