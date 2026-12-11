# map-audit - build or refresh the System Map

One job: audit `src/` and update `docs/map/` so coding agents can answer "what is this" and "what else moves" without slurping the repo.

## Inputs
- Working (this run): `src/` tree and `git rev-parse --short HEAD`
- Reference (every run): `../../../docs/map/CONTEXT.md`
- Reference (every run): `../../_meta/schema.md`
- Reference (every run): `../../../docs/glossary.md`

Do NOT load: `work/` tasks or `01_scope`..`04_review` contracts.

## Process
1. Inventory `src/` modules and classify each as `live`, `leftover`, or `ghost`. If the repo has fewer than ~15 modules, update the table in `docs/map/CONTEXT.md` directly and stop.
2. For larger codebases, scaffold only real clusters under `docs/map/objects/<cluster>/` (copy `_icm/_templates/object.md`), real runtime movements under `docs/map/processes/` (copy `_icm/_templates/process.md`), and a change-impact catalog in `docs/map/effects/CONTEXT.md`. Never create empty folders.
3. Cite exact `path:line` from source code; if comments and code disagree, code wins and the card says so. Record first-order **Hits** / **Does not hit** and ask the owner for **external consumers** pointing into the repo.
4. Stamp verified cards with `status: stable`, `verified:` (actor, timestamp, commit SHA), and `stale_after:`. Regenerate indexes: `python -I _icm/_tools/index.py docs/map/objects/<cluster> docs/map/processes`.
5. Append a dated audit note to `docs/log.md` and run `python -I _icm/_tools/links.py` and `python -I _icm/_tools/budget.py`.

## Outputs
- Updated `docs/map/` cards, generated `_index.md` files, and `docs/log.md` entry.

## Check
`python -I _icm/_tools/links.py` and `python -I _icm/_tools/budget.py` exit `0`, AND a cold walk confirms any stated change identifies Hits, Does not hit, and external consumers in <=3 file reads (<8,000 tokens).
