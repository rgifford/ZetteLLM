# ZetteLLM

A portable knowledge-synthesis methodology for LLM-based knowledge management systems and coding agents: atomic notes, literature notes, and structure notes, connected by an explicit relationship vocabulary, with a first-class source-credibility system and a safeguard against laundering AI-generated research into unverified "facts."

## Why

Most AI knowledge tools either do plain RAG over unstructured chunks, or let an agent write free-form notes with no discipline about provenance, staleness, or how confidently a claim should be trusted. This package is the alternative: a small number of well-defined note types, an explicit lifecycle for turning a source into permanent knowledge, and machine-checkable credibility fields - extracted from a knowledge base that has run this discipline in practice, then genericised for any host system.

## Contents

- [Concepts](#concepts)
- [Workflow](#workflow)
- [Credibility](#credibility)
- [Adopting this methodology](#adopting-this-methodology)
- [Validation](#validation)
- [Section ownership](#section-ownership)
- [Answer-side epistemic labeling](#answer-side-epistemic-labeling)
- [What's in this repo](#whats-in-this-repo)
- [Quick start](#quick-start)
- [The one rule that matters most](#the-one-rule-that-matters-most)
- [License](#license)

## Concepts

This methodology decomposes knowledge into three primary note types, connected by an explicit relationship vocabulary. A sixth type - the deep-research artifact - is covered in the Workflow section below alongside the safeguard it exists to enforce.

### Atomic note

Captures **one idea, concept, or insight** - small enough to be self-contained, specific enough to be findable.

- Has a precise, descriptive title. The title alone should convey the idea ("Feedback loops require explicit design in distributed teams", not "Feedback loops").
- Is written in the adopter's own words, not copied verbatim from its source.
- Includes provenance - a link back to the literature note or internal source it came from.
- Links to related notes and at least one structure note.
- One idea per note: if you find yourself writing "also" or "additionally" about a separate concept, that is a second note.

### Literature note

An intermediate processing step for **external sources** (articles, books, papers, videos, podcasts, research reports). Not the same thing as an atomic note - it is a staging area between "raw source" and "permanent knowledge."

- Records source metadata: title, author, URL/reference, date consumed.
- Lists candidate ideas as bullets - each bullet is a potential atomic note, not yet promoted.
- Tracks which atomic notes were eventually extracted from it, once synthesis runs.
- Carries the credibility fields described in the Credibility section below.

### Structure note

A navigational hub that clusters related notes by theme. Serves two purposes simultaneously:

- **For humans**: a curated index with links to related notes, organised by theme.
- **For an AI system**: a lightweight schema describing which topics exist, how they nest, and which notes belong where - so the system can reason about the knowledge base without reading every note in it.

Headings within a structure note represent subdomains. The links (or a query, if the host system supports one) under each heading show which notes belong to that subdomain. A structure note stays an index - links plus one-line descriptions - not a prose summary that duplicates the notes it points to.

### Relationship language

When linking notes that have a non-trivial relationship, prefix the link in a note's Related section with a standard relationship term. This makes tensions, alternatives, and evolution visible in the link graph itself, rather than buried in prose.

| Prefix | Meaning |
|---|---|
| `contradicts [[X]]` | This note's claim directly conflicts with X. Used symmetrically - if A contradicts B, both notes say so. |
| `alternative to [[X]]` | A different approach to the same problem as X. |
| `refines [[X]]` | Builds on or narrows the claim in X. |
| `supersedes [[X]]` | Replaces X with updated information. Pairs with the supersession-freezing convention in the Validation section below. |

A plain link with no prefix means "related, but no specific tension." Most links stay plain - add a prefix only when the relationship carries meaning beyond topical overlap.

### The lifecycle, in outline

1. Capture (raw input arrives - internal note or external source).
2. If external, create a literature note first.
3. Extract atomic-note candidates, with a dedup check against existing notes (new / extend / merge / conflicts).
4. Propose a change plan and get it approved before creating anything.
5. Create the approved notes with bidirectional linking (source <-> note <-> structure note).
6. Run a ripple check - does this new information change what an *existing* note says, not just its backlinks.
7. Update the relevant structure note.

The full mechanics of each step are in the Workflow section below.

## Workflow

The full mechanics behind the lifecycle outlined in Concepts above.

### Step-by-step

1. **Identify the source.** Internal (an existing note, a meeting record, a first-person observation) or external (an article, paper, video, or an AI-generated research report - see "Deep-research artifacts" below, which get routed differently).
2. **Read and understand it.** For sources over ~1,000 words, apply the Middle-Pass Rule (below) before extracting candidates.
3. **Extract 3-10 candidate ideas as bullets.** For each: a proposed title (a complete thought, not a topic label), a one-sentence summary, the source location, and a type (concept/decision/procedure).
4. **Dedup check.** Before proposing anything new, search existing notes for overlap. Classify each candidate as:
   - **New** - no existing note covers this idea.
   - **Extend** - an existing note covers a related but distinct angle; create the new note and cross-link.
   - **Merge** - an existing note already covers this; update it with the new evidence/source instead of duplicating.
   - **Conflicts** - an existing note makes a claim this candidate directly contradicts; create the new note and link both with `contradicts [[X]]`.
5. **Propose a change plan and wait for approval** before creating anything - one table listing every note to be created or updated, its type, its dedup classification, and its credibility value (see the Credibility section below).
6. **Create the approved notes** using the matching template from `skill/zettellm/templates/`.
7. **Establish bidirectional links**: source note, structure note (`MapOfContent` field or equivalent), and 2-5 related existing notes - search for genuine conceptual overlap, don't just link the newest notes to each other.
8. **Ripple check.** For each existing note in the same structure-note section as the new notes: does the new information change what that note says (new evidence, superseding data, a contradiction to flag) - not just whether it should gain a backlink? Propose content updates, not only link additions. Typical scale: 0-5 existing notes touched per run; more than that suggests over-rippling.
9. **Run the Tier-1 validation pass** (see the Validation section below) on the notes just created. Do not report the run complete until it passes.
10. **Report** a summary table: note, type, location, structure-note section.

### The Middle-Pass Rule

For any single source over roughly 1,000 words: before extracting candidates, summarise the **middle 50%** of the source separately first (the content between the first quarter and the third quarter). Then form the final understanding incorporating all sections equally. This counters lost-in-the-middle bias - the tendency for an LLM to under-weight content that isn't at the very start or end of what it's reading.

### Multi-part sources

Some sources are too large for a single pass and are already organised into parts - a book, a multi-part report, a course. Use a three-tier hierarchy instead of processing the whole thing at once:

```
Index note (a structure note scoped to just this one source)
  -> Per-part literature notes (one per chapter/section, standard literature-note template)
       -> Atomic notes (standard, evergreen, one idea each)
```

Process one part at a time. After each part, run a **cross-part dedup sweep**: themes often repeat across parts of the same source, and the standard vault-wide dedup check alone won't catch a duplicate that only exists *within this source* until the index note's running theme list is checked. Maintain that list on the index note itself as you go, and treat it as an additional dedup baseline alongside the normal knowledge-base-wide search.

Use this whenever a source exceeds roughly 1,000 lines or already has chapter/section structure. For anything shorter, use the standard single-pass workflow above.

### Deep-research artifacts

An AI-generated research report - however well cited - is itself AI-generated synthesis. Per the credibility system, it can only default to `exploratory`/`modified-craap`/`unverified`. **Never synthesise atomic notes directly from such a report.** Doing so launders that uncertainty into notes that read as settled fact.

The sixth note type, `deep-research`, exists to enforce this:

1. **Capture the report as its own artifact**, distinct from a literature note. Frontmatter starts `source-credibility: exploratory`, `evaluation-method: modified-craap`, `verification-status: unverified`, `status: raw`. Body: Prompt, Research (the report prose, flagged "treat as a starting point, not ground truth"), Critical Review (coverage gaps, claims to verify, model limitations, recency), Key Insights, Follow-up Questions, Atomic Notes Extracted (populated later), Related.
2. **Extract and credibility-rank the primary sources the report actually cited** - not the report's summary of them. Select the credible ones (target `established`/`informed`); drop `exploratory`-only sources from the synthesis set (they can still appear in the artifact's Related section).
3. **Capture each selected source as its own literature note**, independent of the report's framing, via the normal external-source capture flow.
4. **Run the standard synthesise workflow against those literature notes** - never against the deep-research artifact. Atomic notes inherit credibility from the primary sources, landing at `established`/`informed`.
5. **Back-link and optionally upgrade**: once the artifact's Critical Review is actually filled in and its claims have been checked against the captured sources, its own `status` can move to `synthesised` and `verification-status` to `source-traceable`.

The full step-by-step prompt for this lives in `prompts/ingest-deep-research.md`; the template is `skill/zettellm/templates/deep-research-note.md`.

## Credibility

A required, first-class part of this methodology - not an optional module. It exists so a knowledge base can answer "how much should I trust this note?" from machine-readable frontmatter, rather than needing a human (or an LLM) to re-judge every note from scratch.

### The four fields

#### `source-credibility`

The primary filtering property. Three values:

| Value | Meaning |
|---|---|
| `established` | Can be relied on without corroboration - peer-reviewed research, official standards/specs, vendor documentation about their own product, published books from reputable publishers, systematic reviews. |
| `informed` | Reliable but benefits from corroboration for high-stakes decisions - well-known industry blogs, talks by recognised experts, company engineering blogs, encyclopedias, preprints. |
| `exploratory` | Interesting for ideas but needs corroboration before acting on - personal blogs, opinion pieces, social media, forum answers, unverified AI-generated output. |

#### `evaluation-method`

Records *how* the credibility verdict was reached - not a second verdict, the reasoning behind the first one.

| Value | Use for |
|---|---|
| `craap` | Slow, structurally-trustworthy sources worth a per-source audit: papers, books, standards, research reports, encyclopedias. |
| `sift` | Fast, high-volume web content that can't be trusted to describe itself: blog posts, social media, forum answers, YouTube, podcasts. |
| `modified-craap` | The source itself is AI-generated (a deep-research artifact, AI research synthesis) - no human author behind the content, so authority signals are absent and citations are assumed fabricated until verified. |
| `internal-exempt` | First-person or internal sources (meetings, decisions, observations) - not internet information, exempt from trust filtering. |

#### `verification-status`

Whether claims were actually checked, not just cited.

| Value | Meaning |
|---|---|
| `unverified` | Claims not checked. Default for wholesale AI-generated content. |
| `source-traceable` | The source is linked and citable, but claims haven't been independently corroborated. Default for most external notes. |
| `claims-verified` | Claims checked against the original or corroborated across sources. |

#### `ai-assisted`

Whether AI wrote the note prose - two values, `none` (human wrote it) or `ai-summarised` (AI summarised a human-authored source; credibility still comes from the underlying source, not the AI).

### Default credibility mapping

Use this table when creating a literature note, to set the starting `source-credibility` from the kind of source it is. Override when a specific source warrants it.

| Source kind | Default credibility |
|---|---|
| Academic paper, systematic review | `established` |
| Technical book from a reputable publisher | `established` |
| Research report (industry-standard body) | `established` |
| Large-n industry survey | `established` |
| Vendor writing about their own product | `established` |
| Vendor writing about a general topic (not their own product) | `informed` |
| Framework/project official docs | `informed` |
| Practitioner blog by a known expert | `informed` |
| Encyclopedia / curated reference guide | `informed` |
| Preprint | `informed` |
| Podcast, YouTube (recognised expert) | `informed` |
| Podcast, YouTube (unknown creator) | `exploratory` |
| Personal blog, unknown author | `exploratory` |
| Social media, forum post | `exploratory` |
| Newsletter (curated opinion) | `exploratory` |
| AI-generated research synthesis | `exploratory` |

Atomic notes copy all four fields from their source literature note - never re-derive independently.

### Filtering rules

When a user asks for a credibility-filtered view of the knowledge base:

- "Trusted sources" / "credible sources" -> include `established` and `informed`.
- "Authoritative sources" / "highly credible" -> `established` only.
- "Exclude opinion" / "ignore exploratory" -> exclude `exploratory`.

Notes with no `source-credibility` set are flagged as "credibility unmarked" - never silently included or excluded. Internal/first-person notes are implicitly trusted and exempt from this filtering entirely.

## Adopting this methodology

### What's required

- The three core note types (atomic, literature, structure) and the relationship-language vocabulary - see Concepts above.
- The full credibility system - see Credibility above. This is not optional: it's what keeps a knowledge base trustworthy as it grows, and several other pieces (the deep-research safeguard, Tier 1 validation) depend on it existing.
- The Tier 1 validation pass on every synthesis run - see Validation below.
- The deep-research artifact safeguard, if the host system has (or will ever have) any AI research/fan-out capability - see Workflow above.

### What's optional but recommended

- Tier 2 full health checks - genuinely valuable, but only needs to run periodically, not on every synthesis.
- Answer-side epistemic labeling - see Answer-side epistemic labeling below. Strongly recommended if the host system also answers free-form questions from the knowledge base, not just creates notes.
- The section-ownership convention - see Section ownership below. Only matters once notes get re-synthesised/refreshed after a human has edited them; skip it if the host system never re-generates existing notes.
- The multi-part source hierarchy and Middle-Pass Rule - only relevant if the host system ingests long or multi-part sources at all.

### What this methodology does not require

- **No specific storage format.** The reference implementation uses markdown files with YAML frontmatter and wikilink-style cross-references, but the underlying requirement is abstract: stable, addressable note identifiers; bidirectional links; and some way to query notes by tag, folder, or type. Any system that can do those three things can host this methodology.
- **No specific folder layout.** PARA (Projects/Areas/Resources/Archive) is one example organising scheme this methodology has been used inside, not a requirement.
- **No specific house style.** Language variant, dash conventions, and similar choices are the adopter's call - pick one and note it, this methodology doesn't prescribe it.

### Grafting onto an existing system

The general pattern, regardless of host:

1. Confirm the host has (or can be given) a place to store markdown-ish notes with frontmatter, and some cross-reference mechanism.
2. Add the six templates (`skill/zettellm/templates/`) as-is, or adapt their frontmatter to the host's existing schema if it already has one (see `integrations/wikillm.md` and `integrations/openclaw.md` for worked examples of extending an existing schema rather than replacing it).
3. Wire the workflow (`prompts/synthesise.md`, or `skill/zettellm/` if the host supports the agentskills.io skill format) into whatever the host uses to invoke instructions - a skill, a slash command, a system prompt, a project-instructions field.
4. Confirm Tier 1 validation actually runs before a synthesis is considered done.
5. If the host has its own lint/health-check mechanism already, extend it (per the Validation section above) rather than adding a second one.

See `integrations/` for six worked bootstraps: Claude Code, OpenAI Codex, Hermes, WikiLLM, Claude Cowork, and OpenClaw.

### Declaring project context in AGENTS.md/CLAUDE.md

`skill/zettellm/` is deliberately generic and path-agnostic - it describes note types, workflow, and credibility rules, but has no way to know where a given project's actual notes live. Declare that context in the host project's own `AGENTS.md`/`CLAUDE.md` (or equivalent project-instructions file), not in `skill/zettellm/` itself - that's what keeps it portable across different vaults and hosts.

At minimum, declare:

- The path to the knowledge base/vault the skill should read from and write to.
- Any house-style choices this methodology deliberately leaves open (see "What this methodology does not require" above): folder layout, dash/language conventions.
- Where structure notes live, if not alongside the notes they index.

Without this, an agent invoking the skill has to guess or ask where to run the dedup check, where to create new notes, or where structure notes sit - every session, rather than once.

## Validation

Two tiers of checks, not one. Tier 1 is mandatory and runs on every synthesis. Tier 2 is a full health check, run only on demand.

### Tier 1 - mandatory, runs on every synthesis

Do not report a synthesis run complete until every one of these passes on the notes it just created:

- Every wikilink/reference created in this run resolves to an existing note (or a deliberate not-yet-created stub - flag it, don't silently drop it).
- Every new note with a non-trivial filename/slug has the matching human-readable alias/title, so name-based links resolve.
- Required frontmatter fields for the note's type are present - checked against `schemas/frontmatter.schema.json` where the host can run a JSON Schema validator, checked manually field-by-field where it can't.
- Credibility fields are internally consistent - `evaluation-method: modified-craap` only appears on deep-research/AI-generated sources, never claimed as `established` without a human-authored source behind it.
- No newly created note is left with zero inbound links (a fresh orphan).

### Tier 2 - optional, full health check, on demand

Not run automatically. The broader periodic pass across the whole knowledge base:

1. **Orphan pages** - no inbound links from anywhere in the base.
2. **Missing backlinks / integrity gaps** - note A links to note B, B doesn't link back.
3. **Empty or missing structural fields** - missing structure-note field, missing `source-credibility`, empty Related/Detail sections.
4. **Currency/aging** - see the signal hierarchy below.
5. **Structure-note consistency** - every note a structure note links to actually exists; every note that claims membership in a structure note is actually listed there.
6. **Contradiction detection** - expensive. Skip by default; run only on explicit request.
7. **Unresolvable wikilinks and missing aliases** - the single most common defect: a spaced-text link to a hyphenated file with no matching alias.

Each check carries a severity (Low/Medium/High) and a recommended fix. The report ends with a triaged action list: quick wins, medium effort, needs human judgment.

#### Currency/aging signal hierarchy

Richer than a bare recency check. Evaluate in this order - first match wins:

1. Explicit deprecation/superseded language in the note -> `superseded`/`obsolete`. Do not treat as current.
2. Draft markers ("WIP", "do not use yet") -> `draft`.
3. An explicit successor link -> `superseded`; check the successor.
4. A newer note on the same topic exists elsewhere in the knowledge base -> uncertain. Flag for human review rather than auto-downgrading.
5. Recency alone, with no other negative signal -> `aging`, not `superseded`.

Age alone never demotes a note - it only earns a "still current?" flag.

#### Supersession-freezing convention

Pairs with the `supersedes`/`superseded-by` relationship-language prefixes in the Concepts section above. When a claim materially changes, the old version is never deleted or edited in place:

- The canonical filename stays with the current version, so existing links always resolve to what's live.
- The outdated version is frozen under a dated filename (e.g. `<Title>-superseded-YYYY-MM.md`) with `status: superseded`, `superseded-by` pointing at the canonical note, and a visible marker at the top pointing forward to the current version.
- A note that specifically needs to cite the old value links to the dated filename; everything else resolves to current by default.

### Per-note-type rubric

Distinct from the mechanical checks above - the "is this actually good" criteria.

| Note type | Passes the rubric when... |
|---|---|
| Atomic note | One idea only - no "also"/"additionally" introducing a second concept; title is a complete thought, not a topic label; written in the adopter's own words; has provenance; has 3-7 Related links, not zero or excessive. |
| Literature note | Records source metadata faithfully; Key Ideas are candidate bullets, not a copy-paste dump; Atomic Notes Extracted gets populated once synthesis runs, not left empty indefinitely. |
| Structure note | Sections represent genuine subdomains, not arbitrary buckets; stays an index, not a prose summary substitute; updated when its notes change. |
| Decision note | Explicit Options Considered with trade-offs; a clear Decision statement; Consequences stated; status kept current. |
| Procedure note | Clear Steps/Prerequisites/Gotchas; `last-verified` date is credible, not stale. |
| Deep-research artifact | Critical Review is actually filled in - not left as a template placeholder - before `status` moves to `synthesised`; its Atomic Notes Extracted links only to notes built from its cited primary sources, never notes synthesised straight from its own prose. |

### Extending an existing lint mechanism instead of duplicating

If the host system already has its own health-check or lint mechanism, extend it with the checks above rather than building a second, parallel one. See the relevant `integrations/*.md` file for specifics.

## Section ownership

Once a note has been synthesised, an adopter will eventually want to re-run synthesis against an updated source - a refreshed document, an updated thread, a periodic rollup. A naive re-generation silently overwrites any annotation a human has since added to that note. This convention prevents that.

### The three ownership classes

Every note, of any type, partitions its sections into three classes:

- **Generated-owned** - regenerated wholesale whenever the note is re-synthesised. Typically the Summary or Detail section built from the source.
- **Human-owned** - never touched by any automated regeneration, ever. Typically a "My take" or "Open questions" section, the contents of any callout block, or anything between explicit `<!-- keep -->` / `<!-- /keep -->` markers.
- **Append-only** - new entries get added; existing entries are never rewritten. Typically a change-log table.

### The mechanical rule for re-synthesis

Before regenerating an existing note:

1. Read the existing file in full.
2. Extract every human-owned section verbatim, exactly as it stands.
3. Regenerate the generated-owned sections from the (updated) source.
4. Re-append the human-owned sections at their original positions.
5. Append (never rewrite) any append-only entries.
6. If a human-owned section did not exist yet in the old file (e.g. this is the note's first re-synthesis), scaffold an empty one rather than skip it - so a human has somewhere to write into next time.

### Marking a section's ownership in a template

Use a callout for a single human-owned block:

```markdown
> [!note] My take
> ...
```

Use explicit markers when a human-owned annotation needs to sit inside a section that is otherwise generated-owned:

```markdown
<!-- keep -->
...human annotation here, preserved verbatim on every regeneration...
<!-- /keep -->
```

## Answer-side epistemic labeling

The Credibility section above governs note *creation* - what gets written down and how much it's trusted. This section is its retrieval-time complement: a discipline for how an AI system *answers a question* using the knowledge base, once notes already exist.

### The rule

For every substantial answer drawn from the knowledge base, label each individual claim by its origin - not the whole paragraph, each claim:

- **GROUNDED** - a fact explicitly found in one note. Always cite it (link or otherwise reference the specific note).
- **SYNTHESIS** - a connection drawn *between* notes that no single note states outright. Cite every source note involved.
- **ASSUMPTION** - anything else: a creative leap, external/training knowledge, or an inference not actually present in the knowledge base.

### The uncertainty rule

If the knowledge base has a gap on the topic being asked about, say so plainly - do not fill the gap with a plausible-sounding invention. External knowledge may be offered, but only clearly labeled `ASSUMPTION`, and flagged as a candidate to actually capture into the knowledge base rather than silently treated as if it were already there.

### Why this matters here specifically

A generic chatbot can get away with confident, unlabeled prose. This methodology can't, precisely *because* the credibility system exists: a user who has invested in marking sources `established` versus `exploratory` is relying on an answer that respects that gradient. An answer that flattens everything a note says into equally-confident prose throws away the exact signal the credibility system was built to preserve.

## What's in this repo

| Path | What it is |
|---|---|
| `schemas/` | A JSON Schema for the frontmatter of all six note types, with a fixture-based validation test |
| `skill/zettellm/` | A portable, `agentskills.io`-format skill package (`name: zettellm`, matching its folder name) - drop it into any compatible host as-is. Includes `templates/`, the six ready-to-use note templates (one per note type) and this package's single canonical copy of them |
| `prompts/` | The same workflows as plain prose, for hosts with no skills mechanism |
| `integrations/` | Six worked bootstraps: Claude Code, OpenAI Codex, Hermes, WikiLLM, Claude Cowork, OpenClaw |
| `examples/` | Two small, fully worked pipelines - a direct capture and a deep-research ingestion |

## Quick start

1. Read the Concepts and Workflow sections above for the core mental model.
2. Read the Adopting this methodology section to see what's required versus optional for your use case.
3. Find your system in `integrations/` for a concrete bootstrap.
4. If your system speaks the `agentskills.io` skill format, drop `skill/zettellm/` in as-is - see `integrations/claude-code.md`, `codex.md`, `hermes.md`, or `wikillm.md` for the exact path. Otherwise, use `prompts/` directly.
5. Walk through `examples/direct-capture/` and `examples/deep-research-ingestion/` to see the whole pipeline concretely before running it on real content.

## The one rule that matters most

Never synthesise atomic notes directly from an AI-generated research report. See the Workflow section above ("Deep-research artifacts") and `examples/deep-research-ingestion/` for why, and exactly how to do it instead.

## License

MIT - see `LICENSE`.
