# Evidence Figures: Literature Coverage Matrices, Positioning Maps, and Synthesis Visuals

Use this reference whenever designing, auditing, or revising figures that synthesize literature, compare paradigms, or justify a research gap (in any engineering domain). Visual styling and plotting code belong in `great-graphs`; this file governs **what makes a figure scientifically informative and non-contradictory**.

---

## 1. Literature Coverage & Gap Matrices

A coverage matrix maps **method families** (rows) against **operational or engineering criteria** (columns) across a corpus of studies. Done poorly, it hides the gap behind marginal counts or padded rows. Follow these four rules:

1. **Include a conjunction (`AND`) column — never marginal `OR` columns alone.**
   - Independent yes/no columns show the landscape (*who addresses each criterion in isolation*), not whether any study satisfies them together.
   - Add a visually separated rightmost column (thin divider + dashed frame) titled **`All N criteria combined (1 to N)`** reporting the exact count of studies that satisfy **all** criteria simultaneously.
   - Keep the column neutral: show `"No papers"` (`0`) cleanly without slapping `"This work"` or `"Proposed"` stickers on zero cells in a State of the Art review.

2. **Scope-match rows to columns (zero empty rows, zero cherry-picked rows).**
   - Every row must belong to the same operational domain as the columns. If all columns evaluate a specific regime (e.g., transient control, real-time operation, experimental validation), omit families outside that regime rather than rendering an all-zero row. State the omitted count and reason in the caption so corpus totals stay transparent.
   - Map rows 1-to-1 to the neutral method families reviewed in the prose. Never isolate 1–2 papers from your own group into a standalone row just to spotlight a gap.

3. **Lock exact criterion scope and audit source PDFs before drawing.**
   - Define unambiguously *where* each criterion must hold (e.g., online loop vs. offline design, transient vs. steady-state, full system vs. component) so papers are not credited for satisfying a criterion in the wrong stage.
   - Verify every borderline study directly against its source PDF before locking counts; never guess from abstracts alone.

4. **Pair the matrix with concise prose interpretation.**
   - The caption states what is counted, the sample size, and any omitted baseline group (no conclusions).
   - The prose right below the figure interprets the pattern: what each family already solves, why the conjunction column is empty, and any concrete evidence explaining why omitted baselines are insufficient.

---

## 2. Positioning Maps & All Evidence Figures

1. **The 5-second engineering question test.**
   - Before drawing any figure, state in one sentence the exact engineering question it answers. If a two-sentence paragraph or a three-line table answers that question faster, do not draw the figure.

2. **Cross-document consistency lock (prose, results, tables, and figures).**
   - Every qualitative axis placement, rating, zone boundary, and claim in a figure must agree 1-to-1 with the body text, reported results, and any companion tables.
   - Common failure mode: placing a method family low on an axis because of *one* weakness (e.g., unguaranteed bounds) when the axis tick at that height says something else (e.g., *"reactive / non-economic"*), contradicting the prose. Align axis labels, tick marks, card positions, and prose descriptions together.

3. **Neutral gap framing in State of the Art vs. solution framing in Methodology.**
   - In a State of the Art or literature review, label the unoccupied region neutrally (e.g., **`Research gap`**) so the proposed work emerges from the evidence.
   - Reserve **`Proposed method`** markers and architectural diagrams for the Methodology or Work Plan.

4. **Preview-before-commit.**
   - Render a quick preview PNG and inspect it visually before wiring the figure into the manuscript: check for overlapping text, clipped borders, misleading axis ticks, empty rows, and whether the main takeaway is readable in under five seconds.

---

## 3. Earn-Your-Spot Relevance & Document-Wide Color Coherence

1. **Earn-your-spot relevance check (text & figures).**
   - Strip or mute any sentence, label, callout, or visual highlight inherited from a template, reference, or broader survey that does not serve this manuscript's exact claim—unearned details dilute focus and invite questions about work you are not doing.
   - Use accent emphasis strictly to mark where this study actually works, never to advertise generic or unaddressed gaps.

2. **Document-wide color coherence (all figures, subplots & schematics).**
   - Assign each physical quantity, series, or role (e.g., measured vs. predicted, operational bounds, baseline vs. proposed) **one fixed color across the entire work**.
   - Never change a series' color between subplots or figures (e.g., predictions in blue in Figure 1 and red in Figure 3); define the color mapping once in the project's plotting style or glossary and reuse it everywhere.
