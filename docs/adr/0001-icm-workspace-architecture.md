---
type: decision
title: "ADR-0001: ICM + OKF v0.3 Workspace Architecture"
description: "Separates L3 OKF docs, stateless _icm/ stages, per-task work/ records, and src/ product."
status: stable
superseded_by: null
generated:
  by: human:template-author
  at: 2026-12-10T00:00:00Z
verified:
  - by: human:template-author
    at: 2026-12-10T00:00:00Z
---

# ADR-0001: ICM + OKF v0.3 Workspace Architecture

## Context
Monolithic agent prompts bloat context windows and rot over time. Conversely, naive single-run ICM pipelines break in multi-branch Git software projects when transient stage outputs collide across PRs, when mechanical checks run *after* LLM review, or when prompt-only YAML files pretend to enforce security.

## Decision
Structure this repository by composing three ICM primitives with OKF v0.3:
1. **Thin root catalog (`AGENTS.md`, `CONTEXT.md`)** kept under 1,100 tokens, with 1-line pointers (`CLAUDE.md`, `GEMINI.md`) for harness portability.
2. **OKF v0.3 shelf (`docs/`)** holding standards, glossary, ADRs, contract pointers, and a System Map (`docs/map/`) with freshness and provenance frontmatter.
3. **Stateless factory (`_icm/`)** separating reusable stage contracts (`_icm/stages/`), separate-cadence operations (`_icm/ops/`), blank templates (`_icm/_templates/`), machine-enforced gates (`_icm/_meta/gates.json`), and cross-platform scripts (`_icm/_tools/`).
4. **Per-task Record Library (`work/<task>/`)** stamped from `_icm/_templates/task/` so concurrent branches never collide and task state lives in one place on disk.
5. **Deterministic proof before review:** `_icm/_tools/verify.py` gates `03_build` before fresh-context `04_review` starts.

## Consequences
- Any coding agent or engineer can orient in <=3 reads and stay under 8,000 tokens per step.
- Small changes take Track S without multi-stage ceremony; architectural changes earn Track L design + ADR checks.
- Hard boundaries live in `_icm/_tools/verify.py`, git/CI protections, and harness permissions rather than advisory prompts.
