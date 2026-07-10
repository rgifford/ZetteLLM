# WikiLLM

Confirmed from github.com/Berkay2002/wikillm. Scaffolds `raw/` (immutable sources) and `wiki/` (compiled articles), with `wiki/_index/` holding `INDEX.md`, `TAGS.md`, `SOURCES.md` (a provenance map), `RECENT.md`, and `LOG.md`. Compiled-article frontmatter today is exactly four fields - `created`, `updated`, `tags`, `sources` - with no credibility data. Skills are genuine `SKILL.md` files under `skills/<name>/SKILL.md`, distributed as a Claude Code + Codex plugin. Cross-referencing is pure wikilinks with a mandatory `## Related` section. Confirmed genuinely markdown-file-based - no vector store, no RAG.

## Bootstrap

1. Add `note-synthesis` as an additional skill (`skills/note-synthesis/SKILL.md`), reusing this package's `skill/SKILL.md` content near-verbatim - WikiLLM's harness is already `agentskills.io`-shaped, so no format translation is needed.
2. Extend WikiLLM's required-frontmatter set with `source-credibility`, `evaluation-method`, `verification-status` (and `ai-assisted` where relevant), rather than replacing its existing four fields.
3. Add a corresponding check to WikiLLM's own `lint` skill so the new fields are actually enforced, not merely decorative.
4. Treat WikiLLM's existing `SOURCES.md` provenance map as the integration point for this package's "Atomic Notes Extracted" concept, rather than adding a duplicate tracking mechanism.

## Deep-research

WikiLLM has no fan-out research capability of its own - it only ingests sources it's given. A deep-research report enters as any other `raw/` source, but the same discipline applies: pull the report's *cited sources* into `raw/` individually and compile those into `wiki/`, rather than compiling the report's own prose as if it were a primary source.

## Validation

Extend WikiLLM's existing `lint` skill (already checks required fields, cross-references, duplicates) with the credibility-consistency and deep-research-discipline checks from the Validation section of `README.md`, rather than adding a second, parallel lint mechanism.
