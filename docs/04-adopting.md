# Adopting this methodology

## What's required

- The three core note types (atomic, literature, structure) and the relationship-language vocabulary - [01-concepts.md](01-concepts.md).
- The full credibility system - [03-credibility.md](03-credibility.md). This is not optional: it's what keeps a knowledge base trustworthy as it grows, and several other pieces (the deep-research safeguard, Tier 1 validation) depend on it existing.
- The Tier 1 validation pass on every synthesis run - [05-validation.md](05-validation.md).
- The deep-research artifact safeguard, if the host system has (or will ever have) any AI research/fan-out capability - [02-workflow.md](02-workflow.md).

## What's optional but recommended

- Tier 2 full health checks - genuinely valuable, but only needs to run periodically, not on every synthesis.
- Answer-side epistemic labeling - [07-answering.md](07-answering.md). Strongly recommended if the host system also answers free-form questions from the knowledge base, not just creates notes.
- The section-ownership convention - [06-section-ownership.md](06-section-ownership.md). Only matters once notes get re-synthesised/refreshed after a human has edited them; skip it if the host system never re-generates existing notes.
- The multi-part source hierarchy and Middle-Pass Rule - only relevant if the host system ingests long or multi-part sources at all.

## What this methodology does not require

- **No specific storage format.** The reference implementation uses markdown files with YAML frontmatter and wikilink-style cross-references, but the underlying requirement is abstract: stable, addressable note identifiers; bidirectional links; and some way to query notes by tag, folder, or type. Any system that can do those three things can host this methodology.
- **No specific folder layout.** PARA (Projects/Areas/Resources/Archive) is one example organising scheme this methodology has been used inside, not a requirement.
- **No specific house style.** Language variant, dash conventions, and similar choices are the adopter's call - pick one and note it, this methodology doesn't prescribe it.

## Grafting onto an existing system

The general pattern, regardless of host:

1. Confirm the host has (or can be given) a place to store markdown-ish notes with frontmatter, and some cross-reference mechanism.
2. Add the six templates (`skill/templates/`) as-is, or adapt their frontmatter to the host's existing schema if it already has one (see `integrations/wikillm.md` and `integrations/openclaw.md` for worked examples of extending an existing schema rather than replacing it).
3. Wire the workflow (`prompts/synthesise.md`, or `skill/` if the host supports the agentskills.io skill format) into whatever the host uses to invoke instructions - a skill, a slash command, a system prompt, a project-instructions field.
4. Confirm Tier 1 validation actually runs before a synthesis is considered done.
5. If the host has its own lint/health-check mechanism already, extend it (per [05-validation.md](05-validation.md)) rather than adding a second one.

See `integrations/` for six worked bootstraps: Claude Code, OpenAI Codex, Hermes, WikiLLM, Claude Cowork, and OpenClaw.
