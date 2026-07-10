# Assess credibility

A focused workflow for setting or re-checking the four credibility fields on a note - callable on its own, not only as part of a full synthesis run.

## Steps

1. Identify the source kind (academic paper, vendor blog, forum post, AI-generated report, etc.).
2. Look up the default in the mapping table in the Credibility section of `README.md`. Override if this specific source clearly warrants it (e.g. a vendor blog about their own product is `established`, not the generic vendor-blog `informed`).
3. Choose `evaluation-method`: `craap` for slow/structurally-trustworthy sources, `sift` for fast high-volume web content, `modified-craap` only when the source itself is AI-generated, `internal-exempt` for first-person/internal material.
4. Set `verification-status`: default to `source-traceable` (the source is linked and citable, but claims haven't been independently corroborated). Use `claims-verified` only when verification work was actually done. AI-generated content defaults to `unverified`.
5. Set `ai-assisted`: `ai-summarised` if AI wrote the note's prose from a human-authored source, `none` if a human wrote it.
6. If this note derives from another note (an atomic note from a literature note, for instance), copy all four fields rather than re-deriving them independently.

## Filtering a knowledge base by credibility

- "Trusted sources" -> `established` + `informed`.
- "Authoritative sources" -> `established` only.
- "Exclude opinion" -> exclude `exploratory`.
- Notes with none of these fields set are "credibility unmarked" - flag them, don't silently include or exclude.
