---
name: note-synthesis
description: Decompose sources into permanent atomic/literature/structure notes with credibility scoring. Use when asked to synthesise, decompose into notes, extract knowledge, build a structure note/MOC, assess source credibility, ingest or synthesise AI research output, or validate/lint a knowledge base.
version: 1.0.0
---

# Note synthesis

This skill packages the ZetteLLM methodology: three core note types (atomic, literature, structure), a credibility scoring system, a deep-research safeguard, and a two-tier validation pass. This file plus `templates/` and `references/` are fully self-contained - nothing here depends on anything outside this folder. If you obtained this skill as part of the ZetteLLM repository, its `docs/` folder has the fuller human-authored rationale, but it's optional further reading, not a dependency.

## Routing

- Source is an AI-generated research report -> follow the deep-research workflow below. **Do not** extract atomic-note candidates directly from its prose.
- Source is external (article, paper, video) -> capture a literature note first (`templates/literature-note.md`), then synthesise.
- Source is internal (an existing note, an observation) -> synthesise directly.
- Asked only to assess/set credibility fields -> see `references/credibility-conventions.md`.
- Asked only to build or update a structure note -> see the "building structure notes" section below.
- Asked to validate/lint the knowledge base -> see `references/validation-rubric.md`, Tier 2.

## Synthesis workflow

1. Identify the source; if book-length/multi-part (roughly 1,000+ lines or chapter-structured), process one part at a time with a running theme registry, not a single pass.
2. If external, create a literature note (`templates/literature-note.md`) first.
3. If the source exceeds ~1,000 words, summarise its middle 50% separately before forming a full understanding (counters lost-in-the-middle bias).
4. Extract 3-10 candidate ideas: proposed title (a complete thought), one-sentence summary, source location, type.
5. Dedup check against existing notes: New / Extend / Merge / Conflicts.
6. Set credibility fields per `references/credibility-conventions.md`.
7. Present a change plan; wait for approval.
8. Create approved notes from `templates/{atomic-note,decision-note,procedure-note}.md` as appropriate.
9. Bidirectional links: source, structure note, 2-5 genuinely related notes (relationship-language prefixes - `contradicts`/`alternative to`/`refines`/`supersedes` - where the relationship carries meaning).
10. Ripple check: does this change what any existing note in the same structure-note section says?
11. Run the Tier 1 validation pass from `references/validation-rubric.md`. Do not report the run complete until it passes.
12. Report a summary table.

## Deep-research workflow (when the source is an AI-generated report)

1. Capture the report itself using `templates/deep-research-note.md` (`source-credibility: exploratory`, `evaluation-method: modified-craap`, `verification-status: unverified`, `status: raw`).
2. Retain its full cited source list.
3. Credibility-rank those sources; select the credible ones; drop exploratory-only sources from the synthesis set.
4. Capture each selected source as its own literature note, independently of the report's framing.
5. Run the synthesis workflow above **against those literature notes**, never against the report artifact.
6. Back-link; fill in the artifact's Critical Review before upgrading its `status` to `synthesised`.

## Building structure notes

Use `templates/moc.md`. Sections should represent genuine subdomains (3-7 of them), each listing notes with a one-line description. Not a prose summary - stays an index.

## Section-ownership (when re-synthesising an existing note)

Before regenerating any note that already exists, read `references/section-ownership.md` and follow it: extract human-owned sections verbatim first, regenerate generated-owned sections, re-append human-owned sections, append (never rewrite) append-only entries.

## Answering questions from the knowledge base

If asked to answer a question using notes in this knowledge base (not create new ones), follow `references/answering-discipline.md`: label each claim GROUNDED / SYNTHESIS / ASSUMPTION.
