---
type: object
title: "{Name}"
description: "{One-line summary of this code noun and its role.}"
cluster: "{cluster}"
universe: live
status: draft
resource: "repo://{path_to_owning_file}"
stale_after: "{YYYY-MM-DDTHH:MM:SSZ}"
generated:
  by: agent:map-audit
  at: "{YYYY-MM-DDTHH:MM:SSZ}"
---

# {Name}

{One sentence. If product terminology and code/type name differ, name both.}

## Why this shape
{The load-bearing architectural why — not a field-by-field tour.}

## Shape
- {Owning keys, invariants, or tables}

Citations: `{path}:{line}`

## Connected to
- **owns:**
- **owned-by:**
- **joins:**
- **looks-like-but-is-not:**

## If you change this
- **Hits:**
- **Does not hit:**
- **External consumers (outside repo):**

## Surfaces
| Surface | Role |
|---|---|
| {service / job / UI / agent} | {reads / writes / none} |

## See
- Source: `{path}`
