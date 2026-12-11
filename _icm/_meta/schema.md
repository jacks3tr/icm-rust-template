# Knowledge & Workspace Schema (OKF v0.3 + ICM)

Closed metadata schema for `docs/` and `work/`. Keep frontmatter fields strictly to what tools or agents actually query.

## 1. Closed OKF `type:` values (`docs/`)

| `type` | Folder | Purpose |
|---|---|---|
| `index` | `docs/index.md` | Root OKF v0.3 catalog (`okf_version: "0.3"`) |
| `standard` | `docs/standards.md` | Engineering standards and non-negotiable conventions |
| `glossary` | `docs/glossary.md` | Ubiquitous domain language and name collisions |
| `decision` | `docs/adr/` | Architecture Decision Record (`superseded_by:` when retired) |
| `contract` | `docs/contracts/` | Pointer card (`resource:`) to canonical code/schema contracts |
| `map` | `docs/map/CONTEXT.md` | System Map entry catalog |
| `object` | `docs/map/objects/<cluster>/` | Code noun card (cited `path:line`, `universe:`, Hits/Does not hit) |
| `process` | `docs/map/processes/` | Runtime movement verb card (`consumes:` / `produces:`) |
| `log` | `docs/log.md` | Newest-first knowledge lifecycle log |

## 2. OKF v0.3 Trust & Lifecycle Frontmatter

Every knowledge note in `docs/` carries:
- `type:` *(required)* — one of the closed types above.
- `title:` and `description:` — consumed by `_icm/_tools/index.py` to generate `_index.md`.
- `status:` — `draft` | `stable` | `deprecated` (defaults to `stable` if omitted).
- `superseded_by:` — relative link to replacement note when `status: deprecated`.
- `resource:` — URI or `repo://path` pointing to canonical code/schema (prevents copy-drift).
- `stale_after:` — ISO-8601 UTC date (`YYYY-MM-DDTHH:MM:SSZ`) checked by `_icm/_tools/budget.py`.
- `generated:` (`by: human:<id> | agent:<name>`, `at: <iso>`) and `verified:` (only audits at/after last meaningful edit establish human-reviewed trust; include `commit: <sha>` for System Map cards).

## 3. Task Record Frontmatter (`work/<task>/CONTEXT.md`)

| Field | Values |
|---|---|
| `type` | `task` |
| `id` | `YYYYMMDD-kebab-slug` |
| `track` | `S` \| `M` \| `L` |
| `stage` | `01_scope` \| `02_design` \| `03_build` \| `04_review` \| `done` |
| `branch` | active git branch name |
| `status` | `scoped` \| `designed` \| `building` \| `verified` \| `reviewing` \| `ready-for-pr` \| `merged` |
| `review_round` | `0`, `1`, or `2` (hard cap in `gates.json`) |

## 4. Naming Rules

- Entry file: `AGENTS.md` (<=60 lines). Other harnesses use 1-line pointers (`CLAUDE.md`, `GEMINI.md`).
- Stage folders: `NN_kebab-name`. Underscore folders (`_icm/`, `_meta/`, `_templates/`, `_tools/`) sort to the top and are never dot-hidden so tools and humans scan them reliably.
- Files: lowercase `kebab-case.md`. First `# ` heading names the file and job (`grep -rm1 '^# ' docs/`).
- Generated indexes (`_index.md`) are built strictly by `_icm/_tools/index.py`, never hand-edited.
