# 01_scope - turn request into spec and impact

One job: define the exact problem, acceptance criteria, track (`S`/`M`/`L`), and codebase impact before writing code.

## Inputs
- Working (this run): `work/{task}/CONTEXT.md` (create first via `python -I _icm/_tools/new_task.py <slug> --track M|L`)
- Reference (every run): `../../../docs/glossary.md`
- Reference (every run): `../../../docs/map/CONTEXT.md`
- Reference (if boundary touched): `../../../docs/contracts/_index.md`

Do NOT load: `02_design`, `03_build`, `04_review` contracts, unrelated `src/` files, or archived `work/` folders.

## Process
1. Confirm the user request, reproduction steps (if a bug), and target git branch. If key requirements are ambiguous, ask concise questions with a recommended option and why.
2. Check `docs/map/CONTEXT.md` (and only relevant cards) for **Hits**, **Does not hit**, and **external consumers**.
3. Confirm the track: downgrade to Track **S** if <50 LOC in one module with no contract/security change; upgrade to Track **L** if changing architecture, DB schema, public API, or auth/billing boundaries.
4. Write `work/{task}/01-spec.md` with Goal, Non-goals (YAGNI), Acceptance Criteria (testable), and Impact Scope. Update `work/{task}/CONTEXT.md` (`stage: 01_scope`, `status: scoped`).

## Outputs
- `01-spec.md` -> `work/{task}/`

## Check
Human reads and edits `work/{task}/01-spec.md` in place (U-curve checkpoint #1 — cheapest place to catch a wrong turn). Do not start `02_design` or `03_build` until approved.
