---
name: scientific-writing
description: Enforces Minimum Viable Complexity (MVC), connected narrative prose, epistemic calibration, strict 1:1 nomenclature (zero synonyms), quick-read abstracts, surgical inline diffs, upright descriptive subscripts, rigorous math/SI-unit formatting, LaTeX invariants (\autoref, subfigure spacing), and automated PDF build/cleanup in scientific articles, technical reports, and dissertations. Use whenever drafting, revising, proofreading, compiling, or reviewing scientific text (LaTeX, Markdown, or Word).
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
2. **Common words & concrete physical verbs over rare exactness or abstract noun chains.**
   - Even if a rare or hyper-specialized word exists for an action or concept, **do not use it** if a common, widely understood word conveys the same meaning. Uncommon vocabulary slows the reader down and hurts comprehension.
   - Prefer concrete physical verbs over chains of abstract nominalizations (e.g., *"pressure shifts the mean width without straightening the wall"* rather than *"induces an alteration in dimensional conformity"*), while keeping formal scientific register (never casual or colloquial wording).
3. **Plain motivation & decision framing.**
   - State the physical motivation, experimental condition, or algorithmic choice directly so reviewers and practitioners can follow the logic without guessing.
   - **Verdict-first for results & engineering decisions:** In results, parameter comparisons, and trade-off/decision paragraphs, lead with the verdict or contrast, support it with the numbers, and close with the physical takeaway (what changes and what does not). Do **not** force this pattern in narrative, context-setting, or nuanced discussion paragraphs where background needs to come first.
4. **Narrative thread:** Each idea creates the need for the next, with nothing announced. The reader is led to understand the work sentence by sentence, even when the subject changes.
   - **Scope:** body text of reports, papers, and dissertations, in English and PT-PT. It does not cover slides, captions, tables, vault notes, or chat.
   - **The link comes from the ideas.** A result, limitation, or repeated idea leads on to what follows. Use a connector only for a real contrast, cause, or consequence, and never announce the next step (*"We now analyze the defocus"*).
   - **New sections** only need their reason to be clear. Do not force a bridge sentence.
   - **Sentence length & readability targets (floor only — never game metrics):** Aim for **ASL ≤ 15–17 words**, **FRE ≥ 40** (**45–55** target), and **FKGL ≤ 12.0** (**10–11.5** target). Complexity is never a positive; the more clearly a complex topic reads on a first pass, the stronger the writing. Passing `FRE`/`FKGL` is a *necessary floor*, **never** proof of comprehension: short sentences packed with undefined jargon still fail.
   - **The Cold-Reader Standard (universal, every sentence & every section — harsh pass/fail):** By definition, **every reader other than the author is reading cold**—they have never seen your code, your notes, your earlier drafts, or any prior paper.
     - **Single-pass comprehension:** Every sentence across the entire document must make complete sense on a single straight-through first read, with zero backtracking and zero concepts falling out of the sky.
     - **Plain role before technical name (max 1–2 new concepts per sentence):** Ground the real-world idea or role first, then introduce at most 1–2 new technical terms per sentence. Never stack multiple unfamiliar metrics, methods, or acronyms into one sentence.
     - **Zero insider shorthand anywhere:** Never rely on internal project labels, unexplained headings, or assumed prior-paper context; every section, heading, and sentence must stand on its own.
     - **Clean openings for every section and paragraph:** Never open any section or paragraph with a cold prior-work reference, an acronym definition, or stacked framework/metric jargon before orienting the reader in plain words.
   - Before drafting or rewriting body text, read [`references/narrative_prose.md`](references/narrative_prose.md) for patterns from published papers and a PT-PT example. Never use the user's own recent reports as a style model.
   - State the physical mechanism and simulation/boundary assumptions *before* citing raw dimensions, tolerances, or metrics so the reasoning is effortless to follow.
