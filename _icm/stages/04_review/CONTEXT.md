# 04_review - fresh-context review and PR handoff

One job: critically inspect the verified diff in a fresh context window, catch real defects, and prepare a clean PR summary.

## Inputs
- Working (this run): `work/{task}/01-spec.md`
- Working (Track L only): `work/{task}/02-plan.md`
- Working (this run): `work/{task}/03-verify.check.md`
- Working (this run): `git diff main...HEAD` (the actual code changes)
- Reference (every run): `../../../docs/standards.md`
- Reference (every run): `references/rubric.md`

Do NOT load: build-session chat history (egoless review requires a fresh context), unrelated `src/` files, or other tasks.

## Process
1. Confirm `work/{task}/03-verify.check.md` starts with `pass` and `review_round` in `work/{task}/CONTEXT.md` is below `max_rounds` (`2` in `_icm/_meta/gates.json`). If verify failed, stop and send back to `03_build`.
2. Review `git diff main...HEAD` against `01-spec.md`, `docs/standards.md`, and `references/rubric.md`. Classify every finding strictly as **Blocking** or **Rejected / Out-of-scope** (reject theoretical nitpicks in one line).
3. Enforce the circuit breaker: if blocking fixes would grow the diff >25%, or if a finding remains disputed after one rebuttal, stop and escalate to the human.
4. Write `work/{task}/04-review.md` (verdict, findings, and concise PR description) and `work/{task}/04-review.check.md` (line 1: `pass` or `fail: <blocking summary>`). Increment `review_round` and update `status` in `work/{task}/CONTEXT.md`.

## Outputs
- `04-review.md` -> `work/{task}/`
- `04-review.check.md` -> `work/{task}/`

## Check
`work/{task}/04-review.check.md` starts with `pass`, then human reviews the PR diff + `work/{task}/` audit trail (U-curve checkpoint #2). Once approved, copy the PR summary into the PR body, prune `work/{task}/` (`git rm -r work/{task}`), and merge to `main`. If `fail:`, return to `03_build` for at most one capped fix cycle (unless human approves more).
