---
name: scientific-writing
description: Enforces Minimum Viable Complexity (MVC), connected narrative prose, epistemic calibration, strict 1:1 nomenclature (zero synonyms), surgical inline diffs, upright descriptive subscripts, rigorous math/SI-unit formatting, LaTeX invariants (\autoref, subfigure spacing), and automated PDF build/cleanup in scientific articles, technical reports, and dissertations. Use whenever drafting, revising, proofreading, compiling, or reviewing scientific text (LaTeX, Markdown, or Word).
---

# Scientific Writing Skill (MVC + LaTeX Pipeline)

## 1. Activation Scenarios
Trigger this skill whenever drafting, revising, proofreading, compiling, or reviewing:
- Scientific articles, journal manuscripts, conference papers, or dissertations (`.typ`, `.tex`, Markdown, or Word).
- Compiling Typst/LaTeX manuscripts to PDF, diagnosing build errors, or purging LaTeX auxiliary files (`.aux`, `.log`, `.fls`, `.synctex.gz`).

### Format Selection Rule
- **Solo work (just you) & open reports:** Default to **Typst** (`.typ`).
- **Collaborative work (with colleagues/group) or when a venue/course requires `.tex`:** Use **LaTeX** (`.tex`).

---

## 2. Core Philosophy: Minimum Viable Complexity (MVC)

1. **Never explain something in a more complicated way than it actually is.**
   - Complexity in phrasing is not rigor; clarity is rigor.
   - Cut pseudo-intellectual filler, convoluted sentence nesting, and unnecessary jargon.
2. **Common words over rare exactness.**
   - Even if a rare or hyper-specialized word exists for an action or concept, **do not use it** if a common, widely understood word conveys the same meaning. Uncommon vocabulary slows the reader down and hurts comprehension.
3. **Plain motivation.**
   - State the physical motivation, experimental condition, or algorithmic choice directly so reviewers and practitioners can follow the logic without guessing.
4. **Narrative thread:** Each idea creates the need for the next, with nothing announced. The reader is led to understand the work sentence by sentence, even when the subject changes.
   - **Scope:** body text of reports, papers, and dissertations, in English and PT-PT. It does not cover slides, captions, tables, vault notes, or chat.
   - **The link comes from the ideas.** A result, limitation, or repeated idea leads on to what follows. Use a connector only for a real contrast, cause, or consequence, and never announce the next step (*"We now analyze the defocus"*).
   - **New sections** only need their reason to be clear. Do not force a bridge sentence.
   - **Sentence length** is a guide of about 30 words. A longer sentence is fine if it is clear on first read.
   - Before drafting or rewriting body text, read [`references/narrative_prose.md`](references/narrative_prose.md) for patterns from published papers and a PT-PT example. Never use the user's own recent reports as a style model.
   - State the physical mechanism and simulation/boundary assumptions *before* citing raw dimensions, tolerances, or metrics so the reasoning is effortless to follow.

---

## 3. Epistemic Calibration & Peer-Review Posture

Calibrate every claim against its empirical evidence:
- **Limited samples / preliminary tests:** Mandate scientific hedging (*"preliminary observations suggest"*, *"these early results tentatively indicate"*, *"should be interpreted with caution"*). State the physical or experimental constraint (small dataset, sensor noise, optical blur) as the probable cause before drawing a conclusion.
- **Comprehensive benchmarks / physical laws:** Use confident active voice (*"we demonstrate"*, *"this eliminates"*).
- **Defensive peer-review posture:** Never overclaim generality beyond the tested regime. Frame performance drops through physical and data-distribution mechanics rather than vague black-box failures.
- **Standalone manuscript:** Never refer to the current manuscript as *"Paper 1"* or cite unpublished/unwritten future papers.
- **Inline claim verification:** Flag any empirical, material-behavior, or literature claim not directly observed in simulation outputs or primary project data during drafting—never leave an unbacked assertion. Back it first against existing local references (e.g., Zotero via `zotero-note-extractor`), falling back to `consensus-claim-checker` only when no local source covers it.

---

## 4. Chat-First Drafting & Revision Protocol

