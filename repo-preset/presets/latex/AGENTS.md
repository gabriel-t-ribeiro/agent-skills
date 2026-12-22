# LaTeX Paper Guidelines

- Keep `main.tex` as a thin orchestrator; put body sections in `chapters/`, packages/macros in `config/preamble.tex`, and shared numerical values in `config/values.tex` (`\newcommand` macros).
- Always use `\autoref{fig:...}`, `\autoref{tab:...}`, `\autoref{sec:...}`, and `\autoref{eq:...}`.
- Format quantities with `\num{<value>}~[\unit{<unit>}]` via `siunitx`.
- Run `writecheck "<file.tex>" --mode style` before compiling, then `make build` and `make clean` (or `build_paper.py`) so the rendered PDF stays in `output/<name>.pdf` without auxiliary files.
