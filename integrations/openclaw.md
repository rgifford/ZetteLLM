# OpenClaw

Confirmed from official documentation (docs.openclaw.ai) - not the project's GitHub repo directly, which returned an unreliable page during this package's research phase. The bundled `memory-wiki` plugin, configured via `plugins.entries.memory-wiki.config` in `~/.openclaw/openclaw.json`, is the closest architectural match to this methodology found across every system this package targets. Pages carry structured `claims:` frontmatter (each claim: `id`, `text`, `status`, `confidence`, `evidence[]`) - a near-exact match for an atomic note with a source. `reports/contradictions.md` and `reports/stale-pages.md` track contradiction clusters and staleness, comparable to this methodology's `contradicts [[X]]` convention and currency/aging signals, though implemented as dashboard reports rather than an explicit `supersedes`/`superseded-by` link chain. `vault.renderMode: "obsidian"` produces genuinely Obsidian-friendly output, with managed/generated blocks regenerated on recompile while human-written blocks are preserved verbatim - directly analogous to this methodology's generated-owned/human-owned section-ownership convention. The `wiki_apply` tool (`apply synthesis` / `apply metadata` forms) is the documented supported way to evolve pages programmatically.

## Bootstrap

This is a mapping exercise onto OpenClaw's existing schema, not a file-drop of this package's templates:

1. Map atomic-note fields onto the `claims:`/`evidence[]` schema. `source-credibility` maps onto a custom `evidence[].weight`/`confidence` convention - OpenClaw's evidence array is more granular (repeatable per-item) than this methodology's single `source-credibility` field, so define a house convention for how the three-value scale (`established`/`informed`/`exploratory`) translates to a confidence number.
2. Use `wiki ingest` or `wiki okf import` (which accepts arbitrary `type:` frontmatter) for bulk-importing existing notes, rather than raw file writes.
3. Treat `reports/contradictions.md` and `reports/stale-pages.md` as the surface for this methodology's ripple-check and currency/aging signals, rather than building a separate reporting mechanism.

## Deep-research

OpenClaw's evidence schema is a strong native fit: each `evidence[]` item already carries its own `sourceId`/`weight`/`confidence`, so an AI-research-report-derived claim can point its evidence at the report's *cited sources* individually, rather than at the report itself - the same discipline this methodology enforces elsewhere, expressed natively in OpenClaw's own schema.

## Validation

`wiki lint` plus `reports/contradictions.md`/`stale-pages.md`/`low-confidence.md`/`claim-health.md` already cover most of Tier 2. Extend the confidence/evidence checks with this methodology's per-note-type rubric (see the Validation section of `README.md`) rather than building a separate report.
