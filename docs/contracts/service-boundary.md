---
type: contract
title: "Service Boundary Contract Pointer"
description: "Template OKF pointer linking to canonical OpenAPI, DB schema, and event schemas in code."
status: draft
resource: repo://src/lib.rs
stale_after: 2027-06-30T00:00:00Z
generated:
  by: human:template-author
  at: 2026-12-10T00:00:00Z
---

# Service Boundary Contract Pointer

> Replace this starter with one pointer card per real external contract (HTTP API, DB schema, message/event topic, CLI surface). Never paste OpenAPI YAML or SQL DDL into `docs/contracts/` — link to the canonical file in code via `resource:` so facts stay in one home.

## Canonical sources
- HTTP / RPC contract: `{{e.g., api/openapi.yaml or src/routes/schema.ts}}`
- Persistence schema: `{{e.g., db/schema.sql or prisma/schema.prisma}}`
- Async events / webhooks: `{{e.g., src/events/schemas.ts}}`

## Compatibility rules
- Backward-incompatible changes (field removal, type narrowing, breaking migration) require Track L (`02_design`) and a migration/versioning plan.
- Contract changes must be covered by boundary contract tests in `tests/`.
