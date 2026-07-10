---
type: atomic-note
title: "Per-Evidence Confidence Scoring Goes Beyond Per-Note Credibility"
aliases: ["Per Evidence Confidence Scoring Goes Beyond Per Note Credibility"]
created: "2026-07-10"
source: "Memory-Wiki-Plugin-Documentation"
source-credibility: established
evaluation-method: craap
verification-status: source-traceable
tags: [ai-tooling, evidence-tracking]
structure-note: "AI-Knowledge-Tools-MOC"
---

# Per-Evidence Confidence Scoring Goes Beyond Per-Note Credibility

## Summary

Some agent-tooling knowledge systems attach a confidence score to each individual piece of evidence backing a claim, rather than one credibility value for the note as a whole - a more granular model than a single `source-credibility` field can express.

## Detail

This is a genuine architectural step beyond a flat per-note credibility field: a claim can be well-supported by one strong piece of evidence and one weak one, and a per-evidence scheme can represent that mix directly, where a single per-note field has to collapse it into one value.

## Source

- Source: [[Memory-Wiki-Plugin-Documentation]]

## Related

- [[Markdown-Frontmatter-Not-Vector-Stores-Distinguishes-Zettelkasten-Style-Agent-Tools]]
