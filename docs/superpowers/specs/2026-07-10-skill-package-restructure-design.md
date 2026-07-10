# Skill package restructure - design

Date: 2026-07-10

## Problem

The `skill/` package (the portable `agentskills.io`-format bundle meant to be dropped into any compatible host as-is, per the README) has three defects:

1. **It isn't self-contained.** `SKILL.md` and four of its reference files (`skill/references/{answering-discipline,validation-rubric,credibility-conventions,section-ownership}.md`) point outside `skill/` via `../../docs/...` relative paths or bare `docs/...` prose mentions. The moment `skill/` is copied out of this repo alone (exactly what the README instructs), those references dangle.
2. **Templates are duplicated.** `templates/*.md` and `skill/references/{atomic-note,decision-note,deep-research-note,literature-note,moc,procedure-note}.md` are byte-for-byte identical, six files each. `AGENTS.md` codifies this as an "intentional" duplication to be kept in sync by hand - a maintenance hazard, not a feature.
3. **The reference files are flat, undifferentiated stubs.** Only `SKILL.md` has YAML frontmatter. Four of the ten `skill/references/*.md` files are 1-2 line pointers into `docs/` rather than usable standalone content, and none of the conceptual reference files carry any metadata for scannability.

## Scope

This restructure is scoped to `skill/` and `templates/` only. `docs/` and `prompts/` keep referencing `docs/` internally - `prompts/` is explicitly documented as harness-agnostic prose meant to be read inside this repo, not extracted standalone, so its `docs/` dependencies aren't a portability defect.

## Design

### 1. Directory restructure

- **New `skill/templates/`** takes over the six note-type files, moved as-is from `skill/references/{atomic-note,decision-note,deep-research-note,literature-note,moc,procedure-note}.md`. Content is already correct; only the location changes.
- **Top-level `templates/` is deleted.** `skill/templates/` becomes the single canonical location for all six templates, used by both the skill mechanism and non-skill consumers (`docs/`, `prompts/`, README).
- **`skill/references/` narrows to four files**: `answering-discipline.md`, `validation-rubric.md`, `credibility-conventions.md`, `section-ownership.md`. This restores the intended distinction - `templates/` holds fill-in-the-blank files the agent copies; `references/` holds guidance the agent consults.

### 2. Self-containment fixes

**Frontmatter on the four reference files:**

```yaml
---
title: <Human title>
description: <One-line summary of what this file covers>
---
```

Lightweight metadata for scannability. `SKILL.md` remains the only routing/trigger point (its own frontmatter's `description` field is what a host uses for skill discovery) - this frontmatter is documentation, not a second discovery mechanism.

**Content depth - each of the four files becomes a complete, standalone treatment**, matching the operational depth already present in the six template reference files. Specifically, restore content currently only in `docs/` and missing from the condensed stubs:

- `validation-rubric.md`: inline the full Tier 2 currency/aging signal hierarchy in order (explicit deprecation/superseded language > draft markers > explicit successor link > newer-same-topic-note exists elsewhere > recency alone) and the supersession-freezing convention (canonical filename stays with the current version; outdated version frozen under a dated filename with `status: superseded`).
- `credibility-conventions.md`: inline the full three value-tables (`source-credibility`, `evaluation-method`, `verification-status` - each value plus its meaning) and the complete default-mapping table (all rows from `docs/03-credibility.md`, not the collapsed four-category version), plus the filtering rules ("trusted sources" -> `established`+`informed`; "authoritative"/"highly credible" -> `established` only; "exclude opinion" -> exclude `exploratory`; unmarked notes flagged, never silently included/excluded).
- `section-ownership.md`: add the three ownership-class definitions (generated-owned, human-owned, append-only) with their typical examples, and the two markdown snippets showing how to mark ownership in a template (callout block; `<!-- keep -->`/`<!-- /keep -->` markers).
- `answering-discipline.md`: already nearly complete as a condensed file; just drop the outbound pointer line, no other content changes needed.

**Removing outbound `docs/` references:**

- `SKILL.md`'s intro sentence changes from implying a hard dependency ("Full rationale lives in this repository's `docs/`") to an optional, non-load-bearing pointer: this package's fuller human-authored rationale lives in a companion `docs/` folder when available; nothing in this skill depends on it.
- Every `references/{note-type}.md` mention in `SKILL.md` becomes `templates/{note-type}.md`.
- `moc.md`'s footer HTML comment ("per docs/06-section-ownership.md") is redirected to the now-complete in-skill file: `per ../references/section-ownership.md` (resolves correctly from `skill/templates/moc.md`).
- `atomic-note.md`'s relationship-language-prefix comment drops its dangling `- see docs/01-concepts.md` clause - the sentence already states the rule in full without it, and `SKILL.md` itself restates the relationship-language convention inline.
- `deep-research-note.md`'s Atomic Notes Extracted comment drops its dangling `(see docs/02-workflow.md)` clause for the same reason - the rule is already fully stated in the sentence it's attached to.

### 3. Repo-wide reference updates

Every file pointing at top-level `templates/` is repointed at `skill/templates/`:

- `README.md` (repo-map table row)
- `AGENTS.md` (repo layout table; ground rules - see below)
- `docs/02-workflow.md`
- `docs/04-adopting.md`
- `prompts/synthesise.md`, `prompts/build-moc.md`, `prompts/ingest-deep-research.md`
- `integrations/claude-cowork.md`

**`AGENTS.md` ground-rule changes:**

- The rule describing `skill/references/{...}.md` as "deliberate verbatim copies... kept in sync by hand" is removed - there is nothing left to keep in sync.
- The "every note type needs three-way coverage" rule becomes two-way: a template in `skill/templates/` and an entry in `schemas/frontmatter.schema.json`'s `type` enum (with its conditional `required` block if applicable). Adding a seventh note type means touching both.

### 4. Tooling updates

`scripts/check_links.py`:

- `check_note_type_coverage()` currently checks both `templates/{nt}.md` and `skill/references/{nt}.md` exist per note type. It changes to check only `skill/templates/{nt}.md`.
- The path-reference regex's allowed-prefix alternation drops `templates` (no top-level directory left to match against).

`schemas/test_schema.py` is unaffected - it only touches `schemas/frontmatter.schema.json` and `schemas/test_fixtures/`, neither of which move.

## Out of scope

- `prompts/` keeps its `docs/` references as-is (see Scope above).
- No change to `docs/` content itself beyond the `templates/` path updates in `02-workflow.md` and `04-adopting.md`.
- No change to `examples/` - they reference rendered notes, not templates.
- No change to `integrations/{claude-code,codex,hermes,wikillm,openclaw}.md` beyond what a repo-wide grep turns up as broken after the move (only `claude-cowork.md` currently references `templates/` directly; the implementation plan should re-grep after the move to confirm nothing else broke).

## Verification

After implementation, both existing checks must pass clean:

```bash
python3 schemas/test_schema.py
python3 scripts/check_links.py
```

Additionally, grep the full repo for `templates/` and `docs/` from within `skill/` to confirm no stray references survive:

```bash
grep -rn "templates/" . --include="*.md" | grep -v "skill/templates/"
grep -rn "docs/" skill/
```

The first should return nothing (every remaining `templates/` mention is `skill/templates/...`). The second should return nothing except the single intentional, non-load-bearing mention in `SKILL.md`'s intro sentence.
