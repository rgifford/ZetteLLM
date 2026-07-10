# Worked example: deep-research ingestion

Demonstrates the rule from `docs/02-workflow.md` / `prompts/ingest-deep-research.md`: an AI-generated research report never feeds atomic-note synthesis directly. Read in order:

1. `Zettelkasten-Style-Methodologies-in-AI-Agent-Tooling.md` - the captured AI report itself. Note its credibility fields (`exploratory`/`modified-craap`/`unverified`) and that its Critical Review is genuinely filled in, not left as a placeholder.
2. `WikiLLM-Project-Documentation.md` and `Memory-Wiki-Plugin-Documentation.md` - the report's two cited primary sources, captured independently and credibility-ranked (`established` and `informed` respectively - notice neither is `exploratory`, because only credible sources get promoted to literature notes).
3. `Markdown-Frontmatter-Not-Vector-Stores-Distinguishes-Zettelkasten-Style-Agent-Tools.md` and `Per-Evidence-Confidence-Scoring-Goes-Beyond-Per-Note-Credibility.md` - synthesised from the literature notes, **not** from the artifact. Notice their `source-credibility` is `established`/`informed`, inherited from the literature notes - not `exploratory`, which is what they'd have been if synthesised directly from the report.
4. Back in `Zettelkasten-Style-Methodologies-in-AI-Agent-Tooling.md`, the "Atomic Notes Extracted" section links to these two atomic notes - demonstrating the back-link, and that `status` has moved to `synthesised` only because Critical Review was actually completed first.
