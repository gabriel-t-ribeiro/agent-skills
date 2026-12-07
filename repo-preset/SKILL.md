---
name: repo-preset
description: Initializes new repositories from presets (or GitHub templates) and non-destructively adapts existing repositories with strict Ruff, ty, pytest, no-comments gate, .gitignore, pre-commit, CI, and AGENTS.md. Use when the user asks to create a new Python repo, apply a repo preset, or standardize an existing repo's lint/CI/AI rules.
---

# Repo Preset (`repo-preset`)

## When to Use
- Creating a new Python repository with your standard `uv` + strict Ruff + `ty` + `pytest` + no-comments setup.
- Adapting an existing Python repository to match your preset without overwriting project-specific dependencies or configs.

## Available Presets
- `python-uv` (`presets/python-uv/`):
  - `uv` + `requires-python = ">=3.12"`
  - Strict Ruff (`E, W, F, I, UP, B, SIM, C4, ERA, PIE, RET, RUF, PT, ARG, N, PL, PTH, T20`)
  - Hard no-comments gate (`scripts/check_no_comments.py` allowing only `# noqa`, `# type: ignore`, `# pragma:`)
  - `ty` type checker + `pytest`
  - `.gitignore`, `.pre-commit-config.yaml`, `.github/workflows/ci.yml`, `AGENTS.md`

## Workflows

### 1. New Repository
Use the GitHub template repository:
```bash
gh repo create <name> --template gabriel-t-ribeiro/python-repo-preset --private --clone
```
Or scaffold locally from the skill's preset:
```bash
python3 ~/.gemini/config/skills/repo-preset/scripts/apply_preset.py <target_dir> --preset python-uv --mode new --name <project-name>
```

### 2. Adapt Existing Repository (Non-Destructive Merge)
Run:
```bash
python3 ~/.gemini/config/skills/repo-preset/scripts/apply_preset.py <target_dir> --preset python-uv --mode adapt
```
This will:
- Append missing entries to `.gitignore`.
- Add missing `[tool.ruff]` / `[tool.pytest.ini_options]` / `[dependency-groups]` sections to `pyproject.toml` without overwriting existing sections.
- Create `AGENTS.md`, `.pre-commit-config.yaml`, `.github/workflows/ci.yml`, and `scripts/check_no_comments.py` only if absent (ask the user before overwriting if any already exist).
