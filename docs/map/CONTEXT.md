---
type: map
title: "System Map — Codebase Edit Graph"
description: "Walkable map of live/leftover/ghost code objects, runtime processes, and change-impact surfaces."
status: draft
stale_after: 2027-06-30T00:00:00Z
generated:
  by: human:template-author
  at: 2026-12-10T00:00:00Z
---

# System Map — Codebase Edit Graph

Read this before modifying unfamiliar code (`01_scope`, `02_design`, or `03_build`). Source code in `src/` is always truth; this map cites `path:line` and never becomes a second spec.

## Universes

| Universe | Meaning |
|---|---|
| `live` | In production force. Implement and cite against these. |
| `leftover` | Still present, no longer the primary path. Touch only if explicitly in scope. |
| `ghost` | Planned, stubbed, or documented but not wired. Never implement against these. |

## Name collisions (product vs. code)

Keep domain-to-code translations in [../glossary.md](../glossary.md) and surface only high-risk collisions here:
- `{{Example: "Project" in UI = WorkspaceRecord in src/db/models.ts}}`

## Change-impact & external consumers (small-repo mode)

While the codebase has fewer than ~15 modules, keep first-order impact notes right here instead of scaffolding empty `objects/`, `processes/`, and `effects/` folders:

| Area / Module | Owning path | Hits | Does not hit | External consumers (outside repo) |
|---|---|---|---|---|
| `{{Example: Core API}}` | `src/` | `{{downstream modules}}` | `{{deceptively similar module}}` | `{{webhooks, cron jobs, sibling repos, CI}}` |

## When to expand into full System Map shelves

Once `src/` outgrows a single screen, run [_icm/ops/map-audit/CONTEXT.md](../../_icm/ops/map-audit/CONTEXT.md) to expand into:
- `docs/map/objects/<cluster>/` (noun cards copied from `_icm/_templates/object.md`, indexed by `_icm/_tools/index.py`)
- `docs/map/processes/` (verb cards copied from `_icm/_templates/process.md`)
- `docs/map/effects/CONTEXT.md` (change-impact catalog + reverse external consumers)
