---
title: Credibility conventions
description: The four credibility frontmatter fields, their values, the default source-to-credibility mapping, and the filtering rules for credibility-scoped answers
---

# Credibility conventions

A required, first-class part of this methodology - not an optional module. It exists so a knowledge base can answer "how much should I trust this note?" from machine-readable frontmatter, rather than needing a human (or an LLM) to re-judge every note from scratch.

Four fields on every literature/atomic/deep-research note:

## `source-credibility`

The primary filtering property. Three values:

| Value | Meaning |
|---|---|
| `established` | Can be relied on without corroboration - peer-reviewed research, official standards/specs, vendor documentation about their own product, published books from reputable publishers, systematic reviews. |
| `informed` | Reliable but benefits from corroboration for high-stakes decisions - well-known industry blogs, talks by recognised experts, company engineering blogs, encyclopedias, preprints. |
| `exploratory` | Interesting for ideas but needs corroboration before acting on - personal blogs, opinion pieces, social media, forum answers, unverified AI-generated output. |

## `evaluation-method`

Records how the credibility verdict was reached - not a second verdict, the reasoning behind the first one.

| Value | Use for |
|---|---|
| `craap` | Slow, structurally-trustworthy sources worth a per-source audit: papers, books, standards, research reports, encyclopedias. |
| `sift` | Fast, high-volume web content that can't be trusted to describe itself: blog posts, social media, forum answers, YouTube, podcasts. |
| `modified-craap` | The source itself is AI-generated (a deep-research artifact, AI research synthesis) - no human author behind the content, so authority signals are absent and citations are assumed fabricated until verified. |
| `internal-exempt` | First-person or internal sources (meetings, decisions, observations) - not internet information, exempt from trust filtering. |

## `verification-status`

Whether claims were actually checked, not just cited.

| Value | Meaning |
|---|---|
| `unverified` | Claims not checked. Default for wholesale AI-generated content. |
| `source-traceable` | The source is linked and citable, but claims haven't been independently corroborated. Default for most external notes. |
| `claims-verified` | Claims checked against the original or corroborated across sources. |

## `ai-assisted`

Whether AI wrote the note prose - two values, `none` (human wrote it) or `ai-summarised` (AI summarised a human-authored source; credibility still comes from the underlying source, not the AI).

## Default credibility mapping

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

## Filtering rules

When asked for a credibility-filtered view of the knowledge base:

- "Trusted sources" / "credible sources" -> include `established` and `informed`.
- "Authoritative sources" / "highly credible" -> `established` only.
- "Exclude opinion" / "ignore exploratory" -> exclude `exploratory`.

Notes with no `source-credibility` set are flagged as "credibility unmarked" - never silently included or excluded. Internal/first-person notes are implicitly trusted and exempt from this filtering entirely.
