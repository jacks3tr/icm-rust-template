---
type: standard
title: "Rust Engineering Standards"
description: "Rust style, error handling, unsafe policy, testing, and security boundaries."
status: stable
stale_after: 2027-06-30T00:00:00Z
generated:
  by: human:template-author
  at: 2026-12-10T00:00:00Z
verified:
  - by: human:template-author
    at: 2026-12-10T00:00:00Z
---

# Rust Engineering Standards

## 1. Simplicity & Modularity (KISS / YAGNI)
- Build only what the scoped task requires; avoid speculative traits, macro magic, or unused generics.
- Keep `src/main.rs` thin; place testable domain logic in `src/lib.rs` and focused modules.
- Prefer explicit ownership, borrowing, and pure functions over shared mutable state.

## 2. Toolchain & Mechanical Gates
- **Edition:** Rust 2024 (MSRV declared in `Cargo.toml`).
- **Formatting & linting:** `cargo fmt --all -- --check` and `cargo clippy --all-targets --all-features -- -D warnings` are enforced by `_icm/_tools/verify.py` — do not restate formatter rules in prose.
- **`unsafe` policy:** `unsafe_code = "forbid"` by default in `Cargo.toml`. Any crate/module requiring `unsafe` must take Track L (`02_design` + ADR) and document a `// SAFETY:` invariant on every block.

## 3. Error Handling & Logging
- Never call `.unwrap()` or `.expect()` on fallible inputs in non-test production code; propagate typed `Result<T, E>` errors cleanly (e.g., `thiserror` in library modules, contextual errors at binary edges).
- Validate untrusted boundary inputs (HTTP, CLI, files, deserialization) fail-fast; never log secrets or PII.

## 4. Testing Rules
- Colocate unit tests in `#[cfg(test)] mod tests`; put public boundary and contract tests in `tests/`.
- Every bug fix includes a regression test that fails before the fix and passes after.
- Keep unit tests deterministic (no live network calls, sleeps, or wall-clock flakiness).

## 5. Security & Forbidden Zones
- Secrets live strictly in environment or secret managers — never committed, hardcoded, or logged.
- Changes touching `**/migrations/**`, `**/auth/**`, or `**/billing/**` require Track L (`02_design` + human review) and are gated by [_icm/_meta/gates.json](../_icm/_meta/gates.json) and `.github/CODEOWNERS`.
