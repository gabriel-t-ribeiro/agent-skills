# Typst Report Guidelines

- Keep `main.typ` as a thin orchestrator; put body sections in `chapters/` and shared numerical values in `values.typ` (`#let` variables).
- Put styling and layout rules in `template.typ`; avoid external `@preview/*` packages in the base preset.
- Use `@fig:...`, `@tab:...`, `@sec:...`, and `@eq:...` for cross-references.
- Use upright labels in math (`$h_"min"$`) and square-bracket SI units (`$["m"]$`, `$["m"^3"/s"]$`).
- Build with `make build` and run `writecheck` on `output/<name>.pdf`.
