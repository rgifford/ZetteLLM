# Claude Cowork

Confirmed from official Anthropic documentation (support.claude.com, claude.com/docs). A Cowork "project" bundles Folders (read/write), Instructions (standing text, editable by Claude mid-session, set via the UI - there is no `AGENTS.md`-equivalent file Claude reads off disk), Links, and project-scoped Memory. MCP is configured through the same connector settings as Chat/Desktop. Plugins bundle Skills, Connectors (MCP), Agents (subagents), and Hooks, installable via a marketplace or a Git repo URL.

**Correction carried from this package's design phase**: no confirmed read-only/read-write/no-delete per-folder mount modes exist in official docs - only a session-level deletion-protection gate. Do not assume finer-grained folder permissions than that.

## Bootstrap

There is no confirmed skill-file format for Cowork independent of its plugin system, so the file-drop approach used for Claude Code/Codex/Hermes/WikiLLM doesn't directly apply. Instead:

1. Paste the condensed workflow from `prompts/synthesise.md` into the project's Instructions.
2. Attach this repository's `skill/zettellm/templates/` folder as one of the project's Folders, so Claude can read the template shapes directly during a session.
3. If the target Cowork plan supports plugins, try packaging `skill/zettellm/` as a Cowork plugin skill - this is unconfirmed as `agentskills.io`-compatible, so treat it as "worth trying," not a guaranteed path, and fall back to the Instructions-paste approach if it doesn't work.

## Deep-research

Cowork's agentic engine can browse and research live within a session. Paste `prompts/ingest-deep-research.md` into the project Instructions alongside `synthesise.md`, so a research-heavy session captures its own findings as a deep-research artifact first, rather than writing atomic notes straight from what it found mid-session.

## Validation

No confirmed built-in lint/health-check mechanism. Use `prompts/validate.md` as-is for Tier 2, invoked on demand within a session.
