# Hermes (NousResearch/hermes-agent)

Confirmed from the project's docs and repo tree. Skills live at `~/.hermes/skills/` (repo-side bundled skills under `skills/<category>/<name>/` - categories include `note-taking`, `research`, among others), following the same `agentskills.io` format as this package's `skill/zettellm/` folder - confirmed compatible on both sides. Context Files discovery order: `.hermes.md`/`HERMES.md` -> `AGENTS.md` -> `CLAUDE.md` -> `.cursorrules` (first match wins, truncated at 20,000 chars). MCP servers configure via `~/.hermes/config.yaml` under `mcp_servers:` (stdio or HTTP) - a filesystem or Obsidian MCP server can be wired in as a notes backend through ordinary config, no repo changes required. Its built-in memory (`MEMORY.md`/`USER.md`) is capacity-bounded scratch space, not a notes store - this package's templates belong in the skill's `references/`, not the memory files.

## Bootstrap

Drop this repository's `skill/zettellm/` folder into `~/.hermes/skills/note-taking/zettellm/` (matching the existing `note-taking` category in its bundled skills tree) - no rename needed, the folder name already matches the skill's `name:` field. Optionally configure a filesystem or Obsidian MCP server in `~/.hermes/config.yaml` as the actual notes backend, if notes should live outside the skill folder itself.

## Deep-research

Hermes bundles a `research` category in its skills tree. **Before wiring `skill/zettellm/SKILL.md`'s deep-research workflow to it directly, confirm what that category's skill(s) actually produce** - specifically, whether they already generate a citable report with a retrievable source list. If so, chain its output through the deep-research workflow exactly as with any other AI research report. If not (or unconfirmed), leave deep-research as a manual entry point: paste a research report in and let the workflow take over from there.

## Validation

No confirmed built-in lint/health-check mechanism. Use `prompts/validate.md` as-is for Tier 2, invoked on demand.