5. **Introduce every numbered figure, table, and equation in the prose before it appears:**
   - Never drop a figure or table into the document to introduce itself, and leave no orphaned numbered figures, tables, or equations (if an element is never referenced, remove or unnumber it).
   - Cite numbered elements in **strict sequential order** (`Figure 1` before `Figure 2`, `Table 1` before `Table 2`), use capitalized consistent labels (`\autoref{...}`, `@...`, or `Figure~1` / `Table~2` / `Eq.~(3)`), and integrate *what* to notice rather than dumping a bare reference. Place figures and tables after (typically right after) their first mention.
   - **Captions identify; main text interprets (all formats):** Captions state only what the figure/table is and the conditions needed to read it standalone (1–2 sentences, ~15–40 words as a ceiling, no conclusions); trends, mechanisms, takeaways, and caveats belong in the body prose. See [`references/latex_typst.md`](references/latex_typst.md) for the full caption checklist, length ceilings, and self-check.
   - **Annexes / appendices follow the same rule from the main body:** Keep annexes light on prose (figures, tables, datasheets, or derivations only) and introduce every annexed figure, table, or element directly in the main body prose (e.g., *"Annex A (Figure A.1) shows..."*) so no annexed element is left orphaned.

---

## 3. Epistemic Calibration & Peer-Review Posture

Calibrate every claim against its empirical evidence:
- **Limited samples / preliminary tests:** Mandate scientific hedging (*"preliminary observations suggest"*, *"these early results tentatively indicate"*, *"should be interpreted with caution"*). State the physical or experimental constraint (small dataset, sensor noise, optical blur) as the probable cause before drawing a conclusion.
- **Comprehensive benchmarks / physical laws:** Use confident active voice (*"we demonstrate"*, *"this eliminates"*).
- **Defensive peer-review posture:** Never overclaim generality beyond the tested regime. Frame performance drops through physical and data-distribution mechanics rather than vague black-box failures.
- **Standalone manuscript:** Never refer to the current manuscript as *"Paper 1"* or cite unpublished/unwritten future papers.
- **Inline claim verification:** Flag any empirical, material-behavior, or literature claim not directly observed in simulation outputs or primary project data during drafting—never leave an unbacked assertion. Back it first against your curated sources (Zotero via `zotero-note-extractor` or your curated PDFs via `notebooklm-claim-checker`), falling back to `consensus-claim-checker` when public literature search is needed.
- **Earn-your-spot relevance check (text & figures):** Strip or mute any sentence, label, callout, or visual highlight inherited from a template, reference, or broader survey that does not serve this manuscript's exact claim—unearned details dilute focus and invite questions about work you are not doing. Use accent emphasis strictly to mark where this study actually works, never to advertise generic or unaddressed gaps.
- **Gap-first, explanatory & exploratory arc (literature reviews & state of the art):** Write in an explanatory, exploratory tone so your proposed work emerges as the *conclusion* of the evidence rather than closing the discussion early. Do not let a predetermined chosen solution dominate the introduction, overview figures, comparison tables, or subsection endings; treat prior work from your own lab/group neutrally as ordinary literature. Keep proposed architecture, error definitions, and implementation roadmaps inside Methodology.
- **No premature results (deterministic forward-leak check):** Outside the Abstract, never state empirical outcomes, screening/filtering counts, dataset sizes produced by your workflow, or performance metrics before the methodology that generated them is introduced. During drafting and review, scan every section *before* Methodology (especially Objectives, Scope, and Motivation) and classify every quantitative count or outcome: keep only cited background facts or fixed problem specs; move or generalize everything produced by your own work (e.g., *"screens N publications, cites M"* belongs in Methodology/Results, while Objectives/Scope stays generic).
- **Cross-element consistency & self-contradiction audit:** Before finalizing, verify that (1) every rating, zone, query, feedback arrow, and variable name agrees across body text, tables, and figures with zero contradictions, and (2) no risk, contingency, or later claim contradicts an assumption or scope boundary stated earlier. In risk tables, separate **Mitigation** (preventive) and **Contingency** (fallback) into distinct columns.
- **Document-wide color coherence (all figures, subplots & schematics):** Assign each physical quantity, series, or role (e.g., measured vs. predicted, operational bounds, baseline vs. proposed) **one fixed color across the entire work**. Never change a series' color between subplots or figures (e.g., predictions in blue in Figure 1 and red in Figure 3); define the color mapping once in the project's plotting style or glossary and reuse it everywhere.
- **Reader misdirection & consequence check:** During drafting and review, flag words, metaphors, or ambiguous phrasings that are technically defensible but could pull a reader or evaluator toward the wrong mental model (e.g., *"o condutor pesa mais de 40% do custo"* evoking physical weight instead of cost share, *"capilaridade"* in a transport context, or a literal limitation sentence not explicitly tied to the solution). Only flag genuine misreading risks—never nitpick clear technical terms. For each flagged phrase, report:
  1. **Phrase in context.**
  2. **Likely misread / consequence** (what a rushed reviewer might mistakenly assume or doubt).
  3. **Clearer alternative** using plain, literal wording as a surgical inline diff (`~~old~~ **new**`).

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

