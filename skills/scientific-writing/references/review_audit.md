# Review, Epistemic Calibration & Outlining Protocols

Read this when reviewing a finished draft, outlining a new section, or auditing claims for peer-review rigor.

## 1. Epistemic Calibration & Defensive Posture

- **Limited samples / preliminary tests:** Mandate scientific hedging (*"preliminary observations suggest"*, *"these early results tentatively indicate"*, *"should be interpreted with caution"*). State the physical or experimental constraint (small dataset, sensor noise, optical blur) as the probable cause before drawing a conclusion.
- **Comprehensive benchmarks / physical laws:** Use confident active voice (*"we demonstrate"*, *"this eliminates"*).
- **Defensive peer-review posture:** Never overclaim generality beyond the tested regime. Frame performance drops through physical and data-distribution mechanics rather than vague black-box failures.

## 2. Inline Claim Verification Hierarchy

Flag any empirical, material-behavior, or literature claim not directly observed in simulation outputs or primary project data during drafting—never leave an unbacked assertion. Back it in this order:
1. Curated local sources (`zotero-note-extractor` or local PDFs).
2. Curated PDFs in Google NotebookLM (`notebooklm-claim-checker`).
3. Public literature search (`consensus-claim-checker`).

## 3. Reader Misdirection & Consequence Check

During drafting and review, flag words, metaphors, or ambiguous phrasings that are technically defensible but could pull a reader or evaluator toward the wrong mental model (e.g., *"o condutor pesa mais de 40% do custo"* evoking physical weight instead of cost share, *"capilaridade"* in a transport context, or a literal limitation sentence not explicitly tied to the solution). Only flag genuine misreading risks—never nitpick clear technical terms. For each flagged phrase, report:
1. **Phrase in context.**
2. **Likely misread / consequence** (what a rushed reviewer might mistakenly assume or doubt).
3. **Clearer alternative** using plain, literal wording as a surgical inline diff (`~~old~~ **new**`).

## 4. Outlining & Revision Protocols

- **Story First (New Sections Only):** Before drafting a new section, show its story in chat as 3 to 6 short lines, one idea each, so the user can correct the reasoning before any prose exists.
- **Reverse Outline (New or Heavily Rewritten Sections):** After drafting, reduce each paragraph to one line and check that each leads to the next. Fix breaks in your own draft. In text the user wrote, only point them out.
