---
name: latex-paper-builder
description: End-to-end academic manuscript authoring, epistemic calibration (hedging vs. certainty), compiling, and automated cleanup pipeline. Enforces critical scientific thinking, peer-review defensibility, strict rules (autoref, subfigure spacing, SI units, formula definitions, zero synonyms, no m-dashes), and purges auxiliary build files (.aux, .log, .fls). Use whenever drafting, editing, compiling, or troubleshooting academic papers, reports, or dissertations.
---

# LaTeX Paper Builder Skill: Manuscript Authoring & Build Pipeline

This skill automates the compilation, debugging, and authoring standards of academic manuscripts, journal articles, and dissertations. It guarantees rigorous peer-review defensibility, epistemic calibration, clean git directories, and adherence to top-tier engineering publishing standards.

---

## 1. Activation Scenarios

Trigger this skill when:
- Drafting, editing, polishing, or expanding text for scientific articles, reports, or dissertations (`.tex` or academic markdown).
- Compiling manuscripts to PDF (e.g. *"compila o artigo"*, *"gera o pdf do paper"*).
- Diagnosing LaTeX build errors (`! Undefined control sequence`, missing bib references).
- Cleaning up auxiliary build files (`.aux`, `.log`, `.synctex.gz`, `.fls`, `.bbl`, etc.).

---

## 2. Scientific Tone, Critical Thinking & Epistemic Calibration

When drafting or refining scientific prose, the agent must exercise critical peer-review awareness rather than generating generic AI text. Every claim must be calibrated against its empirical evidence:

### A. Epistemic Calibration (Certainty vs. Scientific Hedging)
* **Statistical Maturity & Sample Size Awareness:**
  * When results derive from **limited sample sizes, preliminary tests, compact training sets, or few representative frames**, **MANDATE scientific hedging**:
    - Use calibrated epistemic markers: *"preliminary observations suggest"*, *"these early results tentatively indicate"*, *"it is plausible that"*, *"should be interpreted with caution rather than as a definitive limit"*, *"appears more susceptible to..."*.
    - Explicitly state the physical/experimental constraint (e.g., small dataset, sensor noise, optical blurring) as the primary probable cause before drawing a conclusion.
  * When results are backed by **comprehensive benchmarks, full datasets, or strict physical laws** (e.g., mass/energy conservation, 40+ unit test passes):
    - Use confident, active declarative voice (*"the framework achieves"*, *"we demonstrate"*, *"this eliminates"*).
* **Defensive Peer-Review Posture:**
  - Anticipate Reviewer 2 or committee scrutiny. Never overclaim generality beyond the tested regime.
  - Frame performance drops not as mysterious AI black-box failures, but through **physical and data-distribution mechanics** (e.g., absence of small-scale curvature gradients, boundary defocus, domain shift).

### B. Chat-First Drafting Protocol (Strict Clean Prose Contract)
When drafting, rewriting, or proposing sections for an article, report, or dissertation:

1. ❌ **ABSOLUTE BAN: ZERO CODE BLOCKS IN CHAT OUTPUT**
   - **DO NOT USE BACKTICKS FOR PROSE OR EQUATIONS.**
   - NEVER wrap any part of the text or equations inside markdown code fences:
     - ❌ ```` ```latex ... ``` ````
     - ❌ ```` ```tex ... ``` ````
     - ❌ ```` ```markdown ... ``` ````
     - ❌ ```` ```text ... ``` ````
     - ❌ ```` ``` ... ``` ````
   - Monospace code fences prevent KaTeX from rendering, break word wrapping, and destroy reading comfort.
   - If an answer contains a code fence wrapping the prose or math, it is considered an **invalid response**.

2. 🔍 **Universal Word-Level Inline Diffs (Universal Revision Contract):**
   - **Trigger:** Whenever the user provides existing text and asks for a revision, correction, proofreading, stylistic polish, or specific adjustment (e.g. *"correct this"*, *"adjust this sentence"*, *"improve clarity here"*, *"change X to Y"*).
   - **Distinction:** This applies whenever existing prose is already present—unlike zero-shot generation requests (*"write a paragraph on X"* with no prior text).
   - **The Rule:** **NEVER replace entire paragraphs or output full-line red/green blocks if only specific words or phrases are being modified.**
   - **Exact Output Format:** Embed the change directly within its surrounding sentence context, highlighting exclusively the substituted terms:
     > «... preceding sentence context ~~`old_word`~~ **`new_word`** following sentence context ...»
   - **Scope:** Applies universally across **ALL languages (English, Portuguese, etc.)**, all manuscript sections, and all technical complexity levels. It allows the author to spot the surgical correction instantly without re-reading unaffected text.

3. 🇵🇹 **European Portuguese (PT-PT) Polishing & Anti-Calque Rules (when editing PT texts):**
   - Eliminate Brazilianisms and direct literal calques from English:
     - Replace `rastreamento` $\to$ `rastreio`
     - Replace `solucionando` $\to$ `resolvendo`
     - Replace `performance` $\to$ `desempenho`
     - Replace `preditas` $\to$ `previstas`
     - Replace `fotogramas` $\to$ `imagens` (ou `quadros`)
     - Replace `usinagem` $\to$ `maquinagem`
     - Replace `resfriamento` $\to$ `arrefecimento`
     - Replace `varredura` $\to$ `varrimento`
   - Preserve rigorous fluid mechanics and engineering nomenclature: keep `esteira` (wake flow), `deslizamento` (sliding bubbles), and standard acronyms (`KDE`, `EDT`, `DFD`, `RA`).
   - Connect experimental measurements to physical macroscopic models (e.g., drift-flux closure models, true phase distribution $u_g$). Value the custom-developed software as an integrated diagnostic platform rather than isolated scripts.