1. **Zero Synonyms & Project Glossary (Single Source of Truth):**
   - Maintain a working project glossary (`GLOSSARY.md` or `nomenclature.md`) listing every acronym, canonical term, and mathematical symbol—**even when the final report omits a printed nomenclature table**.
   - Once a canonical term is introduced for a component, parameter, method, metric, or physical entity, **use that exact term everywhere** across prose, headings, captions, tables, and docstrings (e.g., always *"experimental setup"*, never alternating with *"test rig"* or *"apparatus"*). Give your proposed method a distinct name separate from the architectural layer it occupies.
   - Before introducing a new symbol or near-synonym (e.g., $h_{\mathrm{low}}$ vs. $h_{\mathrm{min}}$, $\Delta t$ vs. step $k$ vs. $k+j$), check the glossary: reuse existing notation or explicitly define the difference on first use.
2. **Define Acronyms, Symbols & Specifics (Once Only, Sentence Case, General → Specific):**
   - Define every acronym and non-standard concept term **once** on its first appearance in the prose (e.g., *"reinforcement learning (RL)"*), and **use the acronym consistently thereafter** across body text, tables, captions, and figure labels (never redefine or repeatedly spell it out later).
   - **Sentence case mid-sentence and in headings:** Never capitalize common technical phrases mid-sentence (e.g., write *model predictive control*, *depth from defocus*) or use Title Case on every word in section/subsection headings and TOC entries; capitalize only the first word and proper nouns.
   - **Zero "dropped-from-the-sky" specifics:** Always introduce the general concept or role *before* naming a specific tool or method. Qualify ambiguous generic nouns (*day-ahead pumping schedule*, not bare *schedule*). Never chain undefined technical variants (*"deterministic, scenario-based, economic, and event-triggered..."*) without briefly distinguishing what each adds. Define every mathematical symbol/index and cite every software tool on first mention.
   - **No undefined terms in titles:** Never use an acronym or non-standard concept word in a section, subsection, or figure/table title unless it has already been defined in the preceding text.
   - **Plain definitions:** Define non-obvious methods and tests in one plain sentence on first mention.
   - **Bridging analogies for narrow domain terms:** When a precise technical term (e.g., *array-shape bugs*, *CLI wrapper failures*) may feel opaque to broader readers, pair it **once** with a short, hedged parenthetical analogy to a widely understood concept: *"<canonical term> (informally analogous to <familiar concept>)"*. Keep strict 1:1 nomenclature (state the canonical term first and use only that term afterward), always hedge the mapping (*informally analogous to*, *conceptually similar to*, *acting here as*), keep it to 3–8 words, and use it sparingly (at most one or two per subsection).
3. **Active Voice for Original Contributions:**
   - Make novel work unmistakable: use *"we propose"*, *"we implement"*, *"we design"*, *"For X, we do A; for Y, we do B"* rather than ambiguous passive phrasing that sounds like a citation.
