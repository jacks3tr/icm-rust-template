# ICM Rust Dev Workspace Template

An advanced, vendor-neutral **Interpretable Context Methodology (ICM)** + **Open Knowledge Format (OKF v0.3)** repository template configured for **Rust (Edition 2024)** projects with **branch-scoped** PR audit trails.

One agent, reading only what the current stage needs, replaces complex multi-agent orchestration code — while staying clean, multi-branch safe, cross-platform, and mechanically gated by Cargo and GitHub Actions.

## Quick Start

1. Copy this folder into your new Rust repository root and initialize Git (`git init -b main`).
2. Run through [_icm/setup/questionnaire.md](_icm/setup/questionnaire.md) once to set crate metadata (`Cargo.toml`), review `.github/CODEOWNERS`, and populate your domain glossary.
3. Verify the Rust + ICM baseline:
   ```bash
   python -I _icm/_tools/verify.py --require-clean-work
   ```
4. Cut a feature branch and stamp your first Track M/L task:
   ```bash
   git checkout -b feat/my-change
   python -I _icm/_tools/new_task.py my-change --track M
   ```
5. Commit `work/<task>/` on your feature branch for PR auditability; after approval, prune `work/<task>/` (`git rm -r work/<task>`) and merge to `main`.

## Architecture at a Glance

- **L0 / L1 Catalog (<=1,100 tokens):** `AGENTS.md` + `CONTEXT.md` (+ 1-line harness pointers `CLAUDE.md`, `GEMINI.md`).
- **L2 Stateless Stages (`_icm/stages/` + `_icm/ops/`):** Risk-tiered tracks (`S` / `M` / `L`), deterministic Rust proof BEFORE fresh-context review, and separate cadences for releases and map audits.
- **L3 OKF v0.3 Knowledge Shelf (`docs/`):** Rust standards, glossary, ADRs with `superseded_by`, code-linked contract pointers (`resource: repo://src/lib.rs`), and an expandable System Map (`docs/map/`).
- **L4 Branch-Scoped Record Library (`work/<task>/`):** Stamped from `_icm/_templates/task/` on feature branches for PR review and pruned on merge (`verify.py --require-clean-work` enforces clean `main`).
- **Deterministic Tools & Deployment Governance:** Stdlib Python 3 scripts (`_icm/_tools/`), Cargo gates (`fmt`, `clippy -D warnings`, `check`, `test`, `build`), `.github/CODEOWNERS`, and `.github/workflows/icm-verify.yml`.
