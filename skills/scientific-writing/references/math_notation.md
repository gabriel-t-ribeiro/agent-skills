# Math, Notation & Units

1. **Upright Labels & Numbers vs. Italic Indices (ISO 80000):**
   - **Check every subscript and superscript label** when drafting or reviewing, in equations, prose, tables, captions, and figures. Decide by what it means, not how it looks:

     | Subscript or superscript is | Style | LaTeX | Typst |
     | :--- | :--- | :--- | :--- |
     | A word or abbreviation (*eff*, *max*, *onset*) | Upright | `$Q_{\mathrm{eff}}$` | `$Q_"eff"$` |
     | A fixed number (*1*, *2*) | Upright | `$Q_{\mathrm{eff},1}$` | `$Q_("eff", 1)$` |
     | A running index, coordinate, or quantity (*n*, *i*, *y*, *t*) | Italic | `$Q_{\mathrm{eff},n}$` | `$Q_("eff", n)$` |

   - Single letters depend on meaning: upright if the letter abbreviates a word (`$T_{\mathrm{g}}$`, glass transition), italic if it stands for a quantity (`$c_p$`, at constant pressure $p$).
   - Separate combined subscripts with a comma. In LaTeX use `\mathrm{...}`, because `\text{...}` turns italic inside italic text. Digits are already upright, so they need no wrapper.
   - **Superscripts follow the same rule:** upright labels (`$Q^{\mathrm{eff}}$`), transpose (`$\boldsymbol{A}^{\mathrm{T}}$`), and numeric powers (`$Q^2$`), but italic variable powers (`$Q^n$`).
   - **Prefer the subscript for labels**, so they are not read as powers. A superscript label is fine when the subscript already holds indices (`$Q_{i,j}^{\mathrm{eff}}$`) or the source or field writes it that way. Keep one form per symbol throughout the document.
   - In review, flag bare words (`$Q_{eff}$`, `$Q^{eff}$`) and wrapped indices (`$Q_{\mathrm{eff},\mathrm{n}}$`). For a superscript label with a free subscript, only suggest moving it.
2. **Equations are Grammatical Continuations:**
   - Punctuate every equation as part of the sentence (`,` if followed by *"where $x$ represents..."*, `.` if ending the sentence).
3. **Purposeful Equation Numbering:**
   - Number an equation **only** if cross-referenced later (`\begin{equation}` + `\autoref{eq:...}` in LaTeX; `<eq:...>` + `@eq:...` in Typst). Keep one-off or intermediate steps unnumbered.
4. **Define Every Symbol & Ground Every Index:**
   - Prefer a schematic for geometric, physical, and optical variables (frames, lengths, tilt angles).
   - Immediately after any equation, define **all** variables, constants, subscripts, and indices, and ground matrix/tensor dimensions in plain physical nouns. Explicitly define indicator/binary variables (e.g., $\tau \in \{0, 1\}$).
5. **Zero Code Identifiers in Prose:**
   - Never leak raw script names, file extensions, or code variables (`raw_var_name`, `data_output.csv`) into formal prose.
6. **Physical SI Units:**
   - Use physical SI units consistently across prose, tables, and charts (e.g., $\text{m}$, $\text{m}^3$, $\text{m/s}$, $\text{Pa}$, $\text{s}$).
   - Upright, without brackets, and with a non-breaking space before them: `\qty{250}{\mega\pascal}`.
7. **ISO 80000 Check:**
   - Before writing or reviewing equations, units, numbers, axes, or table headers, read [`iso_80000.md`](iso_80000.md). It also has the LaTeX preamble.
   - Vectors and matrices are bold italic, tensors are sans-serif bold italic, and their indexed components are plain italic.
   - Constants (e, i, π), operators, and the differential d are upright. Dimensionless groups such as *Re* are one italic symbol.
8. **Single-Source-of-Truth Values:**
   - Define repeated, experimental, or simulation numerical values (metrics, sample sizes, dimensions, tolerances) once in a dedicated values file (`values.typ` with `#let` in Typst; `config/values.tex` with `\newcommand` in LaTeX) and reference them everywhere (abstract, prose, tables, captions, conclusions).
   - Never hardcode key numbers in multiple places; when a value changes, update only the values file.
