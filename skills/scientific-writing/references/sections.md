# Section Architecture: Papers, Theses & Reports

Apply this classical, immediately recognizable structure (*Introduction*, *State of the Art / Related Work*, *Methodology*, *Results*, *Discussion*, *Conclusions*) by default across papers, theses, and technical reports so readers know intuitively where to find each part. **If a course assignment, thesis template, or journal mandates its own outline/headings, follow that required structure and apply these quality rules within its matching sections:**

1. **Keywords & Title:**
   - Define keywords *first*, then build the title around them for database indexing.
   - Avoid question-mark or sensationalist titles in formal deliverables (save catchy titles for conference talks).
2. **Abstract:** Follow [`abstract.md`](abstract.md).
3. **Introduction:**
   - **Cold-reader openings (every section, especially Introduction):** Every reader is reading cold. Open every section in plain real-world terms so an engineer outside the sub-field immediately understands what is being discussed and why—never open with a cold prior-work reference, an acronym definition, or stacked framework/metric jargon.
   - Progress from general background $\to$ specific theme $\to$ **Global vs. Specific Problem** (solve the specific problem as a contribution to the global one) $\to$ **Critical State of the Art** (explicitly state what prior work did *and did NOT* do to expose the gap; use comparison tables with author-chosen columns) $\to$ Research question, novelty, limitations, and reading guide.
   - **Document-scope alignment:** Match the Abstract, Introduction, and Objectives strictly to *this deliverable's* mandate (e.g., a standalone State-of-the-Art report introduces the literature review and research question, not the dissertation's full methodology). State the practical day-to-day relevance for operators/practitioners in Motivation.
   - **Gap-first, exploratory arc (avoid premature convergence):** In a state-of-the-art review or background section, write in an explanatory, exploratory tone so your work emerges naturally as the *conclusion*. Do not present your chosen method as already selected across the introduction, figures, comparison tables, or subsection endings, and cite your own lab/group's prior work neutrally as ordinary literature. Synthesize **by theme** rather than paper-by-paper, use **neutral engineering criteria** for comparison table columns (never *"similarity to our method"*), state the gap in normal prose around *what existing literature lacks* (avoid jarring colored callout boxes), and document exact search queries and all databases used whenever claiming a systematic protocol. Keep your proposed architecture, error/metric definitions, and implementation plan inside *Methodology* (or a separate work plan).
   - **Objectives & Scope stay generic (no premature results):** Never report screening/filtering counts, sample sizes produced by your pipeline, or study findings inside *Objectives*, *Scope*, or *Motivation* before explaining the methodology that produced them. Save those numbers for *Methodology* (search/protocol outputs) or *Results*.
   - **Zero equations in the Introduction:** Use prose, conceptual schematics, and summary tables only; save equations for Methodology.
4. **Methodology:**
   - **Write for experts (skip concepts from previous years' textbooks):** In scientific papers, assume the reader already knows established concepts from university and advanced textbooks written years ago. Do not re-explain them; explain only **uncommon concepts, problem-specific adaptations, and what differs in our approach** so an expert can reproduce what we did.
   - Keep formulations general and **agnostic to the specific case study, material, or dataset**. Give your proposed method a distinct name separate from the architectural layer it fills. In work plans with risk tables, separate **Mitigation** (preventive) and **Contingency** (fallback) into distinct columns and ensure neither contradicts earlier scope assumptions.
5. **Results, Implementation & Validation:**
   - Place case-study data collection, pipeline specifics, and experimental setup in *Results* (or *Implementation and Case Study*).
   - Prefer **figures/charts over long tables** (move secondary tables to Appendix or Supplementary Material).
   - Pair a small validation benchmark with a full showcase example.
6. **Conclusions & Citations:**
   - Give a practical, regime-specific breakdown rather than a generic wrap-up.
   - Omit Future Work by default (follow venue/course rules for Future Work and AI/author disclosures).
   - Verify every DOI and citation against primary sources (`consensus-claim-checker`); never trust unverified LLM BibTeX.
   - **Lean citations (skip superseded predecessors):** For general background or superseded methods, cite a newer consolidating source (such as a recent review or PhD thesis) rather than a chain of older predecessor papers you have not read in full. Reserve primary-source citations for specific equations, methods, or datasets you use directly.
   - **BibTeX hygiene:** Protect acronyms with `{...}` and include DOIs/URLs in BibTeX entries.
7. **Cross-Element Consistency & Forward-Leak Audit:**
   - **Standalone manuscript:** Never refer to the current manuscript as *"Paper 1"* or cite unpublished/unwritten future papers.
   - **Deterministic forward-leak scan (no premature results):** Outside the Abstract, scan every section *before* Methodology (especially Objectives, Scope, and Motivation) and classify every quantitative count or outcome: keep only cited background facts or fixed problem specs; move or generalize everything produced by your own work (e.g., *"screens N publications, cites M"* belongs in Methodology/Results, while Objectives/Scope stays generic).
   - **Cross-element consistency & self-contradiction audit:** Before finalizing, verify that (1) every rating, zone, query, feedback arrow, and variable name agrees across body text, tables, and figures with zero contradictions, and (2) no risk, contingency, or later claim contradicts an assumption or scope boundary stated earlier. In risk tables, separate **Mitigation** (preventive) and **Contingency** (fallback) into distinct columns.