1. **Zero Code Blocks for Prose or Equations in Chat:**
   - Never wrap prose drafts or equations in Markdown code fences (no ```` ```latex ````, ```` ```tex ````, ```` ```text ````). Render math natively with KaTeX (`\( ... \)` or `$$ ... $$` on blank lines).
2. **Surgical Word-Level Inline Diffs for Revisions:**
   - When revising existing text, **never dump whole paragraphs** if only specific words or phrases change. Output only inline diffs in surrounding context:
     > «... preceding context ~~`old_word`~~ **`new_word`** following context ...»
   - Output full rendered prose only when drafting from scratch.
3. **Two-Step `.tex` Workflow:**
   - **Step 1 (Review):** Output clean prose, inline diffs, and rendered KaTeX in chat.
   - **Step 2 (Commit):** Write raw `.tex` to files (`write_file` / `edit_file`) only when explicitly instructed (e.g., *"add this to main.tex"*).
4. **Story First (New Sections Only):** Before drafting a new section, show its story in chat as 3 to 6 short lines, one idea each, so the user can correct the reasoning before any prose exists.
5. **Reverse Outline (New or Heavily Rewritten Sections):** After drafting, reduce each paragraph to one line and check that each leads to the next. Fix breaks in your own draft. In text the user wrote, only point them out.

---

## 5. Nomenclature, Voice & Punctuation

1. **Zero Synonyms (Strict 1:1 Lexical Mapping):**
   - Once a canonical term is introduced for a component, parameter, method, metric, or physical entity, **use that exact term everywhere** across prose, headings, captions, tables, and docstrings (e.g., always *"experimental setup"*, never alternating with *"test rig"* or *"apparatus"*).
2. **Define Acronyms & Non-Standard Terms (Never Undefined in Titles):**
   - Define every acronym and non-standard concept term on its first appearance in the prose (e.g., *"reinforcement learning (RL)"*), and **use the acronym consistently thereafter** (e.g., *"RL"* everywhere after, never reverting to the full phrase).
   - **No undefined terms in titles:** Never use an acronym or non-standard concept word in a section, subsection, or figure/table title unless it has already been defined in the preceding text.
   - **Plain definitions:** Define non-obvious methods and tests in one plain sentence on first mention.
3. **Active Voice for Original Contributions:**
   - Make novel work unmistakable: use *"we propose"*, *"we implement"*, *"we design"*, *"For X, we do A; for Y, we do B"* rather than ambiguous passive phrasing that sounds like a citation.
4. **Prose Punctuation, Lists & Markdown Leaks:**
   - **No dashes or semicolons in prose.** Use commas or parentheses, or rewrite so the words carry the link between the ideas. Do not just replace every semicolon with a full stop. Hyphens inside words (*state-of-the-art*, *verificou-se*) and numeric ranges like `10--20` stay.
   - **Colons** only before an equation or a list.
   - **Lists are uncommon.** They take space and read as informal, so use one only when separating the items clearly improves understanding. This is a judgement, not a ban. Compare three or more items over several attributes in a table, and keep any list a required template asks for.
   - Never leave Markdown syntax (`**...**`, `*...*`) in `.tex` files, and avoid bolding material names or acronyms in running prose.
5. **Language Standard:**
   - **US English** by default.
   - When a deliverable explicitly requires Portuguese, maintain strict **PT-PT** technical terminology and avoid PT-BR/English calques (`rastreio` not `rastreamento`, `resolvendo` not `solucionando`, `desempenho` not `performance`, `previstas` not `preditas`, `maquinagem` not `usinagem`, `arrefecimento` not `resfriamento`, `varrimento` not `varredura`).

---

## 6. Math, Notation & Units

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
   - Immediately after any equation, define **all** variables, constants, subscripts, and indices, and ground matrix/tensor dimensions in plain physical nouns. Explicitly define indicator/binary variables (e.g., $\tau \in \{0, 1\}$).
5. **Zero Code Identifiers in Prose:**
   - Never leak raw script names, file extensions, or code variables (`raw_var_name`, `data_output.csv`) into formal prose.
6. **Physical SI Units:**
   - Use physical SI units consistently across prose, tables, and charts (e.g., $\text{m}$, $\text{m}^3$, $\text{m/s}$, $\text{Pa}$, $\text{s}$).
   - Upright, without brackets, and with a non-breaking space before them: `\qty{250}{\mega\pascal}`.
7. **ISO 80000 Check:**
   - Before writing or reviewing equations, units, numbers, axes, or table headers, read [`references/iso_80000.md`](references/iso_80000.md). It also has the LaTeX preamble.
   - Vectors and matrices are bold italic, tensors are sans-serif bold italic, and their indexed components are plain italic.
   - Constants (e, i, π), operators, and the differential d are upright. Dimensionless groups such as *Re* are one italic symbol.

---

## 7. Typst & LaTeX Formatting & Build Pipeline

1. **Cross-References:**
   - **Typst:** Use `@fig:...`, `@tab:...`, `@sec:...`, `@eq:...` and `#cite(<key>, form: "prose")`.
   - **LaTeX:** Always use `\autoref{fig:...}`, `\autoref{tab:...}`, `\autoref{sec:...}`, `\autoref{eq:...}` (never `Fig.~\ref{...}` or `Eq.~\eqref{...}`).
2. **Subfigures:**
   - **Typst:** Use `#grid(columns: ...)` with explicit `gutter`.
   - **LaTeX:** Use fixed spacing (`\hspace{...}`) rather than `\hfill` when centering subfigures.
3. **Figures, Captions & Float Placement:**
   - Defer Matplotlib/schematic layout rules (zero-overlap clearances, ISO/ASME side-pull leader lines, font sizes) to **`great-graphs`**.
   - **Captions:** Describe what the figure or table shows, and put the takeaway in the body text.
   - **Float placement (LaTeX):** Insert `\FloatBarrier` (`placeins` package) before Discussion and Conclusion so figures stay in their Results section.
4. **Build, Lint & PDF Delivery (`scripts/build_paper.py` + `writecheck`):**
   - For `.tex` files, run `writecheck "<file.tex>" --mode style` before compiling. For `.typ` files, compile to PDF first and run `writecheck "<output.pdf>" --mode style`.
   - Always include a clickable `file://` link to the rendered `.pdf` in chat after compiling.
   - **Typst build:** `typst compile main.typ output/<name>.pdf` (or `make build`).
   - **LaTeX build (`scripts/build_paper.py` relative to this skill's install directory):**
   ```bash
   python3 <skill-dir>/scripts/build_paper.py path/to/main.tex
   ```
   - Compiles with `latexmk -pdf -interaction=nonstopmode -synctex=1` (falling back to `pdflatex`), surfaces `.log` errors on failure, and purges `.aux`, `.log`, `.synctex.gz`, `.fdb_latexmk`, `.fls`, `.bbl`, `.blg`, `.out`, `.toc` on success.
   - Clean-only mode: `python3 <skill-dir>/scripts/build_paper.py path/to/main.tex --clean-only`.

---

## 8. Paper, Thesis & Report Section Architecture

Apply this structure by default across papers, theses, and technical reports. **If a course assignment, thesis template, or journal mandates its own outline/headings, follow that required structure and apply these quality rules within its matching sections:**

1. **Keywords & Title:**
   - Define keywords *first*, then build the title around them for database indexing.
   - Avoid question-mark or sensationalist titles in formal deliverables (save catchy titles for conference talks).
2. **Abstract:**
   - Follow the strict progression: General context $\to$ Problem $\to$ Proposed solution $\to$ Methodology $\to$ Validation/Case study $\to$ Results $\to$ Concluding sentence.
   - The concluding sentence must deliver a clear conclusion/premise verdict (plain takeaway), not just raw numbers.
   - **No future work** in the abstract.
3. **Introduction:**
   - Progress from general background $\to$ specific theme $\to$ **Global vs. Specific Problem** (solve the specific problem as a contribution to the global one) $\to$ **Critical State of the Art** (explicitly state what prior work did *and did NOT* do to expose the gap; use comparison tables with author-chosen columns) $\to$ Research question, novelty, limitations, and reading guide.
   - **Zero equations in the Introduction:** Use prose, conceptual schematics, and summary tables only; save equations for Methodology.
4. **Methodology:**
   - Write for experts (skip basic textbook derivations).
   - Keep formulations general and **agnostic to the specific case study, material, or dataset**.
5. **Results, Implementation & Validation:**
   - Place case-study data collection, pipeline specifics, and experimental setup in *Results* (or *Implementation and Case Study*).
   - Prefer **figures/charts over long tables** (move secondary tables to Appendix or Supplementary Material).
   - Pair a small validation benchmark with a full showcase example.
6. **Conclusions & Citations:**
   - Give a practical, regime-specific breakdown rather than a generic wrap-up.
   - Omit Future Work by default (follow venue/course rules for Future Work and AI/author disclosures).
   - Verify every DOI and citation against primary sources (`consensus-claim-checker`); never trust unverified LLM BibTeX.
   - **BibTeX hygiene:** Protect acronyms with `{...}` and include DOIs/URLs in BibTeX entries.
