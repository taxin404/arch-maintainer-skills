#!/usr/bin/env python3
"""Validate Agent Skills metadata and local Markdown links without dependencies."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
ERRORS: list[str] = []


def fail(message: str) -> None:
    ERRORS.append(message)


def validate_skill(skill_file: Path) -> None:
    directory = skill_file.parent.name
    text = skill_file.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        fail(f"{skill_file.relative_to(ROOT)}: missing YAML frontmatter")
        return

    end = text.find("\n---\n", 4)
    if end < 0:
        fail(f"{skill_file.relative_to(ROOT)}: unterminated YAML frontmatter")
        return

    frontmatter = text[4:end]
    body = text[end + 5 :].strip()
    if len(text.splitlines()) > 500:
        fail(f"{skill_file.relative_to(ROOT)}: SKILL.md exceeds the 500-line recommendation")
    name_matches = re.findall(r"(?m)^name:\s*(.*?)\s*$", frontmatter)
    desc_matches = re.findall(r"(?m)^description:\s*(.*?)\s*$", frontmatter)
    if len(name_matches) > 1:
        fail(f"{skill_file.relative_to(ROOT)}: duplicate name fields")
    if len(desc_matches) > 1:
        fail(f"{skill_file.relative_to(ROOT)}: duplicate description fields")
    name_match = re.search(r"(?m)^name:\s*(.*?)\s*$", frontmatter)
    desc_match = re.search(r"(?m)^description:\s*(.*?)\s*$", frontmatter)

    if not name_match:
        fail(f"{skill_file.relative_to(ROOT)}: missing name field")
    else:
        name = name_match.group(1)
        if not 1 <= len(name) <= 64 or not NAME_RE.fullmatch(name):
            fail(f"{skill_file.relative_to(ROOT)}: invalid Agent Skills name {name!r}")
        if name != directory:
            fail(f"{skill_file.relative_to(ROOT)}: name {name!r} does not match directory {directory!r}")

    if not desc_match:
        fail(f"{skill_file.relative_to(ROOT)}: missing description field")
    else:
        raw_description = desc_match.group(1)
        try:
            description = json.loads(raw_description)
        except json.JSONDecodeError:
            fail(
                f"{skill_file.relative_to(ROOT)}: quote description as a YAML-compatible "
                "double-quoted string"
            )
        else:
            if not isinstance(description, str) or not 1 <= len(description) <= 1024:
                fail(f"{skill_file.relative_to(ROOT)}: description must be 1-1024 characters")

    if not body:
        fail(f"{skill_file.relative_to(ROOT)}: Markdown body is empty")


def validate_links(markdown_file: Path) -> None:
    text = markdown_file.read_text(encoding="utf-8")
    for raw_target in LINK_RE.findall(text):
        target = raw_target.strip()
        if not target or target.startswith(("#", "http://", "https://", "mailto:", "tel:")):
            continue
        target = target.split("#", 1)[0].split("?", 1)[0]
        if not target:
            continue
        resolved = (markdown_file.parent / target).resolve()
        if not resolved.exists():
            fail(f"{markdown_file.relative_to(ROOT)}: broken local link {raw_target!r}")


def main() -> int:
    skill_files = sorted(ROOT.glob("*/SKILL.md"))
    if not skill_files:
        fail("no top-level skill directories containing SKILL.md were found")

    for skill_file in skill_files:
        validate_skill(skill_file)

    markdown_files = sorted(ROOT.rglob("*.md"))
    for markdown_file in markdown_files:
        validate_links(markdown_file)

    if ERRORS:
        for error in ERRORS:
            print(f"ERROR: {error}", file=sys.stderr)
        print(f"Validation failed with {len(ERRORS)} error(s).", file=sys.stderr)
        return 1

    print(f"Validated {len(skill_files)} skills and local links in {len(markdown_files)} Markdown files.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
