---
type: task
id: "{task_id}"
title: "{title}"
track: "{track}"
stage: "01_scope"
branch: "{branch}"
status: "scoped"
review_round: 0
created_at: "{created_at}"
---

# {task_id} — {title}

Single source of truth for this task's state on disk (committed on feature branch for PR review, pruned on merge).

## Checklist
- [ ] `01-spec.md` approved by human
- [ ] `02-plan.md` approved by human *(Track L only)*
- [ ] `03-verify.check.md` starts with `pass`
- [ ] `04-review.check.md` starts with `pass`
- [ ] PR approved -> copy summary to PR body -> `git rm -r work/{task_id}` -> merge
