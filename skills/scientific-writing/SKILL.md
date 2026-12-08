---
name: scientific-writing
description: Enforces Minimum Viable Complexity (MVC), epistemic calibration, strict 1:1 nomenclature (zero synonyms), surgical inline diffs, upright descriptive subscripts, rigorous math/SI-unit formatting, LaTeX invariants (\autoref, subfigure spacing), and automated PDF build/cleanup in scientific articles, technical reports, and dissertations. Use whenever drafting, revising, proofreading, compiling, or reviewing scientific text (LaTeX, Markdown, or Word).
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
4. **Connected narrative flow & sentence rhythm:**
   - Target $\le 30$ words per sentence in prose; split overloaded or chained clauses into two sentences linked by explicit transitions (*"Therefore,"*, *"However,"*, *"In turn,"*, *"Finally,"*).
   - State the physical mechanism and simulation/boundary assumptions *before* citing raw dimensions, tolerances, or metrics so the reasoning is effortless to follow.

---

## 3. Epistemic Calibration & Peer-Review Posture

Calibrate every claim against its empirical evidence:
- **Limited samples / preliminary tests:** Mandate scientific hedging (*"preliminary observations suggest"*, *"these early results tentatively indicate"*, *"should be interpreted with caution"*). State the physical or experimental constraint (small dataset, sensor noise, optical blur) as the probable cause before drawing a conclusion.
- **Comprehensive benchmarks / physical laws:** Use confident active voice (*"we demonstrate"*, *"this eliminates"*).
- **Defensive peer-review posture:** Never overclaim generality beyond the tested regime. Frame performance drops through physical and data-distribution mechanics rather than vague black-box failures.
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

---

## 5. Nomenclature, Voice & Punctuation

1. **Zero Synonyms (Strict 1:1 Lexical Mapping):**
   - Once a canonical term is introduced for a component, parameter, method, metric, or physical entity, **use that exact term everywhere** across prose, headings, captions, tables, and docstrings (e.g., always *"experimental setup"*, never alternating with *"test rig"* or *"apparatus"*).
2. **Define Acronyms & Non-Standard Terms (Never Undefined in Titles):**
   - Define every acronym and non-standard concept term on its first appearance in the prose (e.g., *"reinforcement learning (RL)"*), and **use the acronym consistently thereafter** (e.g., *"RL"* everywhere after, never reverting to the full phrase).
   - **No undefined terms in titles:** Never use an acronym or non-standard concept word in a section, subsection, or figure/table title unless it has already been defined in the preceding text.
2. **Active Voice for Original Contributions:**
   - Make novel work unmistakable: use *"we propose"*, *"we implement"*, *"we design"*, *"For X, we do A; for Y, we do B"* rather than ambiguous passive phrasing that sounds like a citation.
3. **No M-Dashes or Markdown Leaks in LaTeX:**
   - Never use m-dashes (`---` or `--`) for punctuation. Use commas, parentheses, or split sentences. (Hyphens in compound words and en-dashes in numeric ranges like `10--20` are permitted.)
   - Never leave Markdown syntax (`**...**`, `*...*`) in `.tex` files, and avoid bolding material names or acronyms in running prose.
4. **Language Standard:**
   - **US English** by default.
   - When a deliverable explicitly requires Portuguese, maintain strict **PT-PT** technical terminology and avoid PT-BR/English calques (`rastreio` not `rastreamento`, `resolvendo` not `solucionando`, `desempenho` not `performance`, `previstas` not `preditas`, `maquinagem` not `usinagem`, `arrefecimento` not `resfriamento`, `varrimento` not `varredura`).

---

## 6. Math, Notation & Units

1. **Upright Descriptive Subscripts vs. Italic Indices:**
   - Any subscript that **characterizes or labels** a variable with a word or abbreviation must be **upright (non-italic)**: `\text{...}` in LaTeX (e.g., $\alpha_{\text{eff}, y}$, $T_{\text{onset}}$) or quoted text in Typst (e.g., `$alpha_("eff", y)$`, `$h_"min"$`).
   - Keep mathematical **index or coordinate variables** italic (e.g., $y$, $i$, $j$, $t$).
2. **Equations are Grammatical Continuations:**
   - Punctuate every equation as part of the sentence (`,` if followed by *"where $x$ represents..."*, `.` if ending the sentence).
3. **Purposeful Equation Numbering:**
   - Number an equation **only** if cross-referenced later (`\begin{equation}` + `\autoref{eq:...}` in LaTeX; `<eq:...>` + `@eq:...` in Typst). Keep one-off or intermediate steps unnumbered.
4. **Define Every Symbol & Ground Every Index:**
   - Immediately after any equation, define **all** variables, constants, subscripts, and indices, and ground matrix/tensor dimensions in plain physical nouns.
5. **Zero Code Identifiers in Prose:**
   - Never leak raw script names, file extensions, or code variables (`raw_var_name`, `data_output.csv`) into formal prose.
6. **Physical SI Units:**
   - Use physical SI units consistently across prose, tables, and charts (e.g., $\text{m}$, $\text{m}^3$, $\text{m/s}$, $\text{Pa}$, $\text{s}$).

---

## 7. Typst & LaTeX Formatting & Build Pipeline

1. **Cross-References:**
   - **Typst:** Use `@fig:...`, `@tab:...`, `@sec:...`, `@eq:...` and `#cite(<key>, form: "prose")`.
   - **LaTeX:** Always use `\autoref{fig:...}`, `\autoref{tab:...}`, `\autoref{sec:...}`, `\autoref{eq:...}` (never `Fig.~\ref{...}` or `Eq.~\eqref{...}`).
2. **Subfigures:**
   - **Typst:** Use `#grid(columns: ...)` with explicit `gutter`.
   - **LaTeX:** Use fixed spacing (`\hspace{...}`) rather than `\hfill` when centering subfigures.
3. **Figures Cross-Reference:** Defer Matplotlib/schematic layout rules (zero-overlap clearances, ISO/ASME side-pull leader lines, font sizes) to **`scientific-figure-designer`**.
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
   - Omit Future Work by default (follow venue/course rules for Future Work and AI/author disclosures).
   - Verify every DOI and citation against primary sources (`consensus-claim-checker`); never trust unverified LLM BibTeX.
