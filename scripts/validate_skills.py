#!/usr/bin/env python3
"""Validate every skill in this repository.

Checks, for each ``skills/<name>/SKILL.md``:
  * YAML frontmatter exists and contains non-empty ``name`` and ``description``
  * the frontmatter ``name`` matches the folder name
  * required sections are present as level-2 headings
  * the description is long enough to be a useful trigger (>= 40 chars)

Usage:
    python3 scripts/validate_skills.py [skills_dir]

``skills_dir`` defaults to the ``skills/`` folder next to this repo's root.
Exits 0 when everything is valid, 1 when any problem is found.
Standard library only — no dependencies.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

REQUIRED_SECTIONS = [
    "When to use",
    "Inputs",
    "Workflow",
    "Output format",
    "Quality rules",
    "Example",
]

MIN_DESCRIPTION_LENGTH = 40


def parse_frontmatter(text: str) -> dict[str, str] | None:
    """Return frontmatter key/value pairs, or None if there is no frontmatter.

    Handles the simple ``key: value`` subset used by SKILL.md files
    (single-line values, optionally quoted).
    """
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None
    fields: dict[str, str] = {}
    for line in lines[1:]:
        if line.strip() == "---":
            return fields
        match = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", line)
        if match:
            value = match.group(2).strip().strip('"').strip("'")
            fields[match.group(1)] = value
    return None  # opening --- without a closing ---


def validate_skill(skill_dir: Path) -> list[str]:
    """Return a list of problems for one skill folder (empty = valid)."""
    problems: list[str] = []
    skill_file = skill_dir / "SKILL.md"
    if not skill_file.is_file():
        return [f"{skill_dir.name}: missing SKILL.md"]

    text = skill_file.read_text(encoding="utf-8")

    frontmatter = parse_frontmatter(text)
    if frontmatter is None:
        problems.append(f"{skill_dir.name}: missing or unclosed YAML frontmatter")
        frontmatter = {}

    name = frontmatter.get("name", "")
    if not name:
        problems.append(f"{skill_dir.name}: frontmatter is missing 'name'")
    elif name != skill_dir.name:
        problems.append(
            f"{skill_dir.name}: frontmatter name '{name}' does not match folder name"
        )

    description = frontmatter.get("description", "")
    if not description:
        problems.append(f"{skill_dir.name}: frontmatter is missing 'description'")
    elif len(description) < MIN_DESCRIPTION_LENGTH:
        problems.append(
            f"{skill_dir.name}: description is too short "
            f"({len(description)} chars, minimum {MIN_DESCRIPTION_LENGTH})"
        )

    headings = {
        match.group(1).strip()
        for match in re.finditer(r"^##\s+(.+?)\s*$", text, flags=re.MULTILINE)
    }
    for section in REQUIRED_SECTIONS:
        if section not in headings:
            problems.append(f"{skill_dir.name}: missing required section '## {section}'")

    return problems


def validate_skills_dir(skills_dir: Path) -> list[str]:
    """Validate every skill folder inside ``skills_dir``."""
    if not skills_dir.is_dir():
        return [f"skills directory not found: {skills_dir}"]
    skill_dirs = sorted(p for p in skills_dir.iterdir() if p.is_dir())
    if not skill_dirs:
        return [f"no skill folders found in {skills_dir}"]
    problems: list[str] = []
    for skill_dir in skill_dirs:
        problems.extend(validate_skill(skill_dir))
    return problems


def main(argv: list[str] | None = None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    if argv:
        skills_dir = Path(argv[0])
    else:
        skills_dir = Path(__file__).resolve().parent.parent / "skills"

    problems = validate_skills_dir(skills_dir)
    if problems:
        print(f"Validation FAILED for {skills_dir}:")
        for problem in problems:
            print(f"  - {problem}")
        return 1

    count = sum(1 for p in skills_dir.iterdir() if p.is_dir())
    print(f"OK: {count} skill(s) in {skills_dir} are valid.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
