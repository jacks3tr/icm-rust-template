# Active Task Record Library (`work/`)

Policy: **branch-scoped** — committed on feature branches for PR auditability, pruned on merge so `main` stays clean.

Every Track **M** or **L** change stamps its own isolated folder here:

```bash
python -I _icm/_tools/new_task.py add-webhook-retries --track M
```

That copies `_icm/_templates/task/` into `work/YYYYMMDD-add-webhook-retries/`:

- `CONTEXT.md` — single source of task status (`track`, `stage`, `branch`, `status`, `review_round`)
- `01-spec.md` — scope, acceptance criteria, and change-impact check (human edit surface #1)
- `02-plan.md` — module plan, test strategy, ADR draft (Track L only)
- `03-verify.check.md` — written mechanically by `_icm/_tools/verify.py` (`pass` / `fail: <why>`)
- `04-review.md` & `04-review.check.md` — fresh-context review findings, verdict, and PR summary (human edit surface #2)

## Branch lifecycle

1. **On your feature branch:** Commit `work/<task>/` alongside your `src/` and `tests/` changes so reviewers and CI can inspect the spec, plan, and verification verdicts directly in the PR. Parallel branches never collide because each task has its own dated slug folder.
2. **At merge time:** Once the PR is approved, copy the concise summary from `04-review.md` into the PR description, prune the task folder (`git rm -r work/<task>`), and merge to `main`.
3. **On `main`:** Only `work/README.md` remains. CI (`verify.py --require-clean-work`) and `_icm/ops/release/CONTEXT.md` enforce that no stale task folders linger on `main`.
