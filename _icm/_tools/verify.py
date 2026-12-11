#!/usr/bin/env python3
"""Deterministic mechanical verification gate (links, budgets, diff-guard, work-clean, Rust cargo).

Usage:
    python -I _icm/_tools/verify.py [--task work/<id>] [--base <git-ref>] [--allow-shelf-edit] [--require-clean-work]

When --task is provided, writes <task>/03-verify.check.md with first line `pass` or `fail: <why>`
per ICM Invariant 6. Standard library only. Cross-platform.
"""
import datetime as dt
import fnmatch
import json
import re
import shlex
import subprocess
import sys
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass


def run_step(cmd, cwd: Path):
    proc = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    ok = proc.returncode == 0
    output = ((proc.stdout or "") + (proc.stderr or "")).strip()
    return ok, output


def ref_exists(root: Path, ref: str) -> bool:
    ok, _ = run_step(["git", "rev-parse", "--verify", "--quiet", ref], root)
    return ok


def current_branch(root: Path) -> str:
    ok, out = run_step(["git", "rev-parse", "--abbrev-ref", "HEAD"], root)
    return out.strip() if ok else ""


def changed_git_files(root: Path, base_ref: str | None):
    """Return paths changed on this branch (vs base_ref/main) plus staged, unstaged, and untracked files."""
    if not (root / ".git").exists():
        return []
    files = set()

    # Branch commit diff (critical in CI and after local commits on feature branches)
    effective_base = base_ref
    if not effective_base:
        branch = current_branch(root)
        if branch and branch not in ("main", "master", "HEAD"):
            for cand in ("origin/main", "main", "origin/master", "master"):
                if ref_exists(root, cand):
                    effective_base = cand
                    break

    if effective_base and ref_exists(root, effective_base):
        ok, out = run_step(["git", "diff", "--name-only", f"{effective_base}...HEAD"], root)
        if ok and out:
            files.update(line.strip().replace("\\", "/") for line in out.splitlines() if line.strip())

    # Working tree + staged + untracked
    for git_cmd in (
        ["git", "diff", "--name-only"],
        ["git", "diff", "--cached", "--name-only"],
        ["git", "ls-files", "--others", "--exclude-standard"],
    ):
        ok, out = run_step(git_cmd, root)
        if ok and out:
            files.update(line.strip().replace("\\", "/") for line in out.splitlines() if line.strip())
    return sorted(files)


def matches_any(path_str: str, globs) -> bool:
    for pattern in globs:
        if fnmatch.fnmatch(path_str, pattern) or fnmatch.fnmatch(Path(path_str).name, pattern):
            return True
    return False


def active_work_dirs(root: Path):
    work_dir = root / "work"
    if not work_dir.is_dir():
        return []
    return sorted(d for d in work_dir.iterdir() if d.is_dir() and not d.name.startswith("."))


def read_task_track(task_path: Path | None, root: Path) -> str:
    """Read track S/M/L from explicit --task or auto-detect from branch-scoped work/*/CONTEXT.md."""
    candidates = []
    if task_path:
        candidates.append(task_path)
    else:
        candidates.extend(active_work_dirs(root))

    tracks = set()
    for d in candidates:
        ctx = d / "CONTEXT.md"
        if ctx.is_file():
            m = re.search(r'^track:\s*"?([SML])"?', ctx.read_text(encoding="utf-8-sig", errors="replace"), re.M)
            if m:
                tracks.add(m.group(1))
    if "L" in tracks:
        return "L"
    if "M" in tracks:
        return "M"
    return "S"


