# Workflow

The full mechanics behind the lifecycle outlined in [01-concepts.md](01-concepts.md).

## Step-by-step

1. **Identify the source.** Internal (an existing note, a meeting record, a first-person observation) or external (an article, paper, video, or an AI-generated research report - see "Deep-research artifacts" below, which get routed differently).
2. **Read and understand it.** For sources over ~1,000 words, apply the Middle-Pass Rule (below) before extracting candidates.
3. **Extract 3-10 candidate ideas as bullets.** For each: a proposed title (a complete thought, not a topic label), a one-sentence summary, the source location, and a type (concept/decision/procedure).
4. **Dedup check.** Before proposing anything new, search existing notes for overlap. Classify each candidate as:
   - **New** - no existing note covers this idea.
   - **Extend** - an existing note covers a related but distinct angle; create the new note and cross-link.
   - **Merge** - an existing note already covers this; update it with the new evidence/source instead of duplicating.
   - **Conflicts** - an existing note makes a claim this candidate directly contradicts; create the new note and link both with `contradicts [[X]]`.
5. **Propose a change plan and wait for approval** before creating anything - one table listing every note to be created or updated, its type, its dedup classification, and its credibility value (see [03-credibility.md](03-credibility.md)).
6. **Create the approved notes** using the matching template from `skill/templates/`.
7. **Establish bidirectional links**: source note, structure note (`MapOfContent` field or equivalent), and 2-5 related existing notes - search for genuine conceptual overlap, don't just link the newest notes to each other.
8. **Ripple check.** For each existing note in the same structure-note section as the new notes: does the new information change what that note says (new evidence, superseding data, a contradiction to flag) - not just whether it should gain a backlink? Propose content updates, not only link additions. Typical scale: 0-5 existing notes touched per run; more than that suggests over-rippling.
9. **Run the Tier-1 validation pass** (see [05-validation.md](05-validation.md)) on the notes just created. Do not report the run complete until it passes.
10. **Report** a summary table: note, type, location, structure-note section.

## The Middle-Pass Rule

For any single source over roughly 1,000 words: before extracting candidates, summarise the **middle 50%** of the source separately first (the content between the first quarter and the third quarter). Then form the final understanding incorporating all sections equally. This counters lost-in-the-middle bias - the tendency for an LLM to under-weight content that isn't at the very start or end of what it's reading.

## Multi-part sources

Some sources are too large for a single pass and are already organised into parts - a book, a multi-part report, a course. Use a three-tier hierarchy instead of processing the whole thing at once:

```
Index note (a structure note scoped to just this one source)
  -> Per-part literature notes (one per chapter/section, standard literature-note template)
       -> Atomic notes (standard, evergreen, one idea each)
```

Process one part at a time. After each part, run a **cross-part dedup sweep**: themes often repeat across parts of the same source, and the standard vault-wide dedup check alone won't catch a duplicate that only exists *within this source* until the index note's running theme list is checked. Maintain that list on the index note itself as you go, and treat it as an additional dedup baseline alongside the normal knowledge-base-wide search.

Use this whenever a source exceeds roughly 1,000 lines or already has chapter/section structure. For anything shorter, use the standard single-pass workflow above.

## Deep-research artifacts

An AI-generated research report - however well cited - is itself AI-generated synthesis. Per the credibility system, it can only default to `exploratory`/`modified-craap`/`unverified`. **Never synthesise atomic notes directly from such a report.** Doing so launders that uncertainty into notes that read as settled fact.

The sixth note type, `deep-research`, exists to enforce this:

1. **Capture the report as its own artifact**, distinct from a literature note. Frontmatter starts `source-credibility: exploratory`, `evaluation-method: modified-craap`, `verification-status: unverified`, `status: raw`. Body: Prompt, Research (the report prose, flagged "treat as a starting point, not ground truth"), Critical Review (coverage gaps, claims to verify, model limitations, recency), Key Insights, Follow-up Questions, Atomic Notes Extracted (populated later), Related.
2. **Extract and credibility-rank the primary sources the report actually cited** - not the report's summary of them. Select the credible ones (target `established`/`informed`); drop `exploratory`-only sources from the synthesis set (they can still appear in the artifact's Related section).
3. **Capture each selected source as its own literature note**, independent of the report's framing, via the normal external-source capture flow.
4. **Run the standard synthesise workflow against those literature notes** - never against the deep-research artifact. Atomic notes inherit credibility from the primary sources, landing at `established`/`informed`.
5. **Back-link and optionally upgrade**: once the artifact's Critical Review is actually filled in and its claims have been checked against the captured sources, its own `status` can move to `synthesised` and `verification-status` to `source-traceable`.

The full step-by-step prompt for this lives in `prompts/ingest-deep-research.md`; the template is `skill/templates/deep-research-note.md`.
