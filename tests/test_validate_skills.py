"""Tests for scripts/validate_skills.py (unittest, temp dirs only)."""

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import validate_skills  # noqa: E402

VALID_SKILL = """---
name: demo-skill
description: A demo skill used only for validation tests in this repository.
---

# Demo Skill

## When to use
When testing.

## Inputs
- something

## Workflow
1. Do the thing.

## Output format
Text.

## Quality rules
- Be good.

## Example
Input -> output.
"""


def write_skill(root: Path, folder: str, content: str) -> Path:
    skill_dir = root / folder
    skill_dir.mkdir(parents=True)
    (skill_dir / "SKILL.md").write_text(content, encoding="utf-8")
    return skill_dir


class ValidateSkillsTest(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.skills_dir = Path(self._tmp.name) / "skills"
        self.skills_dir.mkdir()

    def tearDown(self):
        self._tmp.cleanup()

    def test_valid_skill_passes(self):
        write_skill(self.skills_dir, "demo-skill", VALID_SKILL)
        self.assertEqual(validate_skills.validate_skills_dir(self.skills_dir), [])
        self.assertEqual(validate_skills.main([str(self.skills_dir)]), 0)

    def test_name_mismatch_fails(self):
        write_skill(
            self.skills_dir,
            "other-folder",
            VALID_SKILL,  # frontmatter name is demo-skill
        )
        problems = validate_skills.validate_skills_dir(self.skills_dir)
        self.assertTrue(any("does not match folder name" in p for p in problems))
        self.assertEqual(validate_skills.main([str(self.skills_dir)]), 1)

    def test_missing_frontmatter_fails(self):
        write_skill(self.skills_dir, "demo-skill", "# No frontmatter\n\n## When to use\n")
        problems = validate_skills.validate_skills_dir(self.skills_dir)
        self.assertTrue(any("frontmatter" in p for p in problems))

    def test_missing_description_fails(self):
        content = VALID_SKILL.replace(
            "description: A demo skill used only for validation tests in this repository.\n",
            "",
        )
        write_skill(self.skills_dir, "demo-skill", content)
        problems = validate_skills.validate_skills_dir(self.skills_dir)
        self.assertTrue(any("missing 'description'" in p for p in problems))

    def test_short_description_fails(self):
        content = VALID_SKILL.replace(
            "A demo skill used only for validation tests in this repository.",
            "Too short.",
        )
        write_skill(self.skills_dir, "demo-skill", content)
        problems = validate_skills.validate_skills_dir(self.skills_dir)
        self.assertTrue(any("too short" in p for p in problems))

    def test_missing_section_fails(self):
        content = VALID_SKILL.replace("## Quality rules\n- Be good.\n", "")
        write_skill(self.skills_dir, "demo-skill", content)
        problems = validate_skills.validate_skills_dir(self.skills_dir)
        self.assertTrue(any("Quality rules" in p for p in problems))

    def test_missing_skill_file_fails(self):
        (self.skills_dir / "empty-skill").mkdir()
        problems = validate_skills.validate_skills_dir(self.skills_dir)
        self.assertTrue(any("missing SKILL.md" in p for p in problems))

    def test_missing_skills_dir_fails(self):
        problems = validate_skills.validate_skills_dir(Path(self._tmp.name) / "nope")
        self.assertEqual(len(problems), 1)
        self.assertEqual(validate_skills.main([str(Path(self._tmp.name) / "nope")]), 1)

    def test_empty_skills_dir_fails(self):
        problems = validate_skills.validate_skills_dir(self.skills_dir)
        self.assertTrue(any("no skill folders" in p for p in problems))

    def test_parse_frontmatter(self):
        fields = validate_skills.parse_frontmatter(VALID_SKILL)
        self.assertEqual(fields["name"], "demo-skill")
        self.assertIsNone(validate_skills.parse_frontmatter("# no frontmatter"))
        self.assertIsNone(validate_skills.parse_frontmatter("---\nname: x\n"))


if __name__ == "__main__":
    unittest.main()