4. ✅ **MANDATORY: 100% NATIVE MARKDOWN & RENDERED KATEX MATH**
   - Deliver the content directly in the chat body as standard formatted Markdown.
   - **Equations and variables must be rendered live via KaTeX:**
     - Inline math: `\( \sigma = \frac{F}{A} \)` or `$ \sigma = \frac{F}{A} $` (renders as \( \sigma = \frac{F}{A} \)).
     - Display / block equations on their own lines:
       ```
       \[
       E = m c^2
       \]
       ```
       or
       ```
       $$
       E = m c^2
       $$
       ```
       (Do NOT wrap these in backticks; place the `$$` or `\[` directly on blank lines so the chat engine renders the KaTeX visually).
   - Use bold for run-in headings (e.g. **Slug Specialist Observation:**).
   - Use clean inline markers for citations and references (e.g., `[seong2023automated]` or `\cite{seong2023automated}`, `\autoref{fig:slug_tracking}`) without any backticks around them.

5. **The Two-Step Workflow:**
   - **Step 1 (Review Phase):** Output clean, fully-rendered prose, word-level diffs (`~~old~~` **`new`**), and visual math in chat. Zero code blocks.
   - **Step 2 (Commit Phase):** ONLY write raw `.tex` syntax to the file system using `write_file` or `edit_file` when the user explicitly commands it (e.g., *"add this to main.tex"*). Never dump the `.tex` file contents in chat as a code block substitute.

---

## 3. Strict Manuscript Authoring Invariants

When writing or reviewing LaTeX text:

1. **Equation Grammar, Numbering & Citation Protocol (Golden Rule of Equations):**
   - **Equations are Grammatical Parts of Sentences:** Equations must never sit isolated without grammatical connection. Punctuate equations naturally (e.g. trailing comma if followed by *"where \(x\) is..."*, or trailing period if concluding a thought).
   - **Numbered Equations (`\begin{equation}`):** 
     - ONLY number an equation if it is referenced elsewhere in the text (e.g., using `\autoref{eq:...}`).
     - If an equation is assigned a number (e.g., (1)), that number **must serve an explicit navigational purpose** later in the manuscript.
   - **Unnumbered Equations (`\begin{equation*}` or `\[ ... \]`):**
     - If an equation is introduced contextually as a natural continuation of the sentence (e.g., *"The continuity equation is defined as:"* or *"The kinetic energy is given by:"*) and is **never cited again** in subsequent sections, **it MUST NOT be numbered**.
     - Leaving one-off equations unnumbered avoids cluttering the paper's equation index.
   - **Direct Introduction vs. Cross-Reference:**
     - It is completely valid to introduce an equation directly in the prose flow without a preceding `\autoref{...}` call. 
     - Only call `\autoref{eq:...}` when actively cross-referencing an equation from a different paragraph, sentence, or section (e.g., *"Substituting into \autoref{eq:continuity}, we obtain..."*).

2. **Cross-References (`\autoref`):**
   - **Always** use `\autoref{fig:...}`, `\autoref{tab:...}`, `\autoref{sec:...}`, and `\autoref{eq:...}` for explicit citations.
   - **Never** write `Fig.~\ref{...}`, `Figure~\ref{...}`, or `Eq.~\eqref{...}`.
   - *Reason:* `\autoref` turns the entire noun phrase into a clickable hyperlink anchor.
3. **Formula & Notation Rigor:**
   - Every formula must have **all components, variables, indices, and constants explicitly defined** immediately in the surrounding text (e.g., *"where \(x\) represents..., \(y\) is..."*).
   - Zero internal code artifacts (e.g. script names, function variables) in prose. Use proper physical/mathematical notation.
3. **Punctuation & Clarity:**
   - **No M-Dashes (`---` or `--`):** Forbidden for punctuation in prose. Use commas, parentheses, or rewrite as direct sentences. (En-dashes for numerical ranges like `10--20` are permitted).
   - **Active Voice for Original Contributions:** Use deliberate phrasing: *"we develop"*, *"we propose"*, *"we design"* to eliminate ambiguity regarding what is original vs. cited.
4. **Subfigure Formatting:**
   - Use fixed spacing (`\hspace{...}`) rather than rubber spaces (`\hfill`) when centering subfigures.
5. **Universal Rule of Single Identification (Zero Synonyms):**
   - Strictly 1:1 lexical mapping for all components (e.g. always *"experimental setup"*, never alternating with *"test rig"* or *"test bench"*).

---

## 4. Automated Build & Clutter Purge Pipeline

Use the bundled automation script [build_paper.py](scripts/build_paper.py) to compile and purge auxiliary clutter in a single step:

```bash
python3 .agents/skills/latex-paper-builder/scripts/build_paper.py path/to/main.tex
```

### What the script executes:
1. Runs `latexmk -pdf -interaction=nonstopmode -synctex=1` (or falls back to `pdflatex`).
2. If compilation fails, parses the `.log` and surfaces the exact error lines and line numbers.
3. Upon success, **automatically purges all auxiliary clutter files**:
   - Removes `.aux`, `.log`, `.synctex.gz`, `.fdb_latexmk`, `.fls`, `.bbl`, `.blg`, `.out`, `.toc`, etc.
   - **Leaves ONLY** the source files (`.tex`, `.bib`, images) and the compiled target `.pdf`.

To run only the cleanup without building:
```bash
python3 .agents/skills/latex-paper-builder/scripts/build_paper.py path/to/main.tex --clean-only
```
