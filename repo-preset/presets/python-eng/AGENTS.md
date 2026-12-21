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

## Engineering & Numerical Integrity
- **Unit suffixes & SI-at-the-boundary:** Name every physical variable, parameter, and output column with its unit suffix (e.g., `pressure_pa`, `length_m`, `temp_k`, `angle_rad`). Convert external inputs to canonical SI at ingestion and convert to display units (`mm`, `bar`, `°C`, etc.) only at plotting or export boundaries.
- **Finiteness, bounds & conservation guards:** Assert finiteness (no silent `NaN`/`inf`) and physical bounds immediately after key numerical steps and before saving outputs (e.g., `density_kg_m3 > 0`, fractions in `[0, 1]`, `temp_k > 0`, mass/energy balance residual within tolerance).
- **Single source of truth for constants & exported numbers:** Keep physical constants, material properties, and calibration coefficients in one typed config (`dataclass(frozen=True)` or TOML) with unit suffixes and source references; never hardcode them inside formulas. Export headline results to structured files (e.g., `results.json`) so reports consume them directly instead of hand-copying numbers.
- **Run provenance manifest:** Every pipeline that writes datasets or figures must emit a sidecar `run_meta.json` (via `scripts/run_meta.py`) recording the `git` commit SHA and dirty flag, input paths and SHA-256 hashes, parameters, units, seed, and run summary.
- **Engineering sanity summary:** Every analysis run must print or log a concise summary containing sample counts (kept vs. dropped), min/median/max of key outputs, residual/fit errors, and any clamped or imputed values so results can be audited without reading code.
- **Non-circular validation:** Anchor at least one test per core calculation to an independent reference (closed-form textbook solution, benchmark dataset, or conservation law) rather than mirroring the implementation. Add monotonicity/invariance checks and step-size or tolerance convergence tests where applicable.

## Git Workflow
- Work on feature branches and open a Pull Request to `main`; do not commit directly to `main` for feature work.
- Keep `*_research/` directories and heavy data artifacts out of git.
