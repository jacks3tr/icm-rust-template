#!/usr/bin/env python3
"""Stamp a new task Record Library folder from _icm/_templates/task/ (ICM Invariant 10).

Usage:
    python -I _icm/_tools/new_task.py <slug> [--track M|L] [--title "Human Title"]

Standard library only. Cross-platform.
"""
import datetime as dt
import re
import subprocess
import sys
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass


def current_branch(root: Path) -> str:
    try:
        out = subprocess.check_output(
            ["git", "rev-parse", "--abbrev-ref", "HEAD"],
            cwd=root,
            stderr=subprocess.DEVNULL,
            text=True,
            encoding="utf-8",
            errors="replace",
        ).strip()
        return out or "feat/unnamed"
    except Exception:
        return "feat/unnamed"


def main():
    args = sys.argv[1:]
    if not args or args[0] in ("-h", "--help"):
        sys.exit(__doc__)

    slug_raw = args.pop(0)
    slug = re.sub(r"[^a-z0-9-]+", "-", slug_raw.lower()).strip("-")
    if not slug:
        sys.exit("Error: slug must contain alphanumeric characters.")

    track = "M"
    title = slug.replace("-", " ").title()
    while args:
        flag = args.pop(0)
        if flag == "--track" and args:
            track = args.pop(0).upper()
        elif flag == "--title" and args:
            title = args.pop(0)
        else:
            sys.exit(f"Unknown argument: {flag}\n{__doc__}")

    if track not in ("S", "M", "L"):
        sys.exit("Error: --track must be S, M, or L.")

    root = Path(__file__).resolve().parents[2]
    if track == "S":
        print("Track S (Quick Fix): no work/ folder required. Proceed straight to _icm/stages/03_build/CONTEXT.md.")
        return

    now = dt.datetime.now(dt.timezone.utc)
    task_id = f"{now.strftime('%Y%m%d')}-{slug}"
    dest = root / "work" / task_id
    if dest.exists():
        sys.exit(f"Error: {dest.relative_to(root).as_posix()} already exists.")

    tmpl_dir = root / "_icm" / "_templates" / "task"
    dest.mkdir(parents=True, exist_ok=False)

    branch = current_branch(root)
    replacements = {
        "{task_id}": task_id,
        "{title}": title,
        "{track}": track,
        "{branch}": branch,
        "{created_at}": now.strftime("%Y-%m-%dT%H:%M:%SZ"),
    }

    for src in sorted(tmpl_dir.glob("*.md")):
        if track == "M" and src.name == "02-plan.md":
            continue  # Track M skips 02_design
        content = src.read_text(encoding="utf-8")
        for k, v in replacements.items():
            content = content.replace(k, v)
        (dest / src.name).write_text(content, encoding="utf-8", newline="\n")

    print(f"Created {dest.relative_to(root).as_posix()} (Track {track}, branch={branch})")
    print(f"Next: open _icm/stages/01_scope/CONTEXT.md and fill {dest.relative_to(root).as_posix()}/01-spec.md")


if __name__ == "__main__":
    main()
