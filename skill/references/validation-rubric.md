# Validation rubric (condensed)

Full detail: `../../docs/05-validation.md`.

**Tier 1 - run on every synthesis, mandatory:**
- Every reference created this run resolves to a real note (or a flagged intentional stub).
- Every new note's name has a matching alias/title.
- Required frontmatter fields for its type are present.
- Credibility fields are internally consistent (`modified-craap` only on AI-generated sources).
- No newly created note is a fresh orphan.

**Tier 2 - on demand only:** orphans, missing backlinks, empty structural fields, currency/aging (age alone never demotes, only flags), structure-note consistency, contradictions (skip by default), unresolvable references/missing aliases.

**Per-type rubric one-liners:** atomic = one idea, complete-thought title, own words, has provenance; literature = faithful metadata, candidate bullets not a dump; structure note = genuine subdomains, stays an index; decision = real options with trade-offs; procedure = clear steps, fresh `last-verified`; deep-research = Critical Review actually filled in, Atomic Notes Extracted links only to notes built from *its* primary sources.
