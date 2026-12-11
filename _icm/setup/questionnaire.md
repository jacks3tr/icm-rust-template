# Factory Bootstrap Questionnaire

Run this once when copying `icm-dev-template` into a real software repository. Answer each question, write the answers directly into the listed files, then delete or archive this checklist if no longer needed.

## Questions & Target Files

1. **Identity & crate metadata:** What is the project name, one-sentence mission, crate name, and MSRV?
   - Write to: [../../AGENTS.md](../../AGENTS.md) and [../../Cargo.toml](../../Cargo.toml)
2. **Mechanical verification commands:** Confirm or adjust the pre-wired Rust commands (`fmt`, `clippy`, `check`, `test`, `build`, or workspace flags).
   - Review in: [../_meta/gates.json](../_meta/gates.json) (`verify_commands`) and `.github/workflows/icm-verify.yml`
3. **Hard boundaries & governance:** Which paths hold secrets, production infra, migrations, or auth/billing code, and who owns them?
   - Configure in: [../_meta/gates.json](../_meta/gates.json) (`diff_guard`) and review `.github/CODEOWNERS` (enable GitHub branch protection + require `CODEOWNERS` review on `main`)
4. **Domain vocabulary:** What are the top 5–10 domain terms (especially where product wording differs from Rust types/modules)?
   - Write to: [../../docs/glossary.md](../../docs/glossary.md)
5. **External contracts & consumers:** Where do canonical OpenAPI/SQL/event/proto schemas live, and what outside systems depend on this crate/service?
   - Write to: [../../docs/contracts/service-boundary.md](../../docs/contracts/service-boundary.md) and [../../docs/map/CONTEXT.md](../../docs/map/CONTEXT.md)
6. **Work folder lifecycle:** Pre-configured as **branch-scoped** — commit `work/<task>/` on feature branches for PR auditability, then `git rm -r work/<task>` on merge (enforced on `main` by CI `--require-clean-work`).
   - Reference: [../../work/README.md](../../work/README.md)
7. **Harnesses & skills:** Which coding agents touch this repo (Claude Code, Gemini CLI, Codex, Antigravity, Cursor)?
   - Keep `AGENTS.md` canonical; add/keep 1-line pointers (`CLAUDE.md`, `GEMINI.md`, etc.). Put portable agent skills in `.agents/skills/<skill>/SKILL.md`.

## Completion Check

1. Set `status: stable` and add `verified:` metadata in `docs/standards.md` and `docs/glossary.md`.
2. Regenerate indexes: `python -I _icm/_tools/index.py docs/adr docs/contracts`
3. Run the mechanical gate: `python -I _icm/_tools/verify.py`
4. Confirm exit code `0` (`pass`).
