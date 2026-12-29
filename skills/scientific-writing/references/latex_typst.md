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
   - **Captions (identification & conditions — never conclusions):** Place captions **above tables** and **below figures**, keeping them self-contained without repeating the analysis.
     - **What goes in the caption:** (1) Title/subject of the plot, schematic, or photo; (2) key context needed to read it standalone — operating conditions, geometry, units, markers/line styles, error-bar definition, panel labels `(a)`, `(b)`, and source credit if adapted. No *"why it matters"* or conclusions.
     - **What goes in the main text:** (1) Directing attention to the trend, peak, inflection, or comparison (`Figure 2`); (2) meaning and mechanism (*why* the curve behaves that way and how it connects to hypotheses/models); (3) caveats, uncertainties, anomalies, and regime limits.
     - **Practical length target (ceiling, not a goal — cut anything that repeats the main text):**
       - Standard plots, schematics, or photos: **1–2 sentences (~15–40 words)**.
       - Simple plots or CAD views: **~10–25 words** (title + key condition/unit).
       - Multi-panel or experimental figures: **~30–60 words** (panel labels `(a)`, `(b)`, operating conditions, error-bar definition, adaptation credit).
       - *Journals vs. theses:* Journal captions skew tighter; thesis captions may run slightly longer for reproducibility, provided they contain no conclusions.
     - **Self-check:** If deleting a sentence from the caption leaves the plot unreadable, keep it in the caption; if it states a finding or implication, move it to the prose.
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
