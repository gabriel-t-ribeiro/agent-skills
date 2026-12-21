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

## AI-Maintained Code Rules
- **Loud, structured failures:** Never swallow errors with bare/silent `except` blocks or magic fallback defaults; fail fast with explicit exceptions and context.
- **Explicit, local interfaces:** Keep module boundaries narrow with typed inputs/outputs and zero hidden global state so each module can be modified safely in isolation.
- **Determinism:** Use fixed seeds and reproducible fixtures in tests and numerical pipelines.
- **Self-verifying boundaries:** Enforce invariants with strict types, runtime checks, and synthetic ground-truth tests (zero case, known geometry, physical bounds) for physical or numerical code.

## Git Workflow
- Work on feature branches and open a Pull Request to `main`; do not commit directly to `main` for feature work.
- Keep `*_research/` directories and heavy data artifacts out of git.
