---
name: repo-preset
description: Initializes new repositories from presets (or GitHub templates) and non-destructively adapts existing repositories with strict Ruff, ty, pytest, no-comments gate, .gitignore, pre-commit, CI, and AGENTS.md. Use when the user asks to create a new Python repo, apply a repo preset, or standardize an existing repo's lint/CI/AI rules.
---

# Repo Preset (`repo-preset`)

## When to Use
- Creating a new Python repository with your standard `uv` + strict Ruff + `ty` + `pytest` + no-comments setup.
- Adapting an existing Python repository to match your preset without overwriting project-specific dependencies or configs.

## Available Presets
- `python-eng` (`presets/python-eng/`, inherits `python-uv`):
  - Everything in `python-uv`, plus AI-maintained mechanical engineering / scientific Python rules in `AGENTS.md`:
    - Explicit unit suffixes & SI-at-the-boundary
    - Finiteness (`isfinite`), physical bounds & conservation guards
    - Single source of truth for constants + exported `results.json` for reports
    - Run provenance manifest (`scripts/run_meta.py` -> `run_meta.json` with git SHA/dirty flag, input SHA-256 hashes, parameters, units, seed, summary)
    - Human-readable engineering sanity summary per run
    - Non-circular validation (independent reference anchor, invariance/monotonicity, convergence)
  - Helper script: `scripts/run_meta.py` (zero extra dependencies)
- `python-uv` (`presets/python-uv/`):
  - `uv` + `requires-python = ">=3.12"`
  - Strict Ruff (`E, W, F, I, UP, B, SIM, C4, ERA, PIE, RET, RUF, PT, ARG, N, PL, PTH, T20`)
  - Hard no-comments gate (`scripts/check_no_comments.py` allowing only `# noqa`, `# type: ignore`, `# pragma:`)
  - `ty` type checker + `pytest`; `ty` runs automatically before every push (pre-push hook) and in CI
  - `.gitignore`, `.pre-commit-config.yaml`, `.github/workflows/ci.yml` (when GitHub remote is present), `AGENTS.md`
- `typst` (`presets/typst/`) & `latex` (`presets/latex/`):
  - Thin `main.typ`/`main.tex` orchestrator, `chapters/`, shared numerical values (`values.typ` / `config/values.tex`), `Makefile` outputting to `output/<name>.pdf`
  - Alignment-first `AGENTS.md` (evaluator/rubric framing, `/grill-with-docs` → `/to-spec` → `/to-tickets` before major edits, ISO 80000 units, `writecheck --min-ease 35 --max-grade 13` + Pass-2 cold-reader review)
  - Starter `GLOSSARY.md` (acronyms, canonical terms with avoided synonyms, and symbols) as single source of truth

---

## Workflow

### Step 1: Explore
Before writing anything in an existing repo, inspect:
- `pyproject.toml` (existing `ruff`, `pytest`, or conflicting tools like `mypy`, `pyright`, `black`, `isort`)
- `AGENTS.md` / `CLAUDE.md`
- `git remote -v` (to check if GitHub CI applies)
- `GLOSSARY.md` / `docs/adr/` (if missing and the user also wants issue-tracker / architecture workflow setup, suggest running `setup-matt-pocock-skills` or `domain-modeling`)

### Step 2: Preview (`--dry-run`)
Run `--dry-run` first and confirm the planned changes with the user:
```bash
python3 <skill-dir>/scripts/apply_preset.py <target_dir> --preset python-uv --mode adapt --dry-run
```

### Step 3: Apply
**New Repository** (via GitHub template or local scaffold with `README.md`, `src/<pkg>/__init__.py`, and `tests/test_smoke.py`):
```bash
gh repo create <name> --template gabriel-t-ribeiro/python-repo-preset --private --clone
# or locally:
python3 <skill-dir>/scripts/apply_preset.py <target_dir> --preset python-uv --mode new --name <project-name>
```

**Adapt Existing Repository** (non-destructive merge; updates `AGENTS.md` or `CLAUDE.md` via `<!-- repo-preset:start/end -->` markers):
```bash
python3 <skill-dir>/scripts/apply_preset.py <target_dir> --preset python-uv --mode adapt
```

### Step 4: Verify & Report Baseline
After applying, run:
```bash
uv sync --dev
uv run pre-commit install
uv run ruff check . && uv run ruff format --check . && uv run python scripts/check_no_comments.py && uv run ty check && uv run pytest
```
`pre-commit install` activates the pre-push `ty` check; it needs a git repo and must be run once per clone. In `--mode adapt`, act on any `Warning:` about a missing `ty` check, and report any pre-existing lint, type, or comment issues without auto-rewriting user code, and offer to fix them on a cleanup branch.
