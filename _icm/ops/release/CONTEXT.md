# release - audit PRs, verify baseline, and tag version

One job: cut a clean, verified version release (repeating unit = 1 release version, separate from per-PR stages).

## Inputs
- Working (this run): `git log <last-tag>..HEAD` and current open PR list
- Reference (every run): `../../../docs/log.md`
- Reference (every run): `../../_meta/gates.json`

Do NOT load: individual `work/` task scratch files or stage contracts.

## Process
1. Audit open PRs before cutting the release: merge ready work or close/defer stale PRs so work never piles up across releases.
2. Ensure working tree is clean on `main` and promote any merged `status: draft` ADRs to `status: stable` (regenerating `docs/adr/_index.md` via `python -I _icm/_tools/index.py docs/adr`).
3. Run `python -I _icm/_tools/verify.py --require-clean-work` (confirming all Rust gates pass and no unpruned `work/<task>/` folders linger on `main`). Stop immediately if exit code is non-zero.
4. Draft release notes grouped by Breaking Changes, Features, and Fixes from commits since `<last-tag>`, and append a dated entry to `docs/log.md` if contracts or architecture changed.
5. Present the release notes and target semver tag for human sign-off before tagging/publishing.

## Outputs
- Release notes (PR/release body or `CHANGELOG.md` entry) + annotated git tag after approval.

## Check
`python -I _icm/_tools/verify.py` exits `0` AND human explicitly approves the semver tag and release notes before any push/publish command runs.
