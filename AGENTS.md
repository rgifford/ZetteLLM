# ZetteLLM - Agent Instructions

ZetteLLM is a portable knowledge-synthesis methodology package (three core note types plus credibility scoring, a deep-research safeguard, and a validation rubric), distributed as a spec (`README.md`) and a portable `agentskills.io` skill (`skill/zettellm/`, including its own copy of the templates).

This file is for any agent (human or AI) working *on* this repo - contributing, extending, or maintaining it. It is not part of the methodology package itself.

## Repo layout

| Path | Role |
|---|---|
| `README.md` | The full methodology spec (concepts, workflow, credibility, adopting, validation, section ownership, answering) plus the pitch and repo map - source of truth for every rule and convention |
| `skill/zettellm/` | The portable, fully self-contained skill package - `SKILL.md` (`name: zettellm`, matching the agentskills.io spec's folder-name-matches-name-field rule), `templates/` (the six note-type templates, single canonical copy), `references/` (condensed, standalone conceptual/procedural guides - no dependency on anything outside `skill/zettellm/`) |

## Ground rules

- **No em dashes or en dashes** anywhere in authored prose. Use hyphens or rewrite the sentence.
- **No PARA vault paths, no Canva or personal-vault content.** This package was extracted from a private vault and fully genericised - it must stay that way. Don't reintroduce vault-specific assumptions.
- **The credibility vocabulary is fixed.** `source-credibility` (`established`/`informed`/`exploratory`), `evaluation-method` (`craap`/`sift`/`modified-craap`/`internal-exempt`), `verification-status` (`unverified`/`source-traceable`/`claims-verified`), `ai-assisted` (`none`/`ai-summarised`) - these exact names and enum values are shared across the Credibility section of `README.md`, every template in `skill/zettellm/templates/`, and `skill/zettellm/references/credibility-conventions.md`. If you rename or extend one, update all three together.
- **`skill/zettellm/` must stay fully self-contained.** Nothing under it may reference `README.md` or any other path outside `skill/zettellm/` - it has to work as a standalone copy dropped into another host's skills directory. `skill/zettellm/references/*.md` are condensed but complete: they carry the same operational content as the matching section of `README.md`, not just a pointer to it.
- **Every note type needs a template in `skill/zettellm/templates/`.** Adding a seventh note type means adding its template there and its full spec in `README.md`.
- **`README.md` is the source of truth; `skill/zettellm/templates/` and `skill/zettellm/references/` are condensed derivatives.** When a rule changes, update `README.md` first, then propagate to whichever of `skill/zettellm/templates/` and `skill/zettellm/references/` restate it.
- **The skill's `name:` frontmatter field must match its parent directory name**, per the agentskills.io spec (`skill/zettellm/SKILL.md` has `name: zettellm`). If you ever add a second skill under `skill/`, its folder name and `name:` field must match each other the same way.

## Before considering a change done

There's no automated check in this repo - verify manually:

- Every `[[wikilink]]` you touched (in `README.md` or `skill/zettellm/`) still resolves to a real file, except the known, deliberate placeholders: template fill-in-the-blank text (e.g. `[[Note 1]]`, `[[Source Note]]`) and syntax-illustration metavariables (e.g. `contradicts [[X]]` inside prose documenting the relationship-language convention). Those are not bugs - don't "fix" them.
- Every cross-section reference you touched (e.g. "see the Validation section above") still points at a section that exists under that name.
- If you changed a note type's fields, `skill/zettellm/templates/<type>.md` and its spec in `README.md` still agree with each other.

## Section ownership when regenerating content

If you're regenerating a file's content (not hand-editing), follow the generated-owned / human-owned / append-only convention in the Section ownership section of `README.md` - don't silently overwrite a section a human has annotated.

## License

MIT - see `LICENSE`. Contributions are accepted under the same license.
