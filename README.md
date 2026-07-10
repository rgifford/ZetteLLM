# ZetteLLM

A portable knowledge-synthesis methodology for LLM-based knowledge management systems and coding agents: atomic notes, literature notes, and structure notes, connected by an explicit relationship vocabulary, with a first-class source-credibility system and a safeguard against laundering AI-generated research into unverified "facts."

## Why

Most AI knowledge tools either do plain RAG over unstructured chunks, or let an agent write free-form notes with no discipline about provenance, staleness, or how confidently a claim should be trusted. This package is the alternative: a small number of well-defined note types, an explicit lifecycle for turning a source into permanent knowledge, and machine-checkable credibility fields - extracted from a knowledge base that has run this discipline in practice, then genericised for any host system.

## What's in this repo

| Path | What it is |
|---|---|
| `docs/` | The full methodology spec - concepts, workflow, credibility, adoption guidance, validation, section ownership, answer-side labeling |
| `schemas/` | A JSON Schema for the frontmatter of all six note types, with a fixture-based validation test |
| `skill/` | A portable, `agentskills.io`-format skill package - drop it into any compatible host as-is. Includes `skill/templates/`, the six ready-to-use note templates (one per note type) and this package's single canonical copy of them |
| `prompts/` | The same workflows as plain prose, for hosts with no skills mechanism |
| `integrations/` | Six worked bootstraps: Claude Code, OpenAI Codex, Hermes, WikiLLM, Claude Cowork, OpenClaw |
| `examples/` | Two small, fully worked pipelines - a direct capture and a deep-research ingestion |

## Quick start

1. Read `docs/01-concepts.md` and `docs/02-workflow.md` for the core mental model.
2. Read `docs/04-adopting.md` to see what's required versus optional for your use case.
3. Find your system in `integrations/` for a concrete bootstrap.
4. If your system speaks the `agentskills.io` skill format, drop `skill/` in as-is - see `integrations/claude-code.md`, `codex.md`, `hermes.md`, or `wikillm.md` for the exact path. Otherwise, use `prompts/` directly.
5. Walk through `examples/direct-capture/` and `examples/deep-research-ingestion/` to see the whole pipeline concretely before running it on real content.

## The one rule that matters most

Never synthesise atomic notes directly from an AI-generated research report. See `docs/02-workflow.md` ("Deep-research artifacts") and `examples/deep-research-ingestion/` for why, and exactly how to do it instead.

## License

MIT - see `LICENSE`.
