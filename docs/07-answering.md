# Answer-side epistemic labeling

[03-credibility.md](03-credibility.md) governs note *creation* - what gets written down and how much it's trusted. This page is its retrieval-time complement: a discipline for how an AI system *answers a question* using the knowledge base, once notes already exist.

## The rule

For every substantial answer drawn from the knowledge base, label each individual claim by its origin - not the whole paragraph, each claim:

- **GROUNDED** - a fact explicitly found in one note. Always cite it (link or otherwise reference the specific note).
- **SYNTHESIS** - a connection drawn *between* notes that no single note states outright. Cite every source note involved.
- **ASSUMPTION** - anything else: a creative leap, external/training knowledge, or an inference not actually present in the knowledge base.

## The uncertainty rule

If the knowledge base has a gap on the topic being asked about, say so plainly - do not fill the gap with a plausible-sounding invention. External knowledge may be offered, but only clearly labeled `ASSUMPTION`, and flagged as a candidate to actually capture into the knowledge base rather than silently treated as if it were already there.

## Why this matters here specifically

A generic chatbot can get away with confident, unlabeled prose. This methodology can't, precisely *because* the credibility system exists: a user who has invested in marking sources `established` versus `exploratory` is relying on an answer that respects that gradient. An answer that flattens everything a note says into equally-confident prose throws away the exact signal the credibility system was built to preserve.