4. **Prose, Table, Caption & Figure Punctuation, Lists & Markdown Leaks:**
   - **No dashes or semicolons anywhere** (prose, captions, tables, and figure text alike; target is **0**, every occurrence is `HIGH` — tolerate rare exceptions only when genuinely required). Rewrite into short, standalone sentences with a clear beginning and end, using commas or parentheses only when natural. Do not just swap a semicolon for a full stop. Hyphens inside words (*state-of-the-art*, *verificou-se*) and numeric ranges like `10--20` stay.
   - **Colons** only before an equation or a list.
   - **Mandatory Two-Pass Editing Workflow (Mechanical Floor + Cold-Reader Rewrite):**
     - **Pass 1 — Mechanical floor (`writecheck`):** Before delivering any report or article draft (works directly on `.tex`, `.typ`, `.md`, and `.pdf`), run `scholar-kit` `writecheck <target> --min-ease 40 --max-grade 12` and fix flagged `HIGH`/`MEDIUM` findings (`PROSE_SEMICOLON`, `PROSE_DASH`, `REPEATED_ACRONYM_DEF`, `MID_SENTENCE_CAPITAL`, `COLD_OPEN_JARGON`, `PREMATURE_RESULT`, `LONG_SENTENCE`). Enforce **FRE ≥ 40** (**45–55** target) and **FKGL ≤ 12.0** (**10–11.5** target), with a natural **ASL around 18–22 words** (varied rhythm mixing short topic/transition sentences with connected 20–26 word explanations; break 30+ word overloaded sentences, but **never chop connected prose into tiny staccato sentences just to chase ASL**—improve readability by simplifying heavy wording and keeping a clear guiding line of thought). Treat Pass 1 strictly as a **proxy floor**, never proof that a first-time reader can follow the text easily.
     - **Pass 2 — Mandatory Cold-Reader Rewrite Pass:** Even when Pass 1 is completely green, read every paragraph straight through as a first-time cold reader and tighten sentences that feel stiff, stacked, or slow to parse. Target four sentence-level friction patterns (worked examples in [`references/narrative_prose.md`](references/narrative_prose.md)):
       1. *Noun-stack → action verb:* turn abstract noun chains into what the subject physically or computationally does (*"had a lower cache hit rate"* → *"hit the cache less often"*).
       2. *Weak glue (`and`) → explicit logical link:* replace flat `and` coordination with the real causal or contrast relation (`Because`, `whereas`, `so that`).
       3. *Vague referent → named anchor:* replace unanchored comparatives or generic nouns (*"matching cache rates"*, *"this value"*) with the exact entity (*"matching Hydrogen's cache rate"*).
       4. *Buried actor → actor and action up front:* lead the clause with who acts and what happens instead of hiding it behind a long abstract lead-in.
     - **Review forcing function:** Never stop a review at *"writecheck passed."* Always surface the highest-impact Pass-2 comprehension upgrades as surgical inline diffs (`~~old~~ **new**`) on sentences that already passed `writecheck`, or state explicitly that every paragraph was checked and no friction remains.
   - **Lists are uncommon.** They take space and read as informal, so use one only when separating the items clearly improves understanding. This is a judgement, not a ban. Compare three or more items over several attributes in a table, and keep any list a required template asks for.
   - Never leave Markdown syntax (`**...**`, `*...*`) in `.tex` files, and avoid bolding material names or acronyms in running prose.
5. **Language Standard:**
   - **US English** by default.
   - When a deliverable explicitly requires Portuguese, maintain strict **PT-PT** technical terminology and avoid PT-BR/English calques (`rastreio` not `rastreamento`, `resolvendo` not `solucionando`, `desempenho` not `performance`, `previstas` not `preditas`, `maquinagem` not `usinagem`, `arrefecimento` not `resfriamento`, `varrimento` not `varredura`).

---

## 6. References: read the one your task needs

Read the matching file **before** writing or reviewing that part. Skip the others.

| When you are working on | Read |
| :--- | :--- |
| An abstract, executive summary, or plain-language summary | [`abstract.md`](references/abstract.md) |
| Any other section, or a title, keywords, or citations | [`sections.md`](references/sections.md) |
| Body text (drafting or rewriting) | [`narrative_prose.md`](references/narrative_prose.md) |
| Equations, symbols, subscripts, or units | [`math_notation.md`](references/math_notation.md) |
| Number formats, axes, or table headers | [`iso_80000.md`](references/iso_80000.md) |
| Cross-references, captions, floats, or a PDF build in LaTeX or Typst | [`latex_typst.md`](references/latex_typst.md) |

A full paper review uses all of them, one section at a time.
