# {{PROJECT_NAME}} — Workflow Router

Repeating unit: one PR/change. Pick the smallest track that fits.

## Tracks

| Track | Scope | Path |
|---|---|---|
| **S** | <50 LOC, single module, no API/schema/auth change | `03_build` + `verify.py` -> PR |
| **M** | Multi-file feature or non-trivial bugfix | `01_scope` -> `03_build` -> `04_review` -> PR |
| **L** | Architecture, DB schema, public API, auth/billing | `01_scope` -> `02_design` -> `03_build` -> `04_review` -> PR |

Stamp a Track M/L task: `python -I _icm/_tools/new_task.py <slug> --track M`

## Change stages (per PR)

| Stage | Contract | Job | Check |
|---|---|---|---|
| `01_scope` | [CONTEXT.md](_icm/stages/01_scope/CONTEXT.md) | Spec + impact check | Human approves `01-spec.md` |
| `02_design` | [CONTEXT.md](_icm/stages/02_design/CONTEXT.md) | Plan + ADR draft (Track L) | Human approves `02-plan.md` |
| `03_build` | [CONTEXT.md](_icm/stages/03_build/CONTEXT.md) | Code + tests in `src/`/`tests/` | `verify.py` -> `pass` |
| `04_review` | [CONTEXT.md](_icm/stages/04_review/CONTEXT.md) | Fresh-context review + PR draft | `04-review.check.md` -> `pass` + merge |

## Separate cadences

- **Release (per version):** [_icm/ops/release/CONTEXT.md](_icm/ops/release/CONTEXT.md)
- **Map Audit (on drift/expiry):** [_icm/ops/map-audit/CONTEXT.md](_icm/ops/map-audit/CONTEXT.md)

## Status on disk

Read `work/<task>/CONTEXT.md` frontmatter (`track`, `stage`, `branch`, `status`, `review_round`). A stage is complete only when its output exists and its `*.check.md` starts with `pass`. Never advance past `fail:`.
