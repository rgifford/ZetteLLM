"""Repo-wide consistency check: every markdown-style [[wikilink]] and every
relative-path reference in backticks resolves to a real file. Dogfoods this
package's own Tier 1 validation logic against its own content.
"""
import glob
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def all_md_files():
    return [
        f for f in glob.glob(os.path.join(ROOT, "**", "*.md"), recursive=True)
        if "/.git/" not in f
    ]


def stems_and_paths(files):
    stems = set()
    for f in files:
        stems.add(os.path.splitext(os.path.basename(f))[0])
    return stems


def check_wikilinks(files, stems):
    link_re = re.compile(r"\[\[([^\]|#]+)")
    broken = []
    for f in files:
        text = open(f, encoding="utf-8").read()
        for m in link_re.finditer(text):
            target = m.group(1).strip()
            if target not in stems:
                broken.append((f, target))
    return broken


def check_relative_paths(files):
    # Look for backtick-quoted paths like `docs/03-credibility.md` or `skill/references/moc.md`
    path_re = re.compile(r"`((?:docs|templates|schemas|skill|prompts|integrations|examples)/[A-Za-z0-9_./-]+\.(?:md|json|py))`")
    broken = []
    for f in files:
        text = open(f, encoding="utf-8").read()
        for m in path_re.finditer(text):
            rel = m.group(1)
            if not os.path.isfile(os.path.join(ROOT, rel)):
                broken.append((f, rel))
    return broken


def check_note_type_coverage():
    note_types = [
        "moc",
        "literature-note",
        "atomic-note",
        "decision-note",
        "procedure-note",
        "deep-research-note",
    ]
    missing = []
    for nt in note_types:
        template_path = os.path.join(ROOT, "templates", f"{nt}.md")
        skill_ref_path = os.path.join(ROOT, "skill", "references", f"{nt}.md")
        if not os.path.isfile(template_path):
            missing.append(f"templates/{nt}.md")
        if not os.path.isfile(skill_ref_path):
            missing.append(f"skill/references/{nt}.md")
    return missing


def main() -> int:
    files = all_md_files()
    stems = stems_and_paths(files)

    broken_wikilinks = check_wikilinks(files, stems)
    broken_paths = check_relative_paths(files)
    missing_coverage = check_note_type_coverage()

    ok = True

    if broken_wikilinks:
        ok = False
        print("BROKEN WIKILINKS:")
        for f, t in broken_wikilinks:
            print(f"  {os.path.relpath(f, ROOT)} -> [[{t}]]")

    if broken_paths:
        ok = False
        print("BROKEN RELATIVE-PATH REFERENCES:")
        for f, p in broken_paths:
            print(f"  {os.path.relpath(f, ROOT)} -> `{p}`")

    if missing_coverage:
        ok = False
        print("MISSING NOTE-TYPE COVERAGE:")
        for m in missing_coverage:
            print(f"  {m}")

    if ok:
        print(f"Checked {len(files)} markdown files.")
        print("All wikilinks resolve, all relative-path references resolve, all six note types have template + skill-reference coverage.")
        return 0
    return 1


if __name__ == "__main__":
    sys.exit(main())
