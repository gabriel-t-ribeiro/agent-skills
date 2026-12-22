---
name: consensus-claim-checker
description: >-
  Verifies and critiques scientific or engineering claims in reports, papers, and drafts using Consensus (https://consensus.app), and extracts exact BibTeX citations via Consensus's built-in "Cite paper -> BibTeX" modal. Trigger whenever the user asks to "check claims", "make a scientific claim check", "verify claims on Consensus", "fact-check this section", or back up a report or article section with lean literature references.
---

# Consensus Scientific Claim Checker & Lean Citation

## Overview

Verifies technical and scientific claims in a report or article section against peer-reviewed literature using **Consensus** (`https://consensus.app`) via the `browser` subagent, identifies confirmed vs. overstated claims and missing nuances, and extracts ready-to-paste `BibTeX` entries directly from Consensus's **"Cite this finding"** modal.

- **For Reports (`.typ` / `.tex` lab or CAE reports):** Immediately applies nuance fixes and adds **1–2 lean, high-impact citations** to `.bib` and `.typ` (`@key` / `#cite(...)`) or `.tex` (`\cite{...}`), then compiles the PDF via `scientific-writing` (`typst compile` or `build_paper.py`).
- **For Articles / Paper Reviews:** Presents the structured claim-by-claim critique and citations in chat first and waits for user approval before editing any files.

## Dependencies

- **`browser` subagent** (Model `"flash"` by default): Navigates to `https://consensus.app`, runs focused claim searches at **Standard** effort level (unless the user explicitly asks for another effort level), reads the synthesis and paper cards, and extracts `BibTeX` citations from the UI.
- **`scientific-writing`**: Compiles `.typ` (`typst compile`) or `.tex` (`build_paper.py`) documents, enforces cross-reference, `siunitx`, and zero-synonym rules, and cleans LaTeX auxiliary build files (`.aux`, `.log`, `.fls`).

## Quick Start

Typical prompts that trigger this skill:
- *"Make a scientific claim check on Section 4 of the report."*
- *"Use Consensus to check the claims in this section and add lean references."*
- *"Check if the claims in this article section hold up in the literature."*

## Workflow

### 1. Extract Core Claims from the Target Text
- Read the target section (`.typ`, `.tex`, or `.md`).
- Group the scientific, physical, or methodological claims into **1 to 2 consolidated claim groups** by default to conserve Consensus usage (split into 3–4 only when claims are genuinely unrelated or the user asks for deeper coverage).

### 2. Delegate Verification & BibTeX Extraction to the `browser` Subagent
- Invoke the `browser` subagent (`Model: "flash"`) with a prompt instructing it to:
  1. Navigate to `https://consensus.app` and run **1–2 consolidated searches** by default (at most 3–4 only when claims are genuinely unrelated or requested) covering the extracted claims.
     - **Effort Level (`Standard` by default):** Leave or select **Standard** in the **Effort level** dropdown (bottom-right of the search box) unless the user explicitly asks for a different level (e.g., higher effort / deep search).
     - **Open Access & Peer-Reviewed Filter:** When the user requests Open Access and/or peer-reviewed-only citations, enable Consensus's built-in **Open Access** and **Exclude Preprints** filters via the search filter bar (or URL query parameters `?exclude_preprints=true&oa=true`). Verify the unlocked Open Access badge / publisher license on each selected paper card before extracting its BibTeX, avoiding subscription-only journals whenever an Open Access peer-reviewed alternative exists.
  2. **Authentication check:** If Consensus redirects to `https://consensus.app/sign-up/` or asks to log in, **pause immediately** and return `BLOCKED / AUTH_REQUIRED`. Ask the user to sign in inside the browser pane, then resume the **same** subagent conversation ID via `send_message`.
  3. For each claim group, inspect Consensus's synthesis and cited papers to determine:
     - **Verdict:** *Confirmed*, *Confirmed with Nuance*, or *Overstated / Contradicted*.
     - **Missing nuances or overstatements** (e.g., missing physical effects, calibration requirements, or validity bounds).
  4. **Extract 1–2 Lean BibTeX Citations directly from Consensus:**
     - Select the **1–2 most relevant, high-impact peer-reviewed papers** that cover the section's core claims (keep citations strictly lean — never dump 5–10 references where 1–2 suffice).
     - On the Consensus search results page, click **`References <N> papers`** to open the **References** side drawer.
     - On the chosen paper card, click **`More actions`** (`...`) $\rightarrow$ **`Cite paper`**.
     - In the **"Cite this finding"** modal, select the **`BibTeX`** tab and extract the exact BibTeX text.
  5. **Clean up temporary Consensus threads:** Before finishing, navigate to `https://consensus.app/history/` and delete **only** the temporary search threads created during this check (never touch the user's pre-existing threads).

### 3. Apply Results Based on Document Type
- **If the target is an Article or Paper Review:**
  - Present the claim-by-claim verdict, any flagged overstatements/nuances, and the extracted citations in chat. Wait for user approval before editing files.
- **If the target is a Report (e.g., university `.typ` or `.tex` report):**
  - Append the 1–2 extracted BibTeX entries to the `.bib` file (adjusting the citation key if needed to match project conventions, e.g., `AuthorYearKeyword`).
  - Edit the `.typ` or `.tex` section to refine any overstated claims/nuances and insert `@key` / `#cite(...)` (Typst) or `\cite{...}` (LaTeX) at the exact claims they support.
  - Compile the PDF via `scientific-writing` (`typst compile` for `.typ`, or `build_paper.py` for `.tex` to purge auxiliary files).
  - Present the claim-by-claim summary and applied changes concisely in chat.

## Rate Limiting

- Keep query count low: consolidate related claims into **1–2 Consensus queries** by default (only going up to 3–4 when claims span unrelated topics or the user explicitly asks for broader coverage) to conserve Consensus usage and browser round-trips.

## Common Mistakes

1. **Spawning a new browser subagent after login:** When the user signs in to Consensus, always call `send_message` with the **existing** subagent `conversationId` so it continues in the same authenticated tab.
2. **Citation bloat:** Do not add 6–10 papers for a single report section. Pick the **1–2 strongest papers** (ideally from top field journals) that cover multiple claims in the section.
3. **Guessing BibTeX fields:** Never invent volume, page numbers, or DOIs from memory — always extract the exact `BibTeX` tab content from Consensus's `... -> Cite paper -> BibTeX` modal.
4. **Skipping Open Access filtering:** When Open Access citations are requested, always enable Consensus's **Open Access (`oa=true`)** and **Exclude Preprints (`exclude_preprints=true`)** filters first and verify the Open Access license before extracting BibTeX.
