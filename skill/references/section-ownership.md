---
title: Section ownership
description: The generated-owned / human-owned / append-only convention for re-synthesising an existing note without overwriting human annotations
---

# Section ownership

Once a note has been synthesised, an adopter will eventually want to re-run synthesis against an updated source - a refreshed document, an updated thread, a periodic rollup. A naive re-generation silently overwrites any annotation a human has since added to that note. This convention prevents that.

## The three ownership classes

Every note, of any type, partitions its sections into three classes:

- **Generated-owned** - regenerated wholesale whenever the note is re-synthesised. Typically the Summary or Detail section built from the source.
- **Human-owned** - never touched by any automated regeneration, ever. Typically a "My take" or "Open questions" section, the contents of any callout block, or anything between explicit `<!-- keep -->` / `<!-- /keep -->` markers.
- **Append-only** - new entries get added; existing entries are never rewritten. Typically a change-log table.

## The mechanical rule for re-synthesis

Before regenerating an existing note:

1. Read the existing file in full.
2. Extract every human-owned section verbatim, exactly as it stands.
3. Regenerate the generated-owned sections from the (updated) source.
4. Re-append the human-owned sections at their original positions.
5. Append (never rewrite) any append-only entries.
6. If a human-owned section did not exist yet in the old file (e.g. this is the note's first re-synthesis), scaffold an empty one rather than skip it - so a human has somewhere to write into next time.

## Marking a section's ownership in a template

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
