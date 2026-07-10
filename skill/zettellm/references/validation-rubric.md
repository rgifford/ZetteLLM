---
title: Validation rubric
description: Tier 1 (mandatory, per-synthesis) and Tier 2 (on-demand, repo-wide) checklists for linting the knowledge base, plus the per-note-type quality rubric
---

# Validation rubric

Two tiers of checks, not one. Tier 1 is mandatory and runs on every synthesis. Tier 2 is a full health check, run only on demand.

## Tier 1 - mandatory, runs on every synthesis

Do not report a synthesis run complete until every one of these passes on the notes it just created:

- Every wikilink/reference created in this run resolves to an existing note (or a deliberate not-yet-created stub - flag it, don't silently drop it).
- Every new note with a non-trivial filename/slug has the matching human-readable alias/title, so name-based links resolve.
- Required frontmatter fields for the note's type are present - checked against `schemas/frontmatter.schema.json` where the host can run a JSON Schema validator, checked manually field-by-field where it can't.
- Credibility fields are internally consistent - `evaluation-method: modified-craap` only appears on deep-research/AI-generated sources, never claimed as `established` without a human-authored source behind it.
- No newly created note is left with zero inbound links (a fresh orphan).

## Tier 2 - optional, full health check, on demand

Not run automatically. The broader periodic pass across the whole knowledge base:

1. **Orphan pages** - no inbound links from anywhere in the base.
2. **Missing backlinks / integrity gaps** - note A links to note B, B doesn't link back.
3. **Empty or missing structural fields** - missing structure-note field, missing `source-credibility`, empty Related/Detail sections.
4. **Currency/aging** - see the signal hierarchy below.
5. **Structure-note consistency** - every note a structure note links to actually exists; every note that claims membership in a structure note is actually listed there.
6. **Contradiction detection** - expensive. Skip by default; run only on explicit request.
7. **Unresolvable wikilinks and missing aliases** - the single most common defect: a spaced-text link to a hyphenated file with no matching alias.

Each check carries a severity (Low/Medium/High) and a recommended fix. The report ends with a triaged action list: quick wins, medium effort, needs human judgment.

### Currency/aging signal hierarchy

Richer than a bare recency check. Evaluate in this order - first match wins:

1. Explicit deprecation/superseded language in the note -> `superseded`/`obsolete`. Do not treat as current.
2. Draft markers ("WIP", "do not use yet") -> `draft`.
3. An explicit successor link -> `superseded`; check the successor.
4. A newer note on the same topic exists elsewhere in the knowledge base -> uncertain. Flag for human review rather than auto-downgrading.
5. Recency alone, with no other negative signal -> `aging`, not `superseded`.

Age alone never demotes a note - it only earns a "still current?" flag.

### Supersession-freezing convention

Pairs with the `supersedes`/`superseded-by` relationship-language prefixes. When a claim materially changes, the old version is never deleted or edited in place:

- The canonical filename stays with the current version, so existing links always resolve to what's live.
- The outdated version is frozen under a dated filename (e.g. `<Title>-superseded-YYYY-MM.md`) with `status: superseded`, `superseded-by` pointing at the canonical note, and a visible marker at the top pointing forward to the current version.
- A note that specifically needs to cite the old value links to the dated filename; everything else resolves to current by default.

## Per-note-type rubric

Distinct from the mechanical checks above - the "is this actually good" criteria.

| Note type | Passes the rubric when... |
|---|---|
| Atomic note | One idea only - no "also"/"additionally" introducing a second concept; title is a complete thought, not a topic label; written in the adopter's own words; has provenance; has 3-7 Related links, not zero or excessive. |
| Literature note | Records source metadata faithfully; Key Ideas are candidate bullets, not a copy-paste dump; Atomic Notes Extracted gets populated once synthesis runs, not left empty indefinitely. |
| Structure note | Sections represent genuine subdomains, not arbitrary buckets; stays an index, not a prose summary substitute; updated when its notes change. |
| Decision note | Explicit Options Considered with trade-offs; a clear Decision statement; Consequences stated; status kept current. |
| Procedure note | Clear Steps/Prerequisites/Gotchas; `last-verified` date is credible, not stale. |
| Deep-research artifact | Critical Review is actually filled in - not left as a template placeholder - before `status` moves to `synthesised`; its Atomic Notes Extracted links only to notes built from its cited primary sources, never notes synthesised straight from its own prose. |

## Extending an existing lint mechanism instead of duplicating

If the host system already has its own health-check or lint mechanism, extend it with the checks above rather than building a second, parallel one.
