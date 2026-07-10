"""Validate the fixture frontmatter blocks against frontmatter.schema.json.

Requires: pip install jsonschema pyyaml
"""
import json
import sys
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator, ValidationError

SCHEMA_PATH = Path(__file__).parent / "frontmatter.schema.json"
FIXTURES_DIR = Path(__file__).parent / "test_fixtures"

VALID_FIXTURES = [
    "valid_atomic_note.yaml",
    "valid_literature_note.yaml",
    "valid_structure_note.yaml",
    "valid_decision_note.yaml",
    "valid_procedure_note.yaml",
    "valid_deep_research_note.yaml",
]

INVALID_FIXTURES = [
    "invalid_missing_credibility.yaml",
]


def main() -> int:
    schema = json.loads(SCHEMA_PATH.read_text())
    validator = Draft202012Validator(schema)

    failures = []

    for name in VALID_FIXTURES:
        data = yaml.safe_load((FIXTURES_DIR / name).read_text())
        errors = list(validator.iter_errors(data))
        if errors:
            failures.append(f"{name}: expected VALID but got errors: {[e.message for e in errors]}")
        else:
            print(f"PASS (valid as expected): {name}")

    for name in INVALID_FIXTURES:
        data = yaml.safe_load((FIXTURES_DIR / name).read_text())
        errors = list(validator.iter_errors(data))
        if not errors:
            failures.append(f"{name}: expected INVALID but schema accepted it")
        else:
            print(f"PASS (invalid as expected): {name} -> {errors[0].message}")

    if failures:
        print("\nFAILURES:")
        for f in failures:
            print(f" - {f}")
        return 1

    print("\nAll schema fixture checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
