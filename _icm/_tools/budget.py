#!/usr/bin/env python3
"""Enforce ICM token budgets, L0 line caps, and OKF v0.3 frontmatter/freshness rules.

Usage:
    python -I _icm/_tools/budget.py [ROOT] [--task work/<id>]

Reads limits from _icm/_meta/gates.json. Standard library only.
"""
import datetime as dt
import json
import math
import re
import sys
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

TICK = re.compile(r"`([^`\s]+)`")
HEADING = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$")
GENERATED_NAMES = {"_index.md"}


def estimate_tokens(text: str) -> int:
    """Conservative tokenizer-free estimate (upper-bound of char/4 and words*1.33)."""
    words = len(text.split())
    return math.ceil(max(len(text) / 4.0, words * 1.33))


def split_front_matter(text: str):
    if text.startswith("---"):
        end = text.find("\n---", 3)
        if end != -1:
            return text[3:end], text[end + 4:]
    return "", text


def field(front: str, name: str) -> str:
    m = re.search(rf"^{name}:\s*(.+)$", front, re.M)
    if not m:
        return ""
    v = m.group(1).strip()
    if v[:1] not in "\"'":
        v = re.split(r"\s+#", v, maxsplit=1)[0]
    return v.strip("\"'")


def extract_reference_inputs(contract: Path, root: Path):
    refs = []
    text = contract.read_text(encoding="utf-8-sig", errors="replace")
    in_inputs = False
    for line in text.splitlines():
        h = HEADING.match(line)
        if h:
            in_inputs = h.group(2).strip().lower() == "inputs"
            continue
        if in_inputs and re.match(r"\s*[-*]\s", line) and "reference" in line.lower():
            for m in TICK.finditer(line):
                p = m.group(1)
                if any(c in p for c in "{}<>*?|"):
                    continue
                for cand in ((contract.parent / p).resolve(), (root / p).resolve()):
                    if cand.is_file() and cand not in refs:
                        refs.append(cand)
                        break
    return refs


def main():
    args = sys.argv[1:]
    task_dir = None
    if "--task" in args:
        i = args.index("--task")
        task_dir = args[i + 1]
        del args[i:i + 2]

    root = Path(args[0]).resolve() if args else Path(__file__).resolve().parents[2]
    gates = json.loads((root / "_icm" / "_meta" / "gates.json").read_text(encoding="utf-8"))
    limits = gates["token_budgets"]

    failures = []
    warnings = []

    # 1. L0 & L1 always-on budget
    l0 = root / "AGENTS.md"
    l1 = root / "CONTEXT.md"
    l0_text = l0.read_text(encoding="utf-8-sig") if l0.is_file() else ""
    l1_text = l1.read_text(encoding="utf-8-sig") if l1.is_file() else ""
    l0_lines = len(l0_text.splitlines())
    l0_tok = estimate_tokens(l0_text)
    l1_tok = estimate_tokens(l1_text)
    base_tok = l0_tok + l1_tok

    print(f"L0 AGENTS.md: {l0_lines} lines (~{l0_tok} tokens)")
    print(f"L1 CONTEXT.md: {len(l1_text.splitlines())} lines (~{l1_tok} tokens)")
    print(f"L0+L1 combined: ~{base_tok} / {limits['l0_l1_max_tokens']} tokens")

    if l0_lines > limits["l0_max_lines"]:
        failures.append(f"AGENTS.md has {l0_lines} lines (cap {limits['l0_max_lines']})")
    if base_tok > limits["l0_l1_max_tokens"]:
        failures.append(f"L0+L1 is ~{base_tok} tokens (cap {limits['l0_l1_max_tokens']})")

    # 2. Per-stage L0 + L1 + L2 + L3 budget
    contracts = sorted((root / "_icm" / "stages").glob("*/CONTEXT.md")) + sorted(
        (root / "_icm" / "ops").glob("*/CONTEXT.md")
    )
    for contract in contracts:
        rel = contract.relative_to(root).as_posix()
        c_tok = estimate_tokens(contract.read_text(encoding="utf-8-sig"))
        ref_files = extract_reference_inputs(contract, root)
        ref_tok = sum(estimate_tokens(r.read_text(encoding="utf-8-sig", errors="replace")) for r in ref_files)
        total = base_tok + c_tok + ref_tok

        # Include active task working files if --task passed
        task_tok = 0
        if task_dir and "stages" in contract.parts:
            tpath = Path(task_dir) if Path(task_dir).is_dir() else root / task_dir
            if tpath.is_dir():
                for tf in tpath.glob("*.md"):
                    task_tok += estimate_tokens(tf.read_text(encoding="utf-8-sig", errors="replace"))
        total_with_task = total + task_tok

        status_flag = "OK"
        if total_with_task > limits["stage_max_tokens"]:
            status_flag = "FAIL"
            failures.append(f"{rel} load is ~{total_with_task} tokens (cap {limits['stage_max_tokens']})")
        elif total_with_task > limits["stage_warn_tokens"]:
            status_flag = "WARN"
            warnings.append(f"{rel} load is ~{total_with_task} tokens (warn {limits['stage_warn_tokens']})")

        print(f"Stage {rel}: ~{total_with_task} tokens (L2={c_tok}, L3={ref_tok}, L4={task_tok}) [{status_flag}]")

    # 3. OKF v0.3 frontmatter & freshness audit under docs/
    now = dt.datetime.now(dt.timezone.utc)
    docs_dir = root / "docs"
    okf_checked = 0
    if docs_dir.is_dir():
        for doc in sorted(docs_dir.rglob("*.md")):
            if doc.name in GENERATED_NAMES:
                continue
            okf_checked += 1
            rel = doc.relative_to(root).as_posix()
            front, _ = split_front_matter(doc.read_text(encoding="utf-8-sig", errors="replace"))
            if not field(front, "type"):
                failures.append(f"{rel}: missing required OKF frontmatter field `type:`")
            stale_raw = field(front, "stale_after")
            if stale_raw and "{" not in stale_raw:
                try:
                    stale_dt = dt.datetime.fromisoformat(stale_raw.replace("Z", "+00:00"))
                    if stale_dt.tzinfo is None:
                        stale_dt = stale_dt.replace(tzinfo=dt.timezone.utc)
                    if stale_dt < now:
                        warnings.append(f"{rel}: past stale_after ({stale_raw}) — run _icm/ops/map-audit")
                except ValueError:
                    failures.append(f"{rel}: invalid ISO timestamp in stale_after (`{stale_raw}`)")

    print(f"OKF docs checked: {okf_checked}, warnings: {len(warnings)}, failures: {len(failures)}")
    for w in warnings:
        print(f"WARN: {w}")
    for f_msg in failures:
        print(f"FAIL: {f_msg}")

    sys.exit(1 if failures else 0)


if __name__ == "__main__":
    main()
