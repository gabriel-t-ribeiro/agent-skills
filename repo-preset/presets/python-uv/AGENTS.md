# AI Agent Guidelines

## Environment & Tooling
- Use `uv` for dependency management and running commands (`uv run ...`). Never use global `pip`.
- Target Python `>=3.12`.

## Code Quality & Style
- **No explanatory comments:** Do not write `#` comments in Python files. Only `# noqa`, `# type: ignore`, and `# pragma:` are permitted.
- **Strict Ruff:** All code must pass `uv run ruff check .` and `uv run ruff format --check .`.
- **Type checking:** All code must pass `uv run ty check`.
- **Tests:** All tests must pass `uv run pytest`.
- **Before every push that changes Python:** Run the Ruff and `ty` checks above, plus `uv run pytest` when behavior changed. If any fails, fix it before pushing.

## Git Workflow
- Work on feature branches and open a Pull Request to `main`; do not commit directly to `main` for feature work.
- Keep `*_research/` directories and heavy data artifacts out of git.
