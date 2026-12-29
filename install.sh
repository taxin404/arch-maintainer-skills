#!/usr/bin/env bash
# Install every top-level skill in this repository as a symlink.
#
# Usage:
#   ./install.sh [--update] <target-skills-directory>
#
# Existing real files/directories are never overwritten. --update retargets
# any symlink at a skill name; inspect conflicting links before using it.

set -euo pipefail

usage() {
  cat <<'USAGE'
Usage: install.sh [--update] <target-skills-directory>

Options:
  --update  Retarget any existing symlink at a skill name to this checkout.
            Inspect existing links first; unrelated symlinks can be replaced.
  -h, --help  Show this help.

Examples:
  ./install.sh ~/.agents/skills
  ./install.sh --update ~/.claude/skills
USAGE
}

UPDATE=false
TARGET=""

while (($#)); do
  case "$1" in
    --update)
      UPDATE=true
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    --)
      shift
      if (($# != 1)) || [[ -z "$1" ]]; then
        usage >&2
        exit 2
      fi
      TARGET=$1
      break
      ;;
    -*)
      printf 'Unknown option: %s\n' "$1" >&2
      usage >&2
      exit 2
      ;;
    *)
      if [[ -n "$TARGET" ]]; then
        usage >&2
        exit 2
      fi
      TARGET=$1
      ;;
  esac
  shift
done

if [[ -z "$TARGET" ]]; then
  usage >&2
  exit 2
fi

SOURCE_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd -P)"
mkdir -p -- "$TARGET"
TARGET_DIR="$(cd -- "$TARGET" && pwd -P)"

shopt -s nullglob
skill_files=("$SOURCE_DIR"/*/SKILL.md)

if (("${#skill_files[@]}" == 0)); then
  echo "No top-level skill directories containing SKILL.md were found." >&2
  exit 1
fi

linked=0
skipped=0
updated=0

for skill_file in "${skill_files[@]}"; do
  skill_dir="$(dirname -- "$skill_file")"
  skill_name="$(basename -- "$skill_dir")"
  link="$TARGET_DIR/$skill_name"

  if [[ -L "$link" ]]; then
    current_target="$(readlink -f -- "$link" 2>/dev/null || true)"
    if [[ "$current_target" == "$skill_dir" ]]; then
      printf 'Already linked: %s\n' "$skill_name"
      ((skipped += 1))
      continue
    fi

    if [[ "$UPDATE" == true ]]; then
      ln -sfn -- "$skill_dir" "$link"
      printf 'Updated symlink: %s -> %s\n' "$link" "$skill_dir"
      ((updated += 1))
    else
      printf 'Skipping %s: an unrelated symlink already exists at %s (use --update to retarget it)\n' "$skill_name" "$link" >&2
      ((skipped += 1))
    fi
    continue
  fi

  if [[ -e "$link" ]]; then
    printf 'Skipping %s: a real file or directory already exists at %s\n' "$skill_name" "$link" >&2
    ((skipped += 1))
    continue
  fi

  ln -s -- "$skill_dir" "$link"
  printf 'Linked %s -> %s\n' "$skill_name" "$link"
  ((linked += 1))
done

printf '\nDone: %d linked, %d updated, %d skipped.\n' "$linked" "$updated" "$skipped"
