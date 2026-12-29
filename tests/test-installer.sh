#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd -P)"
TMP="$(mktemp -d)"
trap 'rm -rf -- "$TMP"' EXIT

TARGET="$TMP/skills"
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
  echo "Expected $expected symlinks, found $actual" >&2
  exit 1
}

# A real directory with the same name must never be overwritten.
PROTECTED="$TMP/protected"
mkdir -p "$PROTECTED/aur-workflow"
printf 'keep-me\n' > "$PROTECTED/aur-workflow/sentinel"
"$ROOT/install.sh" "$PROTECTED" >/dev/null 2>&1
[[ -f "$PROTECTED/aur-workflow/sentinel" ]] || {
  echo "Installer overwrote a real directory." >&2
  exit 1
}

# --update retargets a conflicting symlink with the skill's actual name.
UPDATE_TARGET="$TMP/update-target"
mkdir -p "$UPDATE_TARGET"
OLD="$TMP/old-skill"
mkdir -p "$OLD"
ln -s "$OLD" "$UPDATE_TARGET/aur-workflow"
"$ROOT/install.sh" --update "$UPDATE_TARGET" >/dev/null
[[ "$(readlink -f -- "$UPDATE_TARGET/aur-workflow")" == "$ROOT/aur-workflow" ]] || {
  echo "Update mode did not retarget the symlink." >&2
  exit 1
}

echo "Installer tests passed."
