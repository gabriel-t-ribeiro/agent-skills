#!/usr/bin/env bash
set -euo pipefail

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILLS_SRC="$REPO_DIR/skills"

REPLACE=false
TARGETS=("$HOME/.gemini/config/skills")

for arg in "$@"; do
  case "$arg" in
    --replace)
      REPLACE=true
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
      echo "Usage: ./install.sh [--replace] [--claude] [--agents] [--all]"
      echo "  Default target: ~/.gemini/config/skills (Antigravity global skills)"
      echo "  --replace  Replace existing non-symlink skill directories at target"
      echo "  --claude   Also symlink into ~/.claude/skills"
      echo "  --agents   Also symlink into ~/.agents/skills"
      echo "  --all      Symlink into Antigravity, Claude, and ~/.agents/skills"
      exit 0
      ;;
    *)
      echo "Unknown option: $arg" >&2
      exit 1
      ;;
  esac
done

for target in "${TARGETS[@]}"; do
  mkdir -p "$target"
  for skill_path in "$SKILLS_SRC"/*/; do
    [ -d "$skill_path" ] || continue
    skill_path="${skill_path%/}"
    skill_name="$(basename "$skill_path")"
    dest="$target/$skill_name"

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
  done
done
