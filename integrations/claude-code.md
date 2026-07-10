# Claude Code

This is the reference implementation - the methodology in this repository was extracted directly from a working Claude Code vault.

## Bootstrap

Drop `skill/zettellm/` into `.claude/skills/zettellm/` in the target project (or copy `skill/zettellm/SKILL.md`'s content into `.claude/commands/synthesise.md` as a lighter-weight slash command, if a skill's auto-invocation isn't wanted). No rename needed - the folder name already matches the skill's `name:` field.

## Deep-research

This methodology's `prompts/ingest-deep-research.md` is itself a port of a working Claude Code command (a deep-research skill/agent producing a cited report, chained into this exact artifact-then-primary-sources pattern). If the target project already has its own research skill or workflow, wire its output through `ingest-deep-research.md` rather than synthesising notes from its report directly.

## Validation

Fold the Tier 1 check (see the Validation section of `README.md`) into the end of whatever slash command or skill invokes synthesis, so it always runs. Tier 2 can be its own separate command, invoked on demand or as part of a periodic review habit.
