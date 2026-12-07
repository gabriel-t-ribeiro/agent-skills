#!/usr/bin/env bash
set -euo pipefail

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILLS_SRC="$REPO_DIR/skills"

REPLACE=false
PRUNE=false
STATUS=false
LINK_PATH=""
TARGETS=("$HOME/.gemini/config/skills")

while [ "$#" -gt 0 ]; do
  case "$1" in
    --replace)
      REPLACE=true
      ;;
    --prune)
      PRUNE=true
      ;;
    --status)
      STATUS=true
      ;;
    --link)
      shift
      if [ "$#" -eq 0 ]; then
        echo "Error: --link requires a path argument" >&2
        exit 1
      fi
      LINK_PATH="$1"
      ;;
    --claude)
      TARGETS+=("$HOME/.claude/skills")
      ;;
    --agents)
      TARGETS+=("$HOME/.agents/skills")
      ;;
    --all)
      TARGETS+=("$HOME/.claude/skills" "$HOME/.agents/skills")
      ;;
    -h|--help)
      echo "Usage: ./install.sh [options]"
      echo "  (default)       Symlink all skills from ./skills/ into ~/.gemini/config/skills"
      echo "  --link <path>   Symlink a colleague's skill dir or repo of skills into targets"
      echo "  --prune         Remove broken symlinks from target directories"
      echo "  --status        Show installed skills and their symlink targets"
      echo "  --replace       Replace existing non-symlink skill directories at target"
      echo "  --claude        Also target ~/.claude/skills"
      echo "  --agents        Also target ~/.agents/skills"
      echo "  --all           Target Antigravity, Claude, and ~/.agents/skills"
      exit 0
      ;;
    *)
      echo "Unknown option: $1" >&2
      exit 1
      ;;
  esac
  shift
done

link_skill() {
  local skill_path="${1%/}"
  local target="$2"
  local skill_name
  skill_name="$(basename "$skill_path")"
  local dest="$target/$skill_name"

  if [ -L "$dest" ]; then
    ln -sfn "$skill_path" "$dest"
    echo "Updated symlink: $dest -> $skill_path"
  elif [ -e "$dest" ]; then
    if [ "$REPLACE" = true ]; then
      rm -rf "$dest"
      ln -s "$skill_path" "$dest"
      echo "Replaced directory with symlink: $dest -> $skill_path"
    else
      echo "Skipped existing non-symlink: $dest (re-run with --replace to overwrite)" >&2
    fi
  else
    ln -s "$skill_path" "$dest"
    echo "Linked: $dest -> $skill_path"
  fi
}

if [ "$STATUS" = true ]; then
  for target in "${TARGETS[@]}"; do
    echo "=== $target ==="
    if [ ! -d "$target" ]; then
      echo "  (directory does not exist)"
      continue
    fi
    for entry in "$target"/*; do
      [ -e "$entry" ] || [ -L "$entry" ] || continue
      name="$(basename "$entry")"
      if [ -L "$entry" ]; then
        dest="$(readlink "$entry")"
        if [ -e "$entry" ]; then
          echo "  $name -> $dest"
        else
          echo "  $name -> $dest [BROKEN]"
        fi
      else
        echo "  $name [local directory]"
      fi
    done
  done
  exit 0
fi

if [ "$PRUNE" = true ]; then
  for target in "${TARGETS[@]}"; do
    [ -d "$target" ] || continue
    for entry in "$target"/*; do
      if [ -L "$entry" ] && [ ! -e "$entry" ]; then
        rm "$entry"
        echo "Pruned broken symlink: $entry"
      fi
    done
  done
fi

if [ -n "$LINK_PATH" ]; then
  ABS_LINK="$(cd "$LINK_PATH" 2>/dev/null && pwd)" || {
    echo "Error: path not found: $LINK_PATH" >&2
    exit 1
  }
  for target in "${TARGETS[@]}"; do
    mkdir -p "$target"
    if [ -f "$ABS_LINK/SKILL.md" ]; then
      link_skill "$ABS_LINK" "$target"
    elif [ -d "$ABS_LINK/skills" ]; then
      for skill_path in "$ABS_LINK/skills"/*/; do
        [ -f "${skill_path}SKILL.md" ] && link_skill "$skill_path" "$target"
      done
    else
      found=false
      for skill_path in "$ABS_LINK"/*/; do
        if [ -f "${skill_path}SKILL.md" ]; then
          link_skill "$skill_path" "$target"
          found=true
        fi
      done
      if [ "$found" = false ]; then
        echo "Error: no SKILL.md found in $ABS_LINK or its immediate subdirectories" >&2
        exit 1
      fi
    fi
  done
  exit 0
fi

for target in "${TARGETS[@]}"; do
  mkdir -p "$target"
  for skill_path in "$SKILLS_SRC"/*/; do
    [ -d "$skill_path" ] || continue
    link_skill "$skill_path" "$target"
  done
done
