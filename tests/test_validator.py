#!/usr/bin/env python3
"""Unit tests for scripts/validate-skills.py."""

from __future__ import annotations

import importlib.util
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "validate-skills.py"
SPEC = importlib.util.spec_from_file_location("validate_skills", SCRIPT)
assert SPEC and SPEC.loader
validator = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(validator)


class SkillValidatorTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        validator.ROOT = self.root
        validator.ERRORS.clear()

    def tearDown(self) -> None:
        self.temp.cleanup()
        validator.ERRORS.clear()

    def make_skill(self, name: str = "example-skill", frontmatter: str | None = None,
                   body: str = "# Example\n") -> Path:
        directory = self.root / name
        directory.mkdir(parents=True)
        path = directory / "SKILL.md"
        if frontmatter is None:
            frontmatter = (
                "---\n"
                f"name: {name}\n"
                'description: "A useful example skill."\n'
                "---\n"
            )
        path.write_text(frontmatter + body, encoding="utf-8")
        return path

    def test_valid_skill(self) -> None:
        validator.validate_skill(self.make_skill())
        self.assertEqual(validator.ERRORS, [])


    def test_unterminated_frontmatter_is_rejected(self) -> None:
        self.make_skill(frontmatter=(
            "---\nname: example-skill\ndescription: 'Valid description'\n"
        ))
        validator.validate_skill(self.root / "example-skill" / "SKILL.md")
        self.assertTrue(any("unterminated YAML frontmatter" in e for e in validator.ERRORS))

    def test_malformed_frontmatter_line_is_rejected(self) -> None:
        self.make_skill(frontmatter=(
            "---\nname: example-skill\nnot a valid field\n"
            "description: 'Valid description'\n---\n"
        ))
        validator.validate_skill(self.root / "example-skill" / "SKILL.md")
        self.assertTrue(any("invalid frontmatter syntax" in e for e in validator.ERRORS))

    def test_single_quoted_description(self) -> None:
        frontmatter = (
            "---\nname: example-skill\n"
            "description: 'It''s useful; it works.'\n---\n"
        )
        validator.validate_skill(self.make_skill(frontmatter=frontmatter))
        self.assertEqual(validator.ERRORS, [])

    def test_folded_description(self) -> None:
        frontmatter = (
            "---\nname: example-skill\ndescription: >-\n"
            "  A useful skill that\n  spans two lines.\n---\n"
        )
        validator.validate_skill(self.make_skill(frontmatter=frontmatter))
        self.assertEqual(validator.ERRORS, [])

    def test_duplicate_fields_are_rejected(self) -> None:
        frontmatter = (
            "---\nname: example-skill\nname: other-skill\n"
            'description: "Valid description"\n---\n'
        )
        validator.validate_skill(self.make_skill(frontmatter=frontmatter))
        self.assertTrue(any("duplicate frontmatter field" in e for e in validator.ERRORS))

    def test_directory_name_must_match_skill_name(self) -> None:
        self.make_skill(frontmatter=(
            "---\nname: other-skill\ndescription: 'Valid description'\n---\n"
        ))
        validator.validate_skill(self.root / "example-skill" / "SKILL.md")
        self.assertTrue(any("does not match directory" in e for e in validator.ERRORS))

    def test_metadata_must_be_a_mapping(self) -> None:
        self.make_skill(frontmatter=(
            "---\nname: example-skill\ndescription: 'Valid description'\n"
            "metadata: invalid\n---\n"
        ))
        validator.validate_skill(self.root / "example-skill" / "SKILL.md")
        self.assertTrue(any("metadata must be a YAML mapping" in e for e in validator.ERRORS))


    def test_metadata_numeric_values_are_rejected(self) -> None:
        self.make_skill(frontmatter=(
            "---\nname: example-skill\ndescription: 'Valid description'\n"
            "metadata:\n  version: 2\n---\n"
        ))
        validator.validate_skill(self.root / "example-skill" / "SKILL.md")
        self.assertTrue(any("plain YAML boolean/number is not a string" in e for e in validator.ERRORS))


    def test_metadata_float_values_are_rejected(self) -> None:
        self.make_skill(frontmatter=(
            "---\nname: example-skill\ndescription: 'Valid description'\n"
            "metadata:\n  version: 1.25\n---\n"
        ))
        validator.validate_skill(self.root / "example-skill" / "SKILL.md")
        self.assertTrue(any("plain YAML boolean/number is not a string" in e for e in validator.ERRORS))

    def test_quoted_numeric_metadata_value_is_accepted(self) -> None:
        self.make_skill(frontmatter=(
            "---\nname: example-skill\ndescription: 'Valid description'\n"
            'metadata:\n  version: "2"\n---\n'
        ))
        validator.validate_skill(self.root / "example-skill" / "SKILL.md")
        self.assertEqual(validator.ERRORS, [])

    def test_metadata_null_values_are_rejected(self) -> None:
        self.make_skill(frontmatter=(
            "---\nname: example-skill\ndescription: 'Valid description'\n"
            "metadata:\n  author: null\n---\n"
        ))
        validator.validate_skill(self.root / "example-skill" / "SKILL.md")
        self.assertTrue(any("YAML null is not a string" in e for e in validator.ERRORS))

    def test_empty_metadata_mapping_must_be_explicit(self) -> None:
        self.make_skill(frontmatter=(
            "---\nname: example-skill\ndescription: 'Valid description'\n"
            "metadata:\n---\n"
        ))
        validator.validate_skill(self.root / "example-skill" / "SKILL.md")
        self.assertTrue(any("metadata must be a YAML mapping" in e for e in validator.ERRORS))

    def test_explicit_empty_metadata_mapping_is_accepted(self) -> None:
        self.make_skill(frontmatter=(
            "---\nname: example-skill\ndescription: 'Valid description'\n"
            "metadata: {}\n---\n"
        ))
        validator.validate_skill(self.root / "example-skill" / "SKILL.md")
        self.assertEqual(validator.ERRORS, [])

    def test_broken_local_link_is_reported(self) -> None:
        path = self.root / "README.md"
        path.write_text("[missing](does-not-exist.md)\n", encoding="utf-8")
        validator.validate_links(path)
        self.assertTrue(any("broken local link" in e for e in validator.ERRORS))

    def test_link_cannot_escape_repository(self) -> None:
        path = self.root / "README.md"
        path.write_text("[outside](../outside.md)\n", encoding="utf-8")
        validator.validate_links(path)
        self.assertTrue(any("escapes repository" in e for e in validator.ERRORS))


    def test_reference_style_local_link_is_checked(self) -> None:
        (self.root / "docs").mkdir()
        (self.root / "docs" / "guide.md").write_text("# Guide\n", encoding="utf-8")
        path = self.root / "README.md"
        path.write_text(
            "[guide][docs-reference]\n\n[docs-reference]: docs/guide.md \"Guide\"\n",
            encoding="utf-8",
        )
        validator.validate_links(path)
        self.assertEqual(validator.ERRORS, [])

    def test_broken_reference_definition_is_reported(self) -> None:
        path = self.root / "README.md"
        path.write_text("[guide]: docs/missing.md\n", encoding="utf-8")
        validator.validate_links(path)
        self.assertTrue(any("broken local link" in e for e in validator.ERRORS))

    def test_inline_link_with_balanced_parentheses_is_checked(self) -> None:
        (self.root / "guide_(advanced).md").write_text("# Guide\n", encoding="utf-8")
        path = self.root / "README.md"
        path.write_text("[guide](guide_(advanced).md)\n", encoding="utf-8")
        validator.validate_links(path)
        self.assertEqual(validator.ERRORS, [])

    def test_angle_destination_can_contain_spaces(self) -> None:
        (self.root / "guide with spaces.md").write_text("# Guide\n", encoding="utf-8")
        path = self.root / "README.md"
        path.write_text("[guide](<guide with spaces.md>)\n", encoding="utf-8")
        validator.validate_links(path)
        self.assertEqual(validator.ERRORS, [])

    def test_link_fragment_does_not_change_local_path_resolution(self) -> None:
        (self.root / "guide.md").write_text("# Guide\n", encoding="utf-8")
        path = self.root / "README.md"
        path.write_text("[guide](guide.md#guide)\n", encoding="utf-8")
        validator.validate_links(path)
        self.assertEqual(validator.ERRORS, [])

    def test_symlink_cannot_escape_repository(self) -> None:
        with tempfile.TemporaryDirectory() as outside:
            outside_file = Path(outside) / "secret.md"
            outside_file.write_text("# Outside\n", encoding="utf-8")
            (self.root / "escape.md").symlink_to(outside_file)
            path = self.root / "README.md"
            path.write_text("[outside](escape.md)\n", encoding="utf-8")
            validator.validate_links(path)
        self.assertTrue(any("escapes repository" in e for e in validator.ERRORS))


    def test_links_inside_inline_code_spans_are_ignored(self) -> None:
        path = self.root / "README.md"
        path.write_text(
            "Use the literal syntax `[missing](missing.md)` in this example.\n",
            encoding="utf-8",
        )
        validator.validate_links(path)
        self.assertEqual(validator.ERRORS, [])

    def test_links_inside_fenced_code_are_ignored(self) -> None:
        path = self.root / "README.md"
        path.write_text("Example:\n\n```md\n[missing](missing.md)\n```\n", encoding="utf-8")
        validator.validate_links(path)
        self.assertEqual(validator.ERRORS, [])


if __name__ == "__main__":
    unittest.main()
