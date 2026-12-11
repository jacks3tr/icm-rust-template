---
type: standard
title: "Fresh-Context Review Rubric"
description: "Signal-over-noise defect filter and circuit breaker for 04_review."
status: stable
---

# Fresh-Context Review Rubric

Run review as an independent skeptical reader (Weinberg's egoless review). Treat review comments as hypotheses to prove against code, not style decrees.

## Blocking findings (must fix before merge)

1. **Broken happy path:** Fails a requirement or acceptance criterion in `01-spec.md`.
2. **Broken callers or contracts:** Silently breaks an existing function signature, API response, DB schema, or event consumer in `docs/map/`.
3. **Data loss or corruption:** Race condition, partial write, unsafe migration, or dropped error that corrupts durable state.
4. **Concrete untrusted-boundary security bug:** Injection, authz/authn bypass, secret leakage, or path traversal reachable by an untrusted caller.
5. **Missing regression proof:** Bug fix without a test that fails before the change.

## Non-blocking (reject in one line — do NOT expand diff)

- Theoretical or vanishingly unlikely edge cases on trusted internal paths.
- Style or formatting preferences already owned by the linter.
- Speculative abstractions, defensive guards for impossible states, or extra tests written only to inflate a review score.

## Circuit breaker

- Default: **1 review pass**. Hard cap: **2 rounds max** (never loop "until satisfied").
- Stop and ask the human if required fixes would grow the PR diff by **>25%** or if a finding stays disputed after one rebuttal.
