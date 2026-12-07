---
name: scientific-writing
description: Enforces Minimum Viable Complexity (MVC), strict 1:1 nomenclature (zero synonyms), surgical inline diffs, rigorous math/SI-unit formatting, and active voice for novel contributions in scientific articles, technical reports, and manuscript prose. Use whenever drafting, revising, proofreading, or reviewing scientific text (regardless of whether it is LaTeX, Markdown, or Word).
---

# Scientific Writing Skill (Minimum Viable Complexity)

## 1. Activation Scenarios
Trigger this skill whenever drafting, revising, proofreading, or reviewing:
- Scientific articles, journal manuscripts, or conference papers.
- Technical reports, lab reports, or dissertation prose.
- Abstracts, introductions, methodology sections, or results discussions (in LaTeX, Markdown, or plain prose).

---

## 2. Core Philosophy: Minimum Viable Complexity (MVC)

1. **Never explain something in a more complicated way than it actually is.**
   - Complexity in phrasing is not rigor; clarity is rigor.
   - Cut pseudo-intellectual filler, convoluted sentence nesting, and unnecessary jargon.
2. **Common words over rare exactness.**
   - Even if a rare or hyper-specialized word exists for an action or concept, **do not use it** if a common, widely understood word conveys the same meaning. Uncommon vocabulary slows the reader down and hurts comprehension.
3. **Plain motivation.**
   - State the physical motivation, experimental condition, or algorithmic choice directly so reviewers and practitioners can follow the logic without guessing.

---

## 3. Nomenclature & Revisions

1. **Zero Synonyms (Strict 1:1 Lexical Mapping):**
   - Once a canonical term is introduced for a component, parameter, method, metric, or physical entity, **use that exact term everywhere**.
   - Never alternate terms for stylistic variety (e.g., do not mix *"experimental setup"*, *"test rig"*, *"test bench"*, and *"apparatus"*). Alternating terms misleads reviewers into thinking a different entity or configuration is being discussed.
   - Apply this 1:1 mapping consistently across prose, headings, captions, tables, and docstrings.

2. **Surgical Word-Level Inline Diffs for Revisions:**
   - When the user provides existing text and asks for a revision, correction, or polish, **do not rewrite or dump whole paragraphs** if only specific words or phrases change.
   - Show the sentence in its surrounding context with inline word-level diffs:
     > «... preceding context ~~`old_word`~~ **`new_word`** following context ...»
   - Output full rendered prose only when drafting from scratch.

---

## 4. Math, Notation & Units

1. **Equations are Grammatical Continuations:**
   - An equation is part of the sentence grammar and must end with proper punctuation (`,` if followed by *"where $x$ represents..."*, or `.` if the sentence ends).
2. **Purposeful Equation Numbering:**
   - Number an equation **only** if it is explicitly cross-referenced later (e.g., `\autoref{eq:...}`). Keep one-off or intermediate equations unnumbered (`\[ ... \]` or `equation*`).
3. **Define Every Symbol & Ground Every Index:**
   - Immediately after any equation, explicitly define **all** variables, constants, subscripts, and indices (e.g., *"where $x$ is..., $i$ indexes the frame..."*).
   - Ground matrix/tensor indices and dimensions in plain physical nouns (state what rows, columns, and axes physically represent).
4. **Zero Code Identifiers in Prose:**
   - Never leak raw code variable names, script names, or file extensions (`raw_var_name`, `data_output.csv`, `process_step_v2`) into formal prose. Use mathematical, physical, or algorithmic definitions instead.
5. **Native KaTeX in Chat (Zero Code Blocks):**
   - Never wrap equations or prose drafts inside Markdown code blocks in chat. Render equations natively with `\( ... \)` or `$$ ... $$` on blank lines so they display cleanly for review.
6. **Physical SI Units:**
   - Use physical SI units consistently across all prose, tables, charts, and reported results (e.g., $\text{m}$, $\text{m}^3$, $\text{m/s}$, $\text{Pa}$, $\text{s}$).

---

## 5. Voice, Punctuation & Language

1. **Active Voice for Original Contributions:**
   - Make what you built or discovered unmistakable. Use active phrasing such as *"we propose"*, *"we implement"*, *"we design"*, or *"to solve X without violating Y, we develop..."* instead of ambiguous passive phrasing that sounds like a literature citation.
   - State role divisions explicitly (*"For X, we do A; for Y, we do B"*).
2. **No M-Dashes for Punctuation:**
   - Never use m-dashes (`---` or `--`) for punctuation. Use commas, parentheses, or split into clear sentences. (Hyphens in compound words and en-dashes in numeric ranges or author names remain permitted.)
3. **Language Standard:**
   - **US English** by default for all drafting, analysis, and chat interaction.
   - When a deliverable explicitly requires Portuguese, maintain strict **PT-PT** technical terminology (e.g., *maquinagem*, *arrefecimento*, *apara*, *varrimento*) with zero PT-BR vocabulary or syntax.

---

## 6. Figures & Schematics

- Anchor geometric, physical, and coordinate definitions with a schematic whenever helpful.
- For Matplotlib layout rules, zero-overlap clearances, ISO/ASME side-pull leader lines, and font sizes, defer to the **`scientific-figure-designer`** skill.
