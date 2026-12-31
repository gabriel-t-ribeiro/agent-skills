# Typst Document Guidelines

## Alignment-First Workflow (Before Editing)
- **Frame the document first:** Before drafting or restructuring, check the course, venue, or advisor/evaluator guidelines and record this document's **role, scope, page/format limits, and boundaries** (what belongs here vs. in companion documents) in this `AGENTS.md`.
- **Spec before prose:** Before major additions or rewrites, align on goals, structure, and evaluator expectations via `/grill-with-docs` → `/to-spec` → `/to-tickets` so every edit directly serves what evaluators assess.
- **Single-source terminology (`GLOSSARY.md`):** Maintain `GLOSSARY.md` as the internal source of truth for all **acronyms, canonical terms (and avoided synonyms), and mathematical symbols** — even when the compiled PDF omits a nomenclature list. Check `GLOSSARY.md` before introducing any term, acronym, or symbol; never invent ad-hoc names or redefine an existing term; update `GLOSSARY.md` whenever a new canonical term is adopted.

## Structure, Style & Build
- Keep `main.typ` as a thin orchestrator; put body sections in `chapters/` and shared numerical values in `values.typ` (`#let` variables).
- Put styling and layout rules in `template.typ`; avoid external `@preview/*` packages in the base preset.
- Follow `scientific-writing` (MVC, Cold-Reader Standard, Two-Pass Editing Workflow) and `great-graphs` (document-wide color coherence).
- Use `@fig:...`, `@tab:...`, `@sec:...`, and `@eq:...` for cross-references.
- Use upright descriptive subscripts in math (`$h_"min"$`) and ISO 80000 units: upright units without brackets in prose (e.g., `15~min`, `0.42~s`), and slash notation in plot axes and table headers (e.g., `Time / s`).
- Run `writecheck main.typ --min-ease 40 --max-grade 12` (native `.typ` parsing, including `;`/dash checks inside figures and tables) and a Pass-2 cold-reader review before delivery, then build with `make build` (`output/<name>.pdf`).
