# Ingest a deep-research report

**The rule this workflow exists to enforce: never synthesise atomic notes directly from an AI-generated research report.** However well the report is cited, it is itself AI-generated synthesis - per the Credibility section of `README.md` it can only default to `exploratory`/`modified-craap`/`unverified`. Extracting atomic-note candidates straight from its prose would launder that uncertainty into notes that read as settled fact.

## Steps

1. **Capture the report as a deep-research artifact.** Use `skill/zettellm/templates/deep-research-note.md`. Frontmatter starts `source-credibility: exploratory`, `evaluation-method: modified-craap`, `verification-status: unverified`, `status: raw`. Fill in Prompt (the exact research question), Research (the report prose), Key Insights, Follow-up Questions. Leave Critical Review and Atomic Notes Extracted for later steps.
2. **Retain the report's full source list** - every URL/reference it actually cited, not just what it said about them.
3. **Credibility-rank those sources.** Apply the default mapping table (see the Credibility section of `README.md`) to each. Select the credible ones (target `established`/`informed`; a sensible default cap is 5-8 sources, wider if the topic warrants it). Drop `exploratory`-only sources from the synthesis set - they can still be referenced in the artifact's Related section, but they do not become literature notes.
4. **Capture each selected source as its own literature note**, independent of the report's framing - author/venue check, credibility assignment, using `skill/zettellm/templates/literature-note.md`. Do this even if the report already summarised the source; read/cite the source itself.
5. **Present one consolidated change plan** covering the artifact, every literature note, and the atomic-note candidates to be synthesised from them - with each row's credibility value. Wait for approval.
6. **Run the standard synthesise workflow (`synthesise.md`) against the literature notes from Step 4** - never against the deep-research artifact from Step 1. Atomic notes inherit `established`/`informed` credibility from the primary sources.
7. **Back-link.** Populate the artifact's Atomic Notes Extracted with links to the atomic notes just created, and each literature note's own Atomic Notes Extracted section likewise.
8. **Fill in Critical Review** on the artifact (coverage gaps, claims to verify, model limitations, recency). Only once this is genuinely filled in - not left as template placeholder - may the artifact's `status` move to `synthesised` and its `verification-status` be reassessed (roughly `source-traceable`, since it's now a checkable document even though still AI-authored prose).
9. **Run Tier 1 validation** (see the Validation section of `README.md`) on everything created in this run.
10. **Report**: the artifact, each literature note (with credibility), each atomic note (with inherited credibility), and any structure-note updates.

## Quick mode

Skip the Step 5 approval gate; pick the strongest sources/candidates and run end-to-end. Still fill in Critical Review, still run Tier 1 validation, still print the summary.
