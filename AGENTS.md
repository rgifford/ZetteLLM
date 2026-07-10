# ZetteLLM - Agent Instructions

ZetteLLM is a portable knowledge-synthesis methodology package (three core note types plus credibility scoring, a deep-research safeguard, and a validation rubric), distributed as a spec (`docs/`), templates, a JSON Schema, a portable `agentskills.io` skill, harness-agnostic prompts, and integration bootstraps. See `README.md` for the pitch and repo map.

This file is for any agent (human or AI) working *on* this repo - contributing, extending, or maintaining it. It is not part of the methodology package itself.

## Repo layout

| Path | Role |
|---|---|
| `docs/` | The full methodology spec - source of truth for every rule and convention |
| `templates/` | The six note-type templates, one file each |
| `schemas/frontmatter.schema.json` | Machine-checkable schema for all six note types |
| `schemas/test_schema.py` + `schemas/test_fixtures/` | The schema's validation test |
| `skill/` | The portable skill package - `SKILL.md` + `references/` (condensed copies of `docs/`/`templates/`) |
| `prompts/` | The same workflows as plain prose, for hosts with no skills mechanism |
| `integrations/` | Six per-system bootstrap docs |
| `examples/` | Two worked, self-contained pipelines |
| `scripts/check_links.py` | Repo-wide cross-reference and note-type-coverage check |

## Ground rules

- **No em dashes or en dashes** anywhere in authored prose. Use hyphens or rewrite the sentence.
- **No PARA vault paths, no Canva or personal-vault content.** This package was extracted from a private vault and fully genericised - it must stay that way. Don't reintroduce vault-specific assumptions.
- **The credibility vocabulary is fixed.** `source-credibility` (`established`/`informed`/`exploratory`), `evaluation-method` (`craap`/`sift`/`modified-craap`/`internal-exempt`), `verification-status` (`unverified`/`source-traceable`/`claims-verified`), `ai-assisted` (`none`/`ai-summarised`) - these exact names and enum values are shared across `docs/03-credibility.md`, every template, the schema, and `skill/references/credibility-conventions.md`. If you rename or extend one, update all four together.
- **`skill/references/{moc,literature-note,atomic-note,decision-note,procedure-note,deep-research-note}.md` are deliberate verbatim copies of the matching files in `templates/`.** The duplication is intentional - `skill/` must be self-contained enough to copy out of this repo alone into a host system's skills directory. If you change a template, re-copy it into `skill/references/`; don't let them drift.
- **Every note type needs three-way coverage**: a template in `templates/`, a copy in `skill/references/`, and an entry in `schemas/frontmatter.schema.json`'s `type` enum (with its conditional `required` block if it has type-specific fields). Adding a seventh note type means touching all three.
- **`docs/` is the source of truth; `skill/references/` and `prompts/` are condensed derivatives.** When a rule changes, update the `docs/` file first, then propagate to whichever of `skill/references/`, `prompts/`, and `templates/` restate it.

## Before considering a change done

Run both checks from the repo root:

```bash
python3 schemas/test_schema.py
python3 scripts/check_links.py
```

`test_schema.py` needs `pip3 install jsonschema pyyaml` once. It must exit 0 with six `PASS (valid as expected)` lines and one `PASS (invalid as expected)` line.

`check_links.py` is expected to report a small, known set of false positives - template fill-in-the-blank placeholders (e.g. `[[Note 1]]`, `[[Source Note]]`) and syntax-illustration metavariables (e.g. `contradicts [[X]]` inside prose documenting the relationship-language convention). These are not bugs; don't edit the script or the templates to force a clean exit. Treat any *new* finding as a real one until you've confirmed otherwise the same way - by checking whether a colliding file genuinely should exist.

## Section ownership when editing docs

If you're regenerating a file's content (not hand-editing), follow the generated-owned / human-owned / append-only convention in `docs/06-section-ownership.md` - don't silently overwrite a section a human has annotated.

## License

MIT - see `LICENSE`. Contributions are accepted under the same license.
