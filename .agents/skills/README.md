# Portable Agent Skills (`.agents/skills/`)

Follow the open [Agent Skills](https://agentskills.io) format for reusable, multi-step agent procedures that travel across harnesses (Codex, Gemini CLI, Claude Code, Antigravity, Cursor):

```text
.agents/skills/
  <skill-name>/
    SKILL.md          # YAML frontmatter (name, description) + procedural instructions
    references/       # optional on-demand reference notes
    scripts/          # optional skill-local helper scripts
```

## Separation rule (naming clarity)

- **Executable project scripts** (lint, test, verify, codegen, migrations, indexers) live in `_icm/_tools/` (or your stack's `scripts/`). They are deterministic programs, not skills.
- **Agent skills** live here in `.agents/skills/` and are loaded progressively on demand — never stuffed into `AGENTS.md`.
- **External integrations** (issue trackers, databases, CI, observability) connect via MCP servers configured at the harness/deployment layer.
