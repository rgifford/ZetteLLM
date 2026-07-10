# Validate (full health check)

The Tier 2 pass from the Validation section of `README.md`. Not run automatically - invoke this on demand, or periodically (e.g. weekly).

## Scope

By default, checks the whole knowledge base. If a scope is given (a specific structure note, a specific folder, a specific check type), restrict to that.

## Checks

Run in order, skip any the caller has scoped out:

1. **Orphan pages** - list every note with no inbound links from anywhere in the base.
2. **Missing backlinks** - sample 20-30 notes (prioritise recently modified); for each, check whether the notes it links to link back.
3. **Empty or missing structural fields** - missing structure-note field, missing `source-credibility` where required, empty Related/Detail sections.
4. **Currency/aging** - apply the signal hierarchy from the Validation section of `README.md` (deprecation language > draft markers > successor link > newer-same-topic-note > recency alone). Age alone only earns an `aging` flag, never a demotion.
5. **Structure-note consistency** - every note a structure note links to actually exists as a file; every note claiming membership in a structure note is actually listed there.
6. **Contradiction detection** - expensive; skip by default, run only when explicitly requested ("deep validate" / "check for contradictions").
7. **Unresolvable wikilinks and missing aliases** - build a resolver set of every note's filename/slug plus every declared alias; flag any cross-reference whose target matches neither.

## Output format

```markdown
## Validation Report - {{date}}

**Scope**: [whole base / specific structure note / specific folder]
**Notes scanned**: {{count}}

### Summary

| Check | Issues | Severity |
|-------|--------|----------|
| Orphan pages | N | Medium |
| Missing backlinks | N | Low |
| Empty structural fields | N | Low |
| Currency/aging | N | Variable |
| Structure-note consistency | N | Medium |
| Unresolvable references | N | High |
| Contradictions | N / skipped | High |

### {{Check name}} (N found)

| Note | Detail |
|------|--------|

### Recommended Actions

1. **Quick wins** (a few minutes each):
2. **Medium effort**:
3. **Deep review needed**:
```

## Fixing issues

After presenting the report, apply fixes only on request:

- "Fix all quick wins" - apply Low-severity fixes automatically.
- "Fix [specific issue]" - apply that one.
- "Just the report" - present without fixing (default if not specified).

Present a change plan before making any edits.

## If the host has its own lint/health-check mechanism

Extend it with the checks above rather than running a second, parallel validation pass - see the relevant `integrations/*.md` file.
