#!/usr/bin/env python3
"""Validate Agent Skills metadata and repository-local Markdown links.

This intentionally supports the YAML subset used by Agent Skills frontmatter,
without adding a runtime dependency. It accepts quoted/plain scalars and YAML
literal/folded block scalars; it rejects unsupported frontmatter constructs
rather than silently misreading them.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
YAML_NUMBER_RE = re.compile(r"^[+-]?(?:[0-9][0-9_]*(?:\.[0-9_]*)?(?:[eE][+-]?[0-9][0-9_]*)?|0[xX][0-9a-fA-F_]+|0[oO][0-7_]+|0[bB][01_]+|\.[0-9][0-9_]*(?:[eE][+-]?[0-9][0-9_]*)?)$")
KEY_RE = re.compile(r"^([A-Za-z][A-Za-z0-9_-]*):(?:[ \t]*(.*))?$")
REFERENCE_DEFINITION_RE = re.compile(r"^[ \t]{0,3}\[[^\]\n]+\]:[ \t]*(.*)$")
ERRORS: list[str] = []


def fail(message: str) -> None:
    ERRORS.append(message)


def scalar_value(raw: str, location: str) -> str:
    """Decode a YAML scalar used by the supported frontmatter subset."""
    value = raw.strip()
    if value.startswith('"'):
        try:
            decoded = json.loads(value)
        except json.JSONDecodeError as exc:
            raise ValueError(f"invalid double-quoted scalar: {exc.msg}") from exc
        if not isinstance(decoded, str):
            raise ValueError("expected a string scalar")
        return decoded
    if value.startswith("'"):
        if len(value) < 2 or not value.endswith("'"):
            raise ValueError("unterminated single-quoted scalar")
        return value[1:-1].replace("''", "'")
    # YAML comments start with # when preceded by whitespace.
    value = re.sub(r"\s+#.*$", "", value).rstrip()
    if value == "":
        return ""
    if value in {"null", "Null", "NULL", "~"}:
        raise ValueError("YAML null is not a string; quote it if text is intended")
    if value.lower() in {"true", "false"} or YAML_NUMBER_RE.fullmatch(value):
        raise ValueError("plain YAML boolean/number is not a string; quote it if text is intended")
    if value.startswith(("[", "{", "&", "*", "!", "|", ">", "}", "]")):
        raise ValueError("unsupported YAML scalar syntax; use a quoted string")
    return value


def parse_frontmatter(frontmatter: str, location: str) -> dict[str, object]:
    """Parse the constrained frontmatter shape used by this repository."""
    lines = frontmatter.splitlines()
    fields: dict[str, object] = {}
    index = 0

    while index < len(lines):
        line = lines[index]
        index += 1
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if line[0].isspace():
            raise ValueError(f"unexpected indentation on frontmatter line {index}")
        match = KEY_RE.fullmatch(line)
        if not match:
            raise ValueError(f"invalid frontmatter syntax on line {index}")
        key, raw_value = match.group(1), (match.group(2) or "").strip()
        if key in fields:
            raise ValueError(f"duplicate frontmatter field {key!r}")

        if raw_value == "{}":
            fields[key] = {}
            continue

        if raw_value in {"|", "|-", "|+", ">", ">-", ">+"}:
            block: list[str] = []
            while index < len(lines) and (not lines[index].strip() or lines[index][0].isspace()):
                block.append(lines[index][2:] if lines[index].startswith("  ") else lines[index].lstrip())
                index += 1
            if raw_value.startswith(">"):
                fields[key] = " ".join(part.strip() for part in block).strip()
            else:
                fields[key] = "\n".join(block).strip()
            continue

        if not raw_value and key != "metadata":
            fields[key] = ""
            continue

        if not raw_value:
            # metadata is a mapping; an unpopulated key is YAML null, not {}.
            nested: dict[str, str] = {}
            while index < len(lines) and (not lines[index].strip() or lines[index][0].isspace()):
                nested_line = lines[index]
                index += 1
                if not nested_line.strip():
                    continue
                nested_match = re.fullmatch(r"  ([A-Za-z][A-Za-z0-9_-]*):[ \t]*(.*)", nested_line)
                if not nested_match:
                    raise ValueError(f"unsupported nested YAML syntax on line {index}")
                nested_key, nested_raw = nested_match.groups()
                if nested_key in nested:
                    raise ValueError(f"duplicate nested metadata field {nested_key!r}")
                if not nested_raw:
                    raise ValueError(f"metadata value {nested_key!r} must be a string scalar; quote an empty string explicitly")
                nested[nested_key] = scalar_value(nested_raw, location)
            fields[key] = nested if nested else None
            continue

        fields[key] = scalar_value(raw_value, location)

    return fields


def validate_skill(skill_file: Path) -> None:
    relative = skill_file.relative_to(ROOT)
    try:
        text = skill_file.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as exc:
        fail(f"{relative}: cannot read UTF-8 file: {exc}")
        return

    if text.startswith("\ufeff"):
        fail(f"{relative}: UTF-8 BOM is not allowed")
    normalized = text.replace("\r\n", "\n").replace("\r", "\n")
    if not normalized.startswith("---\n"):
        fail(f"{relative}: missing YAML frontmatter")
        return

    end = re.search(r"(?m)^---[ \t]*$", normalized[4:])
    if not end:
        fail(f"{relative}: unterminated YAML frontmatter")
        return
    frontmatter = normalized[4 : 4 + end.start()]
    body = normalized[4 + end.end() :].strip()

    if len(normalized.splitlines()) > 500:
        fail(f"{relative}: SKILL.md exceeds the 500-line recommendation")

    try:
        fields = parse_frontmatter(frontmatter, str(relative))
    except ValueError as exc:
        fail(f"{relative}: invalid frontmatter: {exc}")
        return

    name = fields.get("name")
    if not isinstance(name, str) or not 1 <= len(name) <= 64 or not NAME_RE.fullmatch(name):
        fail(f"{relative}: name must be 1-64 lowercase letters/digits separated by single hyphens")
    elif name != skill_file.parent.name:
        fail(f"{relative}: name {name!r} does not match directory {skill_file.parent.name!r}")

    description = fields.get("description")
    if not isinstance(description, str) or not 1 <= len(description) <= 1024:
        fail(f"{relative}: description must be a non-empty string of at most 1024 characters")

    compatibility = fields.get("compatibility")
    if compatibility is not None and (
        not isinstance(compatibility, str) or not 1 <= len(compatibility) <= 500
    ):
        fail(f"{relative}: compatibility must be a non-empty string of at most 500 characters")

    for optional_string in ("license", "allowed-tools"):
        value = fields.get(optional_string)
        if value is not None and (not isinstance(value, str) or not value.strip()):
            fail(f"{relative}: {optional_string} must be a non-empty string when provided")

    metadata = fields.get("metadata")
    if "metadata" in fields and not isinstance(metadata, dict):
        fail(f"{relative}: metadata must be a YAML mapping (use {{}} for an empty mapping)")

    if not body:
        fail(f"{relative}: Markdown body is empty")


def read_markdown_destination(text: str, start: int = 0) -> tuple[str, int]:
    """Read a Markdown link destination, including angle and balanced-paren forms."""
    index = start
    while index < len(text) and text[index].isspace():
        index += 1
    if index >= len(text):
        return "", index

    if text[index] == "<":
        end = index + 1
        while end < len(text) and text[end] not in ">\r\n":
            if text[end] == "\\" and end + 1 < len(text):
                end += 2
            else:
                end += 1
        if end >= len(text) or text[end] != ">":
            return "", end
        return text[index + 1 : end], end + 1

    destination_start = index
    parentheses = 0
    while index < len(text):
        char = text[index]
        if char == "\\" and index + 1 < len(text):
            index += 2
            continue
        if char == "(":
            parentheses += 1
        elif char == ")":
            if parentheses == 0:
                break
            parentheses -= 1
        elif char.isspace() and parentheses == 0:
            break
        index += 1

    return text[destination_start:index], index


def markdown_link_targets(content: str) -> list[str]:
    """Extract inline/image destinations and reference-definition destinations.

    This is a deliberately small link scanner, not a complete CommonMark parser.
    Local fragment identifiers are preserved but not validated because heading
    slug rules differ among Markdown renderers.
    """
    targets: list[str] = []

    # Inline links and images. Balanced parentheses allow destinations such as
    # docs/guide_(advanced).md; angle-bracket destinations may contain spaces.
    index = 0
    while index < len(content) - 1:
        if content[index] == "\\":
            index += 2
            continue
        if content.startswith("](", index):
            destination, end = read_markdown_destination(content, index + 2)
            if destination:
                targets.append(destination)
            index = max(end, index + 2)
        else:
            index += 1

    # Reference-style definitions: [guide]: references/guide.md "Optional title"
    for line in content.splitlines():
        match = REFERENCE_DEFINITION_RE.match(line)
        if not match:
            continue
        destination, _ = read_markdown_destination(match.group(1))
        if destination:
            targets.append(destination)

    return targets


def validate_links(markdown_file: Path) -> None:
    try:
        content = markdown_file.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as exc:
        fail(f"{markdown_file.relative_to(ROOT)}: cannot read Markdown: {exc}")
        return

    # Ignore fenced code examples; links inside them are not navigational links.
    content = re.sub(r"(?ms)^\s*(\x60{3,}|~~~+).*?^\s*\1\s*$", "", content)
    # Inline code spans are not links. This common-case scanner is not a full
    # CommonMark parser, but handles single- and multi-backtick delimiters.
    content = re.sub(r"(?<!`)(`+)(?!`).*?(?<!`)\1(?!`)", "", content, flags=re.DOTALL)
    for raw_target in markdown_link_targets(content):
        target = unquote(raw_target.strip())
        parsed = urlsplit(target)
        if parsed.scheme or parsed.netloc or not parsed.path:
            continue
        resolved = (markdown_file.parent / parsed.path).resolve()
        try:
            resolved.relative_to(ROOT.resolve())
        except ValueError:
            fail(f"{markdown_file.relative_to(ROOT)}: local link escapes repository: {raw_target!r}")
            continue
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

    print(
        f"Validated {len(skill_files)} skills and repository-local links "
        f"across {len(markdown_files)} Markdown files."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
