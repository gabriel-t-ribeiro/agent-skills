# LaTeX Document Guidelines

## Alignment-First Workflow (Before Editing)
- **Frame the document first:** Before drafting or restructuring, check the course, venue, or advisor/evaluator guidelines and record this document's **role, scope, page/format limits, and boundaries** (what belongs here vs. in companion documents) in this `AGENTS.md`.
- **Spec before prose:** Before major additions or rewrites, align on goals, structure, and evaluator expectations via `/grill-with-docs` → `/to-spec` → `/to-tickets` so every edit directly serves what evaluators assess.
- **Single-source terminology (`GLOSSARY.md`):** Maintain `GLOSSARY.md` as the internal source of truth for all **acronyms, canonical terms (and avoided synonyms), and mathematical symbols** — even when the compiled PDF omits a nomenclature list. Check `GLOSSARY.md` before introducing any term, acronym, or symbol; never invent ad-hoc names or redefine an existing term; update `GLOSSARY.md` whenever a new canonical term is adopted.

## Structure, Style & Build
- Keep `main.tex` as a thin orchestrator; put body sections in `chapters/`, packages/macros in `config/preamble.tex`, and shared numerical values in `config/values.tex` (`\newcommand` macros).
- Follow `scientific-writing` (MVC, Cold-Reader Standard, Two-Pass Editing Workflow) and `great-graphs` (document-wide color coherence).
- Always use `\autoref{fig:...}`, `\autoref{tab:...}`, `\autoref{sec:...}`, and `\autoref{eq:...}`.
- Follow ISO 80000 units: upright units without brackets in prose via `\qty{<value>}{<unit>}` (`siunitx`), and slash notation in plot axes and table headers (e.g., `Time / s`).
- Run `writecheck "<file.tex>" --min-ease 35 --max-grade 13` and a Pass-2 cold-reader review before delivery, then `make build` and `make clean` (or `build_paper.py`) so the rendered PDF stays in `output/<name>.pdf` without auxiliary files.
