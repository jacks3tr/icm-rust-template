# {{PROJECT_NAME}}

{{ONE_LINE_DESCRIPTION: what this software does and its runtime stack.}}

## Hard rules

1. **Route, don't load.** Read `CONTEXT.md` -> stage `CONTEXT.md` -> listed inputs only (<=8,000 tokens/step).
2. **Proof before review.** Run `python -I _icm/_tools/verify.py` after `03_build`; never review on red checks.
3. **Shelf vs. product.** `docs/` constrains (never edited mid-build without scope); `src/` & `tests/` are the product; `work/<task>/` holds per-PR state.
4. **One home per fact.** Code and schemas in `src/` are truth; `docs/` links via OKF `resource:` URIs.
5. **Enforce in tooling.** Forbidden paths and secrets are blocked by `verify.py`, git/CI hooks, and harness permissions — not prompts alone.
6. **Review circuit breaker.** 1 fresh-context pass default (cap 2 rounds). Fix real bugs/contract/security breaks; escalate if fixes grow diff >25%.

## Where things live

| Path | Role | Layer |
|---|---|---|
| [CONTEXT.md](CONTEXT.md) | Track router, stage map, status rule | L1 |
| [docs/index.md](docs/index.md) | OKF v0.3 shelf: standards, ADRs, glossary, System Map | L3 |
| [_icm/stages/](_icm/stages/) | Stateless per-PR stage contracts (`01_scope`..`04_review`) | L2 |
| [_icm/ops/](_icm/ops/) | Separate cadences (`release`, `map-audit`) | L2 |
| [_icm/_meta/](_icm/_meta/) | Schema (`schema.md`) & enforced gates (`gates.json`) | L3 |
| [_icm/_templates/](_icm/_templates/) | Blank starters copied for tasks, ADRs, map cards | L3 |
| [_icm/_tools/](_icm/_tools/) | Scripts (`verify.py`, `links.py`, `index.py`, `budget.py`, `new_task.py`) | Tools |
| [work/README.md](work/README.md) | Per-task Record Library (branch-scoped specs/verdicts) | L4 |
| `src/` & `tests/` | Software product and automated tests | Product |

## Route by trigger

| Trigger | Go to | Stop at |
|---|---|---|
| First-time repo setup | [_icm/setup/questionnaire.md](_icm/setup/questionnaire.md) | `verify.py` passes |
| New feature or bugfix | [CONTEXT.md](CONTEXT.md) (pick Track `S`/`M`/`L`) | First stage check |
| Task status check | `work/<task>/CONTEXT.md` + `*.check.md` | Report disk state |
| Unfamiliar code edit | [docs/map/CONTEXT.md](docs/map/CONTEXT.md) | Impact check |
| Cut a release | [_icm/ops/release/CONTEXT.md](_icm/ops/release/CONTEXT.md) | Gate + tag approval |
| Stale docs / map | [_icm/ops/map-audit/CONTEXT.md](_icm/ops/map-audit/CONTEXT.md) | Verified citations |
