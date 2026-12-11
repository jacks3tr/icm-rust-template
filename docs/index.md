---
okf_version: "0.3"
type: index
title: "{{PROJECT_NAME}} Knowledge Bundle"
description: "Authoritative engineering knowledge, architectural decisions, contracts, and System Map."
status: stable
---

# {{PROJECT_NAME}} — Knowledge Bundle (OKF v0.3)

This directory is the read-only **L3 shelf** for both engineers and coding agents. It follows the Open Knowledge Format (OKF v0.3): plain Markdown with YAML frontmatter, explicit `status` and `verified` provenance, and `resource:` pointers to canonical code rather than duplicated specs.

## Catalog

| Entry | Type | When to load |
|---|---|---|
| [standards.md](standards.md) | standard | Before `02_design`, `03_build`, or `04_review` |
| [glossary.md](glossary.md) | glossary | When domain terms or product/code names collide |
| [adr/_index.md](adr/_index.md) | index | Before architectural changes (`02_design`) |
| [contracts/_index.md](contracts/_index.md) | index | Before touching APIs, schemas, or event payloads |
| [map/CONTEXT.md](map/CONTEXT.md) | map | Before changing unfamiliar code (`01_scope`, `02_design`) |
| [log.md](log.md) | log | Chronological record of knowledge lifecycle updates |

## Rules for this shelf

- **Never edit mid-build without scope:** Changes to standards, contracts, or ADRs belong in `01_scope`/`02_design` or a dedicated PR, not improvised inside `03_build`.
- **Never hand-edit `_index.md`:** Regenerate with `python -I _icm/_tools/index.py docs/adr docs/contracts`.
- **Freshness matters:** Files past `stale_after` or pointing to moved `resource:` targets are flagged by `_icm/_tools/budget.py`.
