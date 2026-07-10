# Synthesise

Decompose a source into permanent knowledge, using the note types and workflow defined in `README.md`.

## When to use this

- Processing a substantial source (article, research, a long note) with multiple distinct ideas.
- A project or piece of work wraps up and its learnings should be preserved as reusable knowledge.
- The source contains an insight worth promoting to a permanent note.

## When not to use this

- The content belongs in a single existing note - just update that note.
- The source contains only one idea - create one atomic note directly, skip the multi-candidate dance.
- The content is transient, context-specific, with no reuse value.
- **The source is itself an AI-generated research report** - use `ingest-deep-research.md` instead. Do not extract atomic-note candidates directly from an AI report's own prose.

## Steps

1. **Identify the source.** If it's a book-length or multi-part source (roughly 1,000+ lines, or already organised into chapters/sections), use the multi-part hierarchy from the Workflow section of `README.md` instead of a single pass.
2. **Classify internal vs. external.** Internal (an existing note, an observation) proceeds straight to extraction. External (article, paper, video) gets a literature note first, via `skill/zettellm/templates/literature-note.md`.
3. **Read the source.** If it exceeds ~1,000 words, apply the Middle-Pass Rule first (Workflow section of `README.md`).
4. **Extract 3-10 candidate ideas as bullets.** For each: a proposed title (a complete thought), a one-sentence summary, its source location, and a type (concept/decision/procedure).
5. **Dedup check.** For each candidate, search existing notes for overlap and classify: New / Extend / Merge / Conflicts (see the Workflow section of `README.md` for the definitions).
6. **Determine credibility.** For external sources, use the default mapping table in the Credibility section of `README.md` to set `source-credibility`, `evaluation-method`, `verification-status`, `ai-assisted` on the literature note.
7. **Present a change plan and wait for approval** - one table: action, type, dedup classification, credibility, file/path, reason.
8. **Create the approved notes** using the matching template from `skill/zettellm/templates/`. Copy credibility fields from the literature note to each atomic note it produces.
9. **Establish bidirectional links**: source, structure note, and 2-5 genuinely related existing notes (use relationship-language prefixes from the Concepts section of `README.md` where the relationship carries meaning).
10. **Ripple check**: for existing notes in the same structure-note section, does this new information change what they say - not just whether they should link back?
11. **Run Tier 1 validation** (see the Validation section of `README.md`) on every note just created. Do not proceed to Step 12 until it passes.
12. **Report** a summary table: note, type, location, structure-note section.

## Quick mode

If told to "just do it" / "handle it": pick the strongest 3-5 candidates, create notes without a confirmation pause, still run Tier 1 validation, still print the summary report.
