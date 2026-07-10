# OpenAI Codex

Confirmed from Codex's official documentation (developers.openai.com/codex/*). Codex spans CLI/IDE/desktop/cloud from one shared engine. Project-level context lives in `AGENTS.md` (global default `~/.codex/AGENTS.md`; project-scoped files discovered walking the directory tree, closer files win - the open `agents.md` convention, not Codex-specific). Skills live at `.agents/skills` (repo, parent, user (`~/.agents/skills`), admin, or system scope), following the open `agentskills.io` format this package's `skill/zettellm/` folder already uses. MCP servers are configured in `config.toml` under `[mcp_servers.<name>]`. An opt-in `Memories` feature (off by default) stores summarised context at `~/.codex/memories/`, separate from the static `AGENTS.md` file.

## Bootstrap

Drop this repository's `skill/zettellm/` folder into `.agents/skills/zettellm/` in the target project (or `~/.agents/skills/zettellm/` for a user-wide install) - no rename needed, the folder name already matches the skill's `name:` field. No format adaptation needed - Codex's skill format is the same `agentskills.io` shape.

Optionally add a one-line pointer in the project's `AGENTS.md`: "See the zettellm skill for capturing durable knowledge from sources."

## Deep-research

No confirmed dedicated research/fan-out feature in Codex itself as of this writing. If the adopter has (or builds) a custom research skill or subagent, wire its output through `skill/zettellm/SKILL.md`'s deep-research workflow rather than synthesising notes straight from its report.

## Validation

No confirmed built-in lint/health-check mechanism in Codex. Use `prompts/validate.md` as-is for Tier 2, invoked on demand.
