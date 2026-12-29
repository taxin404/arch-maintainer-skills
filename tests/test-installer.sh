#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd -P)"
TMP="$(mktemp -d)"
trap 'rm -rf -- "$TMP"' EXIT

# Help and invalid arguments must not mutate the filesystem.
"$ROOT/install.sh" --help >/dev/null
if "$ROOT/install.sh" --unknown >/dev/null 2>&1; then
  echo "Installer accepted an unknown option." >&2
  exit 1
fi

# Paths containing spaces must work.
TARGET="$TMP/skills with spaces"
mkdir -p "$TARGET"
"$ROOT/install.sh" "$TARGET" >/dev/null

expected=0
for file in "$ROOT"/*/SKILL.md; do
  [[ -f "$file" ]] || continue
  name="$(basename -- "$(dirname -- "$file")")"
  [[ -L "$TARGET/$name" ]] || {
    echo "Expected symlink missing: $TARGET/$name" >&2
    exit 1
  }
  [[ "$(readlink -f -- "$TARGET/$name")" == "$(dirname -- "$file")" ]] || {
    echo "Symlink points to the wrong location: $TARGET/$name" >&2
    exit 1
  }
  ((expected += 1))
done

# Re-running is idempotent.
"$ROOT/install.sh" "$TARGET" >/dev/null
actual="$(find "$TARGET" -mindepth 1 -maxdepth 1 -type l | wc -l)"
[[ "$actual" -eq "$expected" ]] || {
  echo "Expected $expected symlinks, found $actual." >&2
  exit 1
}

# A real directory with the same name must never be overwritten, even in update mode.
PROTECTED="$TMP/protected"
mkdir -p "$PROTECTED/aur-workflow"
printf 'keep-me\n' > "$PROTECTED/aur-workflow/sentinel"
"$ROOT/install.sh" --update "$PROTECTED" >/dev/null 2>&1
[[ -f "$PROTECTED/aur-workflow/sentinel" ]] || {
  echo "Installer overwrote a real directory." >&2
  exit 1
}

# An unrelated symlink is preserved unless the user explicitly requests --update.
CONFLICT_TARGET="$TMP/conflict-target"
OLD="$TMP/old-skill"
mkdir -p "$CONFLICT_TARGET" "$OLD"
ln -s "$OLD" "$CONFLICT_TARGET/aur-workflow"
"$ROOT/install.sh" "$CONFLICT_TARGET" >/dev/null 2>&1
[[ "$(readlink "$CONFLICT_TARGET/aur-workflow")" == "$OLD" ]] || {
  echo "Default install unexpectedly changed an unrelated symlink." >&2
  exit 1
}

# --update retargets an existing symlink to the matching skill in this checkout.
"$ROOT/install.sh" --update "$CONFLICT_TARGET" >/dev/null
[[ "$(readlink -f -- "$CONFLICT_TARGET/aur-workflow")" == "$ROOT/aur-workflow" ]] || {
  echo "Update mode did not retarget the symlink." >&2
  exit 1
}

# A broken symlink can also be safely retargeted in explicit update mode.
BROKEN_TARGET="$TMP/broken-target"
mkdir -p "$BROKEN_TARGET"
ln -s "$TMP/does-not-exist" "$BROKEN_TARGET/aur-workflow"
"$ROOT/install.sh" --update "$BROKEN_TARGET" >/dev/null
[[ "$(readlink -f -- "$BROKEN_TARGET/aur-workflow")" == "$ROOT/aur-workflow" ]] || {
  echo "Update mode did not repair a broken skill symlink." >&2
  exit 1
}

echo "Installer tests passed."
