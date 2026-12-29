---
name: notebooklm-claim-checker
description: >-
  Verifies and critiques scientific or engineering claims in reports, papers, and drafts against your curated PDFs and notes in Google NotebookLM (https://notebooklm.google.com) via the browser subagent. Prompts you to add missing PDFs if a relevant source is not in the notebook, extracts inline citation chips and exact source passages, and resolves BibTeX via local Zotero or scholar-kit when needed. Trigger whenever the user asks to "check claims in NotebookLM", "verify against my NotebookLM", or "fact-check this section with NotebookLM".
---

# NotebookLM Scientific Claim Checker

## Overview

Verifies technical and scientific claims in a report or article section strictly against your curated sources in **Google NotebookLM** (`https://notebooklm.google.com`) via the `browser` subagent.

- **For Articles / Paper Reviews:** Presents the claim-by-claim verdict, missing nuances/overstatements, and exact cited source passages in chat first, then waits for user approval before editing any files.
- **For Reports (`.typ` / `.tex` lab or CAE reports):** Applies nuance fixes, resolves any needed `BibTeX` entries from the cited source titles/DOIs via `zotero-note-extractor` or `scholar-kit`'s `web_lookup.py`, inserts `@key` / `#cite(...)` (Typst) or `\cite{...}` (LaTeX), and compiles the PDF via `scientific-writing` (`typst compile` or `build_paper.py`).

## Dependencies

- **`browser` subagent** (`Model: "flash"` by default): Navigates to `https://notebooklm.google.com`, opens the target notebook, checks the **Sources** list, queries NotebookLM, and inspects inline citation chips.
- **`zotero-note-extractor` / `scholar-kit` (`web_lookup.py`)** (optional): Resolves exact `BibTeX` entries from cited source titles/DOIs when `.bib` additions are needed.
- **`evidence-ledger`**: Persists verified claims, exact verbatim source passages, scope/caveats, and human review status into `evidence_ledger.md`, and deterministically verifies quotes against local PDFs via `verify_ledger.py`.
- **`scientific-writing` (`typst compile` / `build_paper.py`)** (optional): Compiles `.typ` or `.tex` documents and purges LaTeX auxiliary files.

## Workflow

### 1. Local Triage First & Extract Core Claims
- Read the target section (`.typ`, `.tex`, or `.md`).
- **Skip NotebookLM when local search suffices:** For straightforward quote, value, or single-PDF checks where you already know the local PDF(s), run `evidence-ledger/scripts/verify_ledger.py --search` directly (instant, **0 browser turns**). Reserve NotebookLM for **cross-PDF synthesis** (when you don't know which source covers a claim, or want nuances/contradictions checked across multiple PDFs and slides).
- Group the remaining claims with numbered IDs (`[C01]`, `[C02]`, …) so they can be sent in **one batched prompt** (avoid sequential per-claim round-trips).

### 2. Delegate Verification to the `browser` Subagent
Invoke the `browser` subagent (`Model: "flash"`) with a prompt instructing it to:

1. **Open the target notebook:**
   - Navigate to the provided NotebookLM URL (`https://notebooklm.google.com/...` or `https://notebook.google.com/notebook/...`), or to `https://notebooklm.google.com` and open the named notebook.
   - **Authentication check:** If redirected to Google sign-in (`accounts.google.com`), **pause immediately** and return `BLOCKED / AUTH_REQUIRED`. Ask the user to sign in inside the browser pane, then resume the **same** subagent `conversationId` via `send_message`.
   - If no notebook was specified and multiple notebooks exist, pause and ask the user which notebook to use.
2. **Check for missing PDFs / sources once on open (Drag-and-Drop Staging):**
   - Inspect the notebook's **Sources** panel **once when first opening the notebook** (do not re-scan the entire sidebar on every follow-up message in the same session; after an upload, only confirm the newly added count/names).
   - If any relevant PDF/paper is **not** in the notebook (or NotebookLM reports that the current sources do not cover the claim), **pause immediately**:
     1. Create a temporary staging folder (e.g., `/tmp/notebooklm_upload/`) and copy all missing PDFs into it.
     2. Open that folder in Finder (`open /tmp/notebooklm_upload/`) and give the user a clickable `file://` link so they can select all and drag-and-drop them into NotebookLM's *Add sources* dialog in one go.
     3. Once the user confirms the upload is complete, resume the **same** subagent `conversationId` via `send_message` to re-run the check (and remove `/tmp/notebooklm_upload/` when done).
3. **Send ONE batched structured prompt & extract text directly (minimize browser turns):**
   - Pack all claim IDs (`[C01]`, `[C02]`, …) into **one prompt** instructing NotebookLM to answer strictly from the uploaded sources and reply as a structured table/block:
     `Claim ID | Verdict (Supported / Supported with Nuance / Unsupported) | Exact Source Filename | Exact Verbatim Quote | Short 3–6 word single-line Ctrl+F anchor | Scope / Caveat`
   - Wait once for generation to finish, then confirm the response covers all requested claim IDs.
   - **Text-first extraction:** Extract the full reply text directly (via the **Copy** button or DOM text) and **avoid extra scroll screenshots** unless an error or auth wall appears.
   - **Skip clicking every inline citation chip:** Do **not** click `[1]`, `[2]`, … one by one in the UI when local PDFs exist—let `verify_ledger.py` confirm the verbatim quotes deterministically in 0 browser turns. Only click a specific chip later if `verify_ledger.py` flags `[NOT FOUND]` or the source has no local PDF.

### 3. Persist to `evidence_ledger.md` & Apply Results Based on Document Type
- **Update `evidence_ledger.md` (via `evidence-ledger` skill):**
  - Append or update each checked claim in the project's `evidence_ledger.md` using the exact `evidence-ledger` schema (verbatim quotes copied from NotebookLM citation chips—multiple bullets if a claim draws from 2+ passages—plus a mandatory **Scope / Caveat** line, preserving any existing `[x] verified` entries). Mark unsupported/inferred claims `[?] unmatched`.
  - When local PDFs are available, run `evidence-ledger/scripts/verify_ledger.py --ledger evidence_ledger.md --pdf-dir <pdfs> --update` so every quote is deterministically confirmed and stamped with its exact page number (`[MATCH p. N]` or `[NOT FOUND]`).
- **If the target is an Article or Paper Review:**
  - Present the claim-by-claim verdict, flagged overstatements/nuances, and cited source passages in chat. Wait for user approval before editing files.
- **If the target is a `.typ` or `.tex` Report:**
  - If new `.bib` entries are needed for cited sources, resolve them from the source title/DOI using `zotero-note-extractor` or `scholar-kit`'s `web_lookup.py` (never guess BibTeX fields).
  - Edit the `.typ` or `.tex` section to refine overstated claims/nuances and insert `@key` / `#cite(...)` (Typst) or `\cite{...}` (LaTeX) at the exact claims they support.
  - Compile the PDF via `scientific-writing` (`typst compile` for `.typ`, or `build_paper.py` for `.tex` to purge auxiliary files).
  - Present the claim-by-claim summary and applied changes concisely in chat.

## Common Mistakes

1. **Spawning a new browser subagent after login or PDF upload:** Always call `send_message` with the **existing** subagent `conversationId` so it continues in the same authenticated notebook tab.
2. **Clicking every citation chip or sending sequential per-claim queries:** Batch claims into one structured prompt, extract text via Copy/DOM (no scroll screenshots), and let `verify_ledger.py` verify quotes locally—only click a chip for `[NOT FOUND]` or remote-only sources.
3. **Allowing ungrounded answers:** Always instruct NotebookLM to answer strictly from the uploaded sources and flag when a relevant PDF is missing instead of filling gaps from general knowledge.
4. **Guessing BibTeX fields:** NotebookLM has no BibTeX export modal; always resolve `.bib` entries via `zotero-note-extractor` or `scholar-kit`'s `web_lookup.py` using the cited source title or DOI.
