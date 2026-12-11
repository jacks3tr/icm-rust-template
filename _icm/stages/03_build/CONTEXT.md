# 03_build - implement product and prove green gate

One job: implement the scoped change in `src/` and `tests/` and pass the deterministic verification gate.

## Inputs
- Working (Track M/L): `work/{task}/01-spec.md`
- Working (Track L only): `work/{task}/02-plan.md`
- Working (rework pass only): `work/{task}/04-review.md`
- Reference (every run): `../../../docs/standards.md`
- Reference (every run): `../../_meta/gates.json`

Do NOT load: `docs/adr/` beyond files cited in the plan, other tasks in `work/`, or `04_review/references/rubric.md`.

## Process
1. Confirm you are on a clean feature/fix git branch (never build directly on `main`). For Track M/L, verify required prior inputs exist; stop if missing.
2. Read only the target `src/` and `tests/` files in scope.
3. Implement the change cleanly; write or update tests (regression test mandatory for bug fixes). Never hand-edit `docs/standards.md` or unrelated factory files mid-build.
4. Run `python -I _icm/_tools/verify.py --task work/{task}` (or `python -I _icm/_tools/verify.py` on Track S). Fix every failure until exit code is `0`.
5. For Track M/L, update `work/{task}/CONTEXT.md` (`stage: 03_build`, `status: verified`).

## Outputs
- Code and test changes -> `src/`, `tests/`
- `03-verify.check.md` -> `work/{task}/` (written mechanically by `_icm/_tools/verify.py`)

## Check
Deterministic script check: `python -I _icm/_tools/verify.py --task work/{task}` writes `work/{task}/03-verify.check.md` with first line `pass` (lint, typecheck, tests, build, diff-guard, links, and token budgets all green). A `fail:` line stops progression into `04_review`.
