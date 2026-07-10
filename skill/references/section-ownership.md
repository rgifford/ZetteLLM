# Section ownership (condensed)

Full detail: `../../docs/06-section-ownership.md`.

Before regenerating any existing note:
1. Read the current file.
2. Extract every human-owned section verbatim (callouts, `<!-- keep -->` blocks, anything explicitly marked human-owned in the template).
3. Regenerate the generated-owned sections from the updated source.
4. Re-append the human-owned sections at their original position.
5. Append (never rewrite) append-only entries.
6. Scaffold an empty human-owned section if one didn't exist yet - never skip it.
