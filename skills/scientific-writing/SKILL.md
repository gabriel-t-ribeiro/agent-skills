---
name: scientific-writing
description: Enforces Minimum Viable Complexity (MVC), connected narrative prose, epistemic calibration, strict 1:1 nomenclature (zero synonyms), quick-read abstracts, surgical inline diffs, upright descriptive subscripts, rigorous math/SI-unit formatting, LaTeX invariants (\autoref, subfigure spacing), and automated PDF build/cleanup in scientific articles, technical reports, and dissertations. Use whenever drafting, revising, proofreading, compiling, or reviewing scientific text (LaTeX, Markdown, or Word).
---

# Scientific Writing Skill (MVC + Typst/LaTeX Pipeline)

## 1. Activation & Format Selection
Trigger whenever drafting, revising, proofreading, compiling, or reviewing scientific articles, reports, or dissertations (`.typ`, `.tex`, Markdown, or Word), or building/cleaning PDF outputs.
- **Solo work & open reports:** Default to **Typst** (`.typ`).
- **Collaborative work or required template:** Use **LaTeX** (`.tex`).

---

## 2. Core Principles: Minimum Viable Complexity (MVC)

1. **Clarity is rigor:** Never explain a concept more simply or more complexly than it is. Cut filler, nested clauses, and unnecessary jargon.
2. **Common words & concrete verbs:** Prefer widely understood words and physical action verbs over rare terms or abstract nominalizations, while keeping formal scientific register.
3. **Verdict-first where appropriate:** Lead with the verdict/contrast, numbers, and takeaway in *results, parameter comparisons, and trade-off/decision* paragraphs. Do **not** force this in narrative, context-setting, or nuanced discussion paragraphs.
4. **Connected narrative + Cold-Reader Standard:** Each idea creates the need for the next with nothing announced. Every sentence must make sense on a single straight-through first read (plain role first, max 1–2 new concepts/sentence, no insider shorthand). See [`references/narrative_prose.md`](references/narrative_prose.md).
5. **Readability floor (never game metrics):** Target **FRE ≥ 40** (**45–55** ideal), **FKGL ≤ 12.0** (**10–11.5** ideal), **ASL 18–22 words** (varied rhythm; never chop prose into staccato fragments).
6. **Any-Paper Test:** Cut or anchor any sentence that could appear unchanged in a paper on a different topic (numbers, units, years, scopes, methods, mechanisms, citations).
7. **Figures, tables & equations:** Introduce every numbered element (including annexes) in strict sequential order *before* it appears. Captions identify conditions only (no conclusions). See [`references/latex_typst.md`](references/latex_typst.md) and [`references/evidence_figures.md`](references/evidence_figures.md).

---

## 3. Hard Document Invariants

- **Epistemic calibration & inline claims:** Match certainty to evidence; never leave unbacked empirical/literature claims. See [`references/review_audit.md`](references/review_audit.md).
- **Gap-first SotA & no premature results:** Let your proposed method emerge as the conclusion of the evidence. Never cite pipeline outputs/screening counts before Methodology (outside the Abstract). See [`references/sections.md`](references/sections.md).
- **Document-wide color coherence & relevance:** One fixed color per series/role across all figures; strip template leftovers or generic gap callouts unrelated to your exact claim. See [`references/evidence_figures.md`](references/evidence_figures.md).
- **Zero synonyms & project glossary:** Maintain a working glossary (`GLOSSARY.md` / `nomenclature.md`) even when omitted from the final PDF. Reuse one canonical term per concept and give your proposed method a distinct name.
- **Define once, sentence case:** Define every acronym/symbol **once** on first appearance and use the acronym thereafter. Keep mid-sentence terms and headings in sentence case (capitalize only first word and proper nouns). Never put undefined acronyms or concepts in titles.
- **Active voice for original work:** Use *"we propose"*, *"we implement"*, *"we design"* so novel contributions are unmistakable.
- **Punctuation & lists:**
  - **Semicolons (`;`):** **0** everywhere (prose, captions, tables, figure text). Every occurrence is `HIGH`.
  - **Em-dashes (`—`):** Avoid by default; justified only when pondered (`> 2` per section is `HIGH`). Hyphens and numeric ranges (`10--20`) stay.
  - **Colons (`:`):** Only before an equation or a list.
  - **Lists:** Rare; compare 3+ items over multiple attributes in a table.
  - **No Markdown leaks** (`**...**`, `*...*`) in `.tex` files; avoid bolding terms/acronyms in running prose.
- **Language:** **US English** by default; strict **PT-PT** when Portuguese is required (zero PT-BR calques). See [`references/narrative_prose.md`](references/narrative_prose.md).
- **Two-pass check (mandatory on drafts):** Pass 1 `writecheck <target> --min-ease 40 --max-grade 12` (proxy floor only), then Pass 2 Cold-Reader & Any-Paper rewrite pass surfaced as inline diffs (`~~old~~ **new**`).

---

## 4. Chat-First Drafting & Revision Protocol

1. **No code fences for prose/equations in chat:** Render math natively with KaTeX (`\( ... \)` or `$$ ... $$` on blank lines).
2. **Surgical inline diffs for revisions:** Never dump full paragraphs for small edits; output `~~old~~ **new**` in brief context.
3. **Two-step file writes:** Review prose/diffs in chat first; write `.tex`/`.typ` files only when explicitly instructed.
4. **New/rewritten sections:** Use *Story First* before drafting and *Reverse Outline* after drafting (see [`references/review_audit.md`](references/review_audit.md)).

---

## 5. References (read only what your task needs)

| When you are working on | Read |
| :--- | :--- |
| An abstract, executive summary, or plain-language summary | [`abstract.md`](references/abstract.md) |
| Any other section, titles, keywords, SotA framing, or citations | [`sections.md`](references/sections.md) |
| Body text, Cold-Reader Standard, Any-Paper Test, Pass 2, or PT-PT wording | [`narrative_prose.md`](references/narrative_prose.md) |
| Reviewing claims, hedging, misdirection checks, Story First, or Reverse Outline | [`review_audit.md`](references/review_audit.md) |
| Equations, symbols, subscripts, or units | [`math_notation.md`](references/math_notation.md) |
| Number formats, axes, or table headers | [`iso_80000.md`](references/iso_80000.md) |
| Literature matrices, positioning maps, color coherence, or figure relevance | [`evidence_figures.md`](references/evidence_figures.md) |
| Cross-references, captions, floats, or PDF build in LaTeX/Typst | [`latex_typst.md`](references/latex_typst.md) |
