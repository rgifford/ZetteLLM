# ZetteLLM - Agent Instructions

ZetteLLM is a portable knowledge-synthesis methodology package (three core note types plus credibility scoring, a deep-research safeguard, and a validation rubric), distributed as a spec (`README.md`), a portable `agentskills.io` skill (`skill/zettellm/`, including its own copy of the templates), a JSON Schema, harness-agnostic prompts, and integration bootstraps.

This file is for any agent (human or AI) working *on* this repo - contributing, extending, or maintaining it. It is not part of the methodology package itself.

## Repo layout

| Path | Role |
|---|---|
| `README.md` | The full methodology spec (concepts, workflow, credibility, adopting, validation, section ownership, answering) plus the pitch and repo map - source of truth for every rule and convention |
| `schemas/frontmatter.schema.json` | Machine-checkable schema for all six note types |
| `schemas/test_schema.py` + `schemas/test_fixtures/` | The schema's validation test |
| `skill/zettellm/` | The portable, fully self-contained skill package - `SKILL.md` (`name: zettellm`, matching the agentskills.io spec's folder-name-matches-name-field rule), `templates/` (the six note-type templates, single canonical copy), `references/` (condensed, standalone conceptual/procedural guides - no dependency on anything outside `skill/zettellm/`) |
| `prompts/` | The same workflows as plain prose, for hosts with no skills mechanism |
| `integrations/` | Six per-system bootstrap docs |
| `examples/` | Two worked, self-contained pipelines |
| `scripts/check_links.py` | Repo-wide cross-reference and note-type-coverage check |

## Ground rules

- **No em dashes or en dashes** anywhere in authored prose. Use hyphens or rewrite the sentence.
- **No PARA vault paths, no Canva or personal-vault content.** This package was extracted from a private vault and fully genericised - it must stay that way. Don't reintroduce vault-specific assumptions.
- **The credibility vocabulary is fixed.** `source-credibility` (`established`/`informed`/`exploratory`), `evaluation-method` (`craap`/`sift`/`modified-craap`/`internal-exempt`), `verification-status` (`unverified`/`source-traceable`/`claims-verified`), `ai-assisted` (`none`/`ai-summarised`) - these exact names and enum values are shared across the Credibility section of `README.md`, every template in `skill/zettellm/templates/`, the schema, and `skill/zettellm/references/credibility-conventions.md`. If you rename or extend one, update all four together.
- **`skill/zettellm/` must stay fully self-contained.** Nothing under it may reference `README.md` or any other path outside `skill/zettellm/` - it has to work as a standalone copy dropped into another host's skills directory. `skill/zettellm/references/*.md` are condensed but complete: they carry the same operational content as the matching section of `README.md`, not just a pointer to it.
- **Every note type needs two-way coverage**: a template in `skill/zettellm/templates/` and an entry in `schemas/frontmatter.schema.json`'s `type` enum (with its conditional `required` block if it has type-specific fields). Adding a seventh note type means touching both.
- **`README.md` is the source of truth; `skill/zettellm/templates/`, `skill/zettellm/references/`, and `prompts/` are condensed derivatives.** When a rule changes, update `README.md` first, then propagate to whichever of `skill/zettellm/templates/`, `skill/zettellm/references/`, and `prompts/` restate it.
- **The skill's `name:` frontmatter field must match its parent directory name**, per the agentskills.io spec (`skill/zettellm/SKILL.md` has `name: zettellm`). If you ever add a second skill under `skill/`, its folder name and `name:` field must match each other the same way.

## Before considering a change done

Run both checks from the repo root:

```bash
python3 schemas/test_schema.py
python3 scripts/check_links.py
```

`test_schema.py` needs `pip3 install jsonschema pyyaml` once. It must exit 0 with six `PASS (valid as expected)` lines and one `PASS (invalid as expected)` line.

`check_links.py` is expected to report a small, known set of false positives - template fill-in-the-blank placeholders (e.g. `[[Note 1]]`, `[[Source Note]]`) and syntax-illustration metavariables (e.g. `contradicts [[X]]` inside prose documenting the relationship-language convention). These are not bugs; don't edit the script or the templates to force a clean exit. Treat any *new* finding as a real one until you've confirmed otherwise the same way - by checking whether a colliding file genuinely should exist.

## Section ownership when regenerating content

If you're regenerating a file's content (not hand-editing), follow the generated-owned / human-owned / append-only convention in the Section ownership section of `README.md` - don't silently overwrite a section a human has annotated.

## License

MIT - see `LICENSE`. Contributions are accepted under the same license.
