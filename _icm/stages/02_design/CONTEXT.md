# 02_design - plan architecture, tests, and ADR

One job: produce a minimal implementation plan, test strategy, and ADR draft for Track **L** changes before editing `src/`.

## Inputs
- Working (this run): `work/{task}/01-spec.md`
- Working (this run): `work/{task}/CONTEXT.md`
- Reference (every run): `../../../docs/standards.md`
- Reference (every run): `../../../docs/adr/_index.md`
- Reference (every run): `../../../docs/map/CONTEXT.md`
- Reference (if boundary touched): `../../../docs/contracts/_index.md`

Do NOT load: Track S/M tasks (skip this stage), `04_review` references, or full `src/` directory dumps.

## Process
1. If `work/{task}/01-spec.md` is missing or unapproved, stop and say so.
2. Open only the specific `src/` modules and existing ADRs named by `01-spec.md` impact scope.
3. Design the simplest change that satisfies acceptance criteria (KISS / YAGNI). Call out any concrete failure mode and complexity cost before adding speculative safeguards.
4. Write `work/{task}/02-plan.md`: files to edit/add, contract/migration steps, rollback plan, and exact tests to write.
5. If introducing a durable architectural decision, draft `docs/adr/NNNN-slug.md` (copied from `_icm/_templates/adr.md`, `status: draft`, linking `superseded_by` if retiring an older ADR). Update `work/{task}/CONTEXT.md` (`stage: 02_design`, `status: designed`).

## Outputs
- `02-plan.md` -> `work/{task}/`
- Optional ADR draft -> `docs/adr/` (`status: draft`)

## Check
Human reviews and edits `work/{task}/02-plan.md` (and any ADR draft) in place. Nothing edits `src/` until this plan is approved.
