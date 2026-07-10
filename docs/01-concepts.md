# Concepts

This methodology decomposes knowledge into three primary note types, connected by an explicit relationship vocabulary. A sixth type - the deep-research artifact - is covered in [02-workflow.md](02-workflow.md) alongside the safeguard it exists to enforce.

## Atomic note

Captures **one idea, concept, or insight** - small enough to be self-contained, specific enough to be findable.

- Has a precise, descriptive title. The title alone should convey the idea ("Feedback loops require explicit design in distributed teams", not "Feedback loops").
- Is written in the adopter's own words, not copied verbatim from its source.
- Includes provenance - a link back to the literature note or internal source it came from.
- Links to related notes and at least one structure note.
- One idea per note: if you find yourself writing "also" or "additionally" about a separate concept, that is a second note.

## Literature note

An intermediate processing step for **external sources** (articles, books, papers, videos, podcasts, research reports). Not the same thing as an atomic note - it is a staging area between "raw source" and "permanent knowledge."

- Records source metadata: title, author, URL/reference, date consumed.
- Lists candidate ideas as bullets - each bullet is a potential atomic note, not yet promoted.
- Tracks which atomic notes were eventually extracted from it, once synthesis runs.
- Carries the credibility fields described in [03-credibility.md](03-credibility.md).

## Structure note

A navigational hub that clusters related notes by theme. Serves two purposes simultaneously:

- **For humans**: a curated index with links to related notes, organised by theme.
- **For an AI system**: a lightweight schema describing which topics exist, how they nest, and which notes belong where - so the system can reason about the knowledge base without reading every note in it.

Headings within a structure note represent subdomains. The links (or a query, if the host system supports one) under each heading show which notes belong to that subdomain. A structure note stays an index - links plus one-line descriptions - not a prose summary that duplicates the notes it points to.

## Relationship language

When linking notes that have a non-trivial relationship, prefix the link in a note's Related section with a standard relationship term. This makes tensions, alternatives, and evolution visible in the link graph itself, rather than buried in prose.

| Prefix | Meaning |
|---|---|
| `contradicts [[X]]` | This note's claim directly conflicts with X. Used symmetrically - if A contradicts B, both notes say so. |
| `alternative to [[X]]` | A different approach to the same problem as X. |
| `refines [[X]]` | Builds on or narrows the claim in X. |
| `supersedes [[X]]` | Replaces X with updated information. Pairs with the supersession-freezing convention in [05-validation.md](05-validation.md). |

A plain link with no prefix means "related, but no specific tension." Most links stay plain - add a prefix only when the relationship carries meaning beyond topical overlap.

## The lifecycle, in outline

1. Capture (raw input arrives - internal note or external source).
2. If external, create a literature note first.
3. Extract atomic-note candidates, with a dedup check against existing notes (new / extend / merge / conflicts).
4. Propose a change plan and get it approved before creating anything.
5. Create the approved notes with bidirectional linking (source <-> note <-> structure note).
6. Run a ripple check - does this new information change what an *existing* note says, not just its backlinks.
7. Update the relevant structure note.

The full mechanics of each step are in [02-workflow.md](02-workflow.md).
