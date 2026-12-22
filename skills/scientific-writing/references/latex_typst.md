# Typst & LaTeX: Formatting & Build

`<skill-dir>` is the folder holding `SKILL.md`.

1. **Cross-References:**
   - **Typst:** Use `@fig:...`, `@tab:...`, `@sec:...`, `@eq:...` and `#cite(<key>, form: "prose")`.
   - **LaTeX:** Always use `\autoref{fig:...}`, `\autoref{tab:...}`, `\autoref{sec:...}`, `\autoref{eq:...}` (never `Fig.~\ref{...}` or `Eq.~\eqref{...}`).
2. **Subfigures:**
   - **Typst:** Use `#grid(columns: ...)` with explicit `gutter`.
   - **LaTeX:** Use fixed spacing (`\hspace{...}`) rather than `\hfill` when centering subfigures.
3. **Figures, Tables, Captions & Float Placement:**
   - Defer Matplotlib/schematic layout rules (zero-overlap clearances, ISO/ASME side-pull leader lines, font sizes) to **`great-graphs`**.
   - **Introduce before placing & sequential order (including annexes):** Reference every numbered figure, table, and equation in strict sequential order in the preceding body text (`\autoref{...}` / `@...`, or with non-breaking spaces like `Figure~1`, `Table~2`, `Eq.~(3)` when writing literal labels). Keep annexes/appendices minimal in prose and introduce every annexed figure, table, or element directly from the main body text (e.g., *"Annex~A (Figure~A.1)..."*). Place body floats after (typically right after) their first mention; remove or unnumber orphans.
   - **Captions:** Place captions **above tables** and **below figures**. Keep them self-contained (describe what is shown) and put the takeaway in the body text.
   - **Tables:** Use **no vertical lines**—horizontal rules only (`booktabs` `\toprule`, `\midrule`, `\bottomrule` in LaTeX; equivalent minimal rules in Typst).
   - **Vector graphics:** Export plots, charts, and CAD schematics as vector files (`PDF`, `SVG`, or `EPS`) rather than raster `PNG`/`JPG` so text and lines stay crisp when zoomed (reserve raster for photographs, high-density heatmaps, or layer tiles).
   - **Float placement (LaTeX):** Insert `\FloatBarrier` (`placeins` package) before Discussion and Conclusion so figures stay in their Results section.
4. **Build, Lint & PDF Delivery (`scripts/build_paper.py` + `writecheck`):**
   - For `.tex` files, run `writecheck "<file.tex>" --mode style` before compiling. For `.typ` files, compile to PDF first and run `writecheck "<output.pdf>" --mode style`.
   - **Output filename:** Use a descriptive PDF filename matching the project or deliverable (e.g., `ppfm_cae_report2.pdf`), never a generic `main.pdf`.
   - Always include a clickable `file://` link to the rendered `.pdf` in chat after compiling.
   - **Typst build:** Run PNG sanitization first (`python3 <skill-dir>/scripts/build_paper.py . --sanitize-pngs`), then `typst compile main.typ output/<name>.pdf` (or `make build`).
   - **LaTeX build (`scripts/build_paper.py` relative to this skill's install directory):**
   ```bash
   python3 <skill-dir>/scripts/build_paper.py path/to/main.tex
   ```
   - Automatically sanitizes `.png` assets (strips macOS/Apple/AI `iCCP`, `eXIf`, `iTXt`, `caBX` metadata chunks and converts opaque `RGBA`/`LA` PNGs to 8-bit `RGB`/`L`) so Linux `libpng` builds (`inscrive.io`, Overleaf, CI) never crash with `!pdfTeX error: pdflatex: libpng: internal error`.
   - Compiles with `latexmk -pdf -interaction=nonstopmode -synctex=1` (falling back to `pdflatex`), surfaces `.log` errors on failure, and purges `.aux`, `.log`, `.synctex.gz`, `.fdb_latexmk`, `.fls`, `.bbl`, `.blg`, `.out`, `.toc` on success.
   - Clean-only mode: `python3 <skill-dir>/scripts/build_paper.py path/to/main.tex --clean-only`.
   - PNG-sanitize-only mode (for Typst or Makefiles): `python3 <skill-dir>/scripts/build_paper.py path/to/dir --sanitize-pngs`.
5. **Git:** Leave auxiliary files untracked. Keep the compiled paper PDF tracked when the repository already tracks it.