def main():
    args = sys.argv[1:]
    task_arg = None
    base_ref = None
    allow_shelf_edit = False
    require_clean_work = False

    while args:
        flag = args.pop(0)
        if flag == "--task" and args:
            task_arg = args.pop(0)
        elif flag == "--base" and args:
            base_ref = args.pop(0)
        elif flag == "--allow-shelf-edit":
            allow_shelf_edit = True
        elif flag == "--require-clean-work":
            require_clean_work = True
        elif flag in ("-h", "--help"):
            sys.exit(__doc__)
        else:
            sys.exit(f"Unknown argument: {flag}\n{__doc__}")

    root = Path(__file__).resolve().parents[2]
    gates = json.loads((root / "_icm" / "_meta" / "gates.json").read_text(encoding="utf-8"))

    task_path = None
    if task_arg:
        task_path = Path(task_arg) if Path(task_arg).is_dir() else root / task_arg
        if not task_path.is_dir():
            sys.exit(f"Error: task folder not found: {task_arg}")

    results = []
    failures = []

    # 1. Link integrity check
    ok, out = run_step([sys.executable, "-I", str(root / "_icm" / "_tools" / "links.py")], root)
    results.append(("links.py", ok, out))
    if not ok:
        failures.append("broken markdown links or stage inputs (links.py)")

    # 2. Token budget & OKF freshness check
    budget_cmd = [sys.executable, "-I", str(root / "_icm" / "_tools" / "budget.py")]
    if task_path:
        budget_cmd += ["--task", str(task_path)]
    ok, out = run_step(budget_cmd, root)
    results.append(("budget.py", ok, out))
    if not ok:
        failures.append("token budget or OKF frontmatter check failed (budget.py)")

    # 3. Branch-scoped work/ hygiene check (enforced on main & release)
    if require_clean_work:
        lingering = [d.relative_to(root).as_posix() for d in active_work_dirs(root)]
        if lingering:
            msg = "unpruned work/ task folder(s) on main: " + ", ".join(lingering)
            results.append(("work-clean", False, msg))
            failures.append(msg)
        else:
            results.append(("work-clean", True, "work/ is clean (no unpruned task folders)"))

    # 4. Deterministic diff-guard check (replaces prompt-only permissions.yaml)
    diff_guard = gates.get("diff_guard", {})
    changed = changed_git_files(root, base_ref)
    guard_errors = []
    task_track = read_task_track(task_path, root)
    for rel in changed:
        if matches_any(rel, diff_guard.get("forbidden_path_globs", [])):
            guard_errors.append(f"forbidden path modified: {rel}")
        if not allow_shelf_edit and matches_any(rel, diff_guard.get("protected_shelf_globs", [])):
            guard_errors.append(
                f"protected shelf/gate modified without --allow-shelf-edit: {rel}"
            )
        if task_track in ("S", "M") and matches_any(rel, diff_guard.get("require_track_l_globs", [])):
            guard_errors.append(f"Track {task_track} touched Track-L-only path: {rel}")

    if guard_errors:
        results.append(("diff-guard", False, "\n".join(guard_errors)))
        failures.append(f"diff-guard blocked {len(guard_errors)} path(s)")
    else:
        results.append(("diff-guard", True, f"checked {len(changed)} changed git file(s) (track={task_track}), 0 violations"))

    # 5. Configured stack verification commands (Rust cargo fmt, clippy, check, test, build)
    verify_cmds = gates.get("verify_commands", {})
    for key, cmd_str in verify_cmds.items():
        if key == "note":
            continue
        cmd_str = (cmd_str or "").strip()
        if not cmd_str:
            results.append((key, True, "skipped (not configured in _icm/_meta/gates.json)"))
            continue
        ok, out = run_step(shlex.split(cmd_str), root)
        results.append((key, ok, out))
        if not ok:
            failures.append(f"{key} command failed")

    # Build verdict report (ICM Invariant 6: first line MUST be `pass` or `fail: <why>`)
    first_line = "pass" if not failures else f"fail: {'; '.join(failures)}"
    now = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    report_lines = [first_line, "", f"# Verification Gate Report ({now})", ""]
    for name, ok, out in results:
        badge = "PASS" if ok else "FAIL"
        report_lines.append(f"## {name} — {badge}")
        if out:
            report_lines.append("```text")
            report_lines.append(out[:2000])
            report_lines.append("```")
        report_lines.append("")

    report_text = "\n".join(report_lines)
    if task_path:
        check_file = task_path / "03-verify.check.md"
        check_file.write_text(report_text, encoding="utf-8", newline="\n")
        print(f"Wrote {check_file.relative_to(root).as_posix()}: {first_line}")
    else:
        print(report_text)

    sys.exit(1 if failures else 0)


if __name__ == "__main__":
    main()
