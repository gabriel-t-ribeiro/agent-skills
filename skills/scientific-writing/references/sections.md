# Section Architecture: Papers, Theses & Reports

Apply this structure by default across papers, theses, and technical reports. **If a course assignment, thesis template, or journal mandates its own outline/headings, follow that required structure and apply these quality rules within its matching sections:**

1. **Keywords & Title:**
   - Define keywords *first*, then build the title around them for database indexing.
   - Avoid question-mark or sensationalist titles in formal deliverables (save catchy titles for conference talks).
2. **Abstract:** Follow [`abstract.md`](abstract.md).
3. **Introduction:**
   - Progress from general background $\to$ specific theme $\to$ **Global vs. Specific Problem** (solve the specific problem as a contribution to the global one) $\to$ **Critical State of the Art** (explicitly state what prior work did *and did NOT* do to expose the gap; use comparison tables with author-chosen columns) $\to$ Research question, novelty, limitations, and reading guide.
   - **Gap-first, not solution-first (avoid premature convergence):** In a state-of-the-art review or background section, do not present your chosen method or solution as already selected across the introduction, figures, comparison tables, or subsection endings. Compare approaches neutrally so the reader arrives at the gap independently, leaving room for critique and alternative paths. Keep your proposed architecture, error/metric definitions, and implementation plan inside *Methodology* (or a separate project plan), never mixed into the review.
   - **Zero equations in the Introduction:** Use prose, conceptual schematics, and summary tables only; save equations for Methodology.
4. **Methodology:**
   - **Write for experts (skip concepts from previous years' textbooks):** In scientific papers, assume the reader already knows established concepts from university and advanced textbooks written years ago. Do not re-explain them; explain only **uncommon concepts, problem-specific adaptations, and what differs in our approach** so an expert can reproduce what we did.
   - Keep formulations general and **agnostic to the specific case study, material, or dataset**.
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
