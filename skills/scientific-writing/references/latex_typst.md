# Typst & LaTeX: Formatting & Build

`<skill-dir>` is the folder holding `SKILL.md`.

1. **Cross-References:**
   - **Typst:** Use `@fig:...`, `@tab:...`, `@sec:...`, `@eq:...` and `#cite(<key>, form: "prose")`.
   - **LaTeX:** Always use `\autoref{fig:...}`, `\autoref{tab:...}`, `\autoref{sec:...}`, `\autoref{eq:...}` (never `Fig.~\ref{...}` or `Eq.~\eqref{...}`).
2. **Subfigures:**
   - **Typst:** Use `#grid(columns: ...)` with explicit `gutter`.
   - **LaTeX:** Use fixed spacing (`\hspace{...}`) rather than `\hfill` when centering subfigures.
3. **Figures, Captions & Float Placement:**
   - Defer Matplotlib/schematic layout rules (zero-overlap clearances, ISO/ASME side-pull leader lines, font sizes) to **`great-graphs`**.
   - **Introduce before placing:** Every figure and table must be referenced in the preceding body text (`\autoref{...}` / `@...`) before the float appears; never let a float introduce itself.
   - **Captions:** Describe what the figure or table shows, and put the takeaway in the body text.
   - **Float placement (LaTeX):** Insert `\FloatBarrier` (`placeins` package) before Discussion and Conclusion so figures stay in their Results section.
4. **Build, Lint & PDF Delivery (`scripts/build_paper.py` + `writecheck`):**
   - For `.tex` files, run `writecheck "<file.tex>" --mode style` before compiling. For `.typ` files, compile to PDF first and run `writecheck "<output.pdf>" --mode style`.
   - **Output filename:** Use a descriptive PDF filename matching the project or deliverable (e.g., `ppfm_cae_report2.pdf`), never a generic `main.pdf`.
   - Always include a clickable `file://` link to the rendered `.pdf` in chat after compiling.
   - **Typst build:** `typst compile main.typ output/<name>.pdf` (or `make build`).
   - **LaTeX build (`scripts/build_paper.py` relative to this skill's install directory):**
   ```bash
   python3 <skill-dir>/scripts/build_paper.py path/to/main.tex
   ```
   - Compiles with `latexmk -pdf -interaction=nonstopmode -synctex=1` (falling back to `pdflatex`), surfaces `.log` errors on failure, and purges `.aux`, `.log`, `.synctex.gz`, `.fdb_latexmk`, `.fls`, `.bbl`, `.blg`, `.out`, `.toc` on success.
   - Clean-only mode: `python3 <skill-dir>/scripts/build_paper.py path/to/main.tex --clean-only`.
5. **Git:** Leave auxiliary files untracked. Keep the compiled paper PDF tracked when the repository already tracks it.
