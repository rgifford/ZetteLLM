# Build or update a structure note

A focused workflow for creating a new structure note or updating an existing one - callable on its own, or as part of Step 7/10 of `synthesise.md`.

## Creating a new structure note

1. Confirm a genuine cluster of notes exists that needs a navigational hub - don't create one for two or three notes that could just cross-link directly.
2. Use `skill/zettellm/templates/moc.md`. Pick 3-7 section headings representing real subdomains within the topic, not arbitrary buckets.
3. List the notes belonging to each section, each with a one-line description.
4. Set each listed note's `structure-note` frontmatter field to point back here.

## Updating an existing structure note

1. Read the current structure note in full.
2. Identify which section the new/changed note(s) belong to. If none fit, that's a signal either the note is miscategorised or the structure note needs a new section - don't force a fit.
3. Add the link (with a one-line description) to that section.
4. Update the `updated` frontmatter field.
5. Check for **structure-note consistency** (Validation section of `README.md`, Tier 2, check 5): every note that claims this structure note in its own frontmatter is actually listed here, and every note listed here actually exists.

## What a structure note is not

Not a prose summary of its notes - it stays an index (links + one-line descriptions). If you find yourself writing paragraphs that duplicate what a linked note already says, that content belongs in the note, not the structure note.
