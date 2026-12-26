---
name: evidence-ledger
description: >-
  Builds and deterministically verifies a NotebookLM-style evidence ledger (evidence_ledger.md) that links every grounded claim in a report, paper, or draft to one or more exact verbatim phrases in local PDFs, with script-verified page numbers, scope/caveat notes, and persistent human review status. Runs standalone on existing drafts and PDF folders, or as the persistence layer for notebooklm-claim-checker and consensus-claim-checker. Trigger whenever the user asks to "build an evidence ledger", "trace claims to PDFs", "verify quotes against PDFs", "audit previously written claims", or "create a citation map".
---

# Evidence Ledger (Deterministic Claim-to-PDF Verification)

## Overview

Maintains a persistent, human-auditable `evidence_ledger.md` alongside a report or paper so you can verify any claim in seconds (`Ctrl+F` a single phrase on a single page) instead of re-reading entire papers—while **preventing citation laundering** through deterministic PDF text verification.

### Two Modes of Use
1. **Standalone (Retroactive Audit / Re-checking Existing Work):** Given an existing draft (`.tex`, `.typ`, or `.md`) and one or more folders of local PDFs, extracts the technical claims, locates exact verbatim supporting phrases in the PDFs, writes `evidence_ledger.md`, and runs `scripts/verify_ledger.py` to confirm every quote exists verbatim and record exact page numbers.
2. **Integrated (Called by Claim Checkers):** When `notebooklm-claim-checker` or `consensus-claim-checker` runs on a draft, it appends or updates `evidence_ledger.md` in this exact format and runs `scripts/verify_ledger.py` against any available local PDFs.

## Anti-Laundering Rules (Mandatory)

1. **Never infer a foundation:** Every claim must be backed by one or more **exact verbatim phrases** copied character-for-character from the source text. Never paraphrase a source and present it as a quote. If no verbatim passage supports a claim, leave its evidence empty and mark its status `[?] unmatched` so the reviewer immediately sees it was inferred or unsupported.
2. **Targeted phrases, multi-passage when needed:** Do not paste entire paragraphs. Quote the minimal self-contained phrase(s) that establish the claim. If a claim rests on two separate spots in the same PDF (or two different PDFs), list **both** verbatim phrases as separate bullets under that claim.
3. **Mandatory Scope / Caveat:** Every claim entry must include a one-line **Scope / Caveat** stating the boundary conditions, material, geometry, or assumptions that restrict the quoted evidence (or `None stated` if general).
4. **Preserve human review progress:** Never overwrite a claim whose status is already `[x] verified` when updating or appending to an existing `evidence_ledger.md`.
5. **Deterministic verification before reporting:** Always run `scripts/verify_ledger.py` before showing the ledger to the user. Any local-PDF quote flagged `[NOT FOUND]` must be fixed with an exact verbatim quote or marked `[?] unmatched`.

## Ledger Schema (`evidence_ledger.md`)

Save as `evidence_ledger.md` in the report/paper repository root (or alongside the target document if no repo root exists). Follow this exact Markdown structure so both humans and `verify_ledger.py` can parse it reliably:

```markdown
# Evidence Ledger — <Document Title>

- **Draft:** `main.tex`
- **PDF Sources:** `../refs/`
- **Status legend:** `[ ] unverified` · `[x] verified` · `[!] overstated` · `[?] unmatched`

---

### [C01] Sec. 3.2 — Short claim label
- **Status:** `[ ] unverified`
- **Draft claim:** "Exact or concise statement from the draft."
- **Scope / Caveat:** Boundary conditions, material, sample size, or assumptions limiting the source.
- **Evidence:**
  - `source_file.pdf` (`@citekey`, p. 14) [MATCH p. 14]:
    > "Exact verbatim phrase copied from the PDF."
    ```text
    distinctive single-line Ctrl+F anchor
    ```
  - `second_source.pdf` (`@citekey2`, p. 7) [MATCH p. 7]:
    > "Second verbatim phrase if the claim combines two passages."
    ```text
    second single-line anchor
    ```

### [C02] Sec. 3.3 — Unsupported or inferred claim example
- **Status:** `[?] unmatched`
- **Draft claim:** "Statement in the draft with no verbatim backing in the local PDFs."
- **Scope / Caveat:** Claim appears inferred from general knowledge; requires source verification or removal.
- **Evidence:**
  - *(None found — inferred or missing source)*
```

### Evidence Bullet Syntax (Parsed by `verify_ledger.py`)
Each evidence item under `- **Evidence:**` starts with a backtick-wrapped PDF filename, followed by optional metadata in parentheses and an optional verification tag, then:
1. The **full verbatim phrase** as an indented `> "..."` blockquote (so you can read the full grounding directly in the ledger and `verify_ledger.py` checks it verbatim).
2. A **short `Ctrl+F` anchor** inside an indented ```` ```text ```` code block: **3–6 distinctive words from a single unbroken PDF line** (no line breaks, no hyphenated line-wraps, no surrounding quotes) so one-click Copy always hits in Zotero / PDF viewers.
- Local PDF: ``  - `paper.pdf` (`@key`, p. 4):`` followed by `    > "Exact verbatim quote."` and an indented ```` ```text ```` `Ctrl+F` anchor block.
- Remote-only source (e.g., Consensus abstract with no local PDF yet): ``  - `remote` (`@key`, abstract) [REMOTE]:`` followed by `    > "Exact excerpt from Consensus."` (code block optional for remote abstracts).

## Workflow

### 1. Read the Draft & Existing Ledger
- Read the target section or full draft (`.tex`, `.typ`, `.md`).
- If `evidence_ledger.md` already exists, read it first and **preserve all `[x] verified` entries** and their IDs (`[C01]`, `[C02]`, ...).

### 2. Locate Exact Verbatim Passages in Local PDFs
Use `scripts/verify_ledger.py --search` to find candidate verbatim passages and page numbers directly from the local PDF folder(s) instead of guessing:

```bash
python3 /Users/gabrielribeiro/.gemini/config/skills/evidence-ledger/scripts/verify_ledger.py \
  --pdf-dir <path/to/pdfs> \
  --search "<keyword or short phrase>"
```

- Pass `--pdf-dir` multiple times if PDFs span several folders.
- Extract the exact wording from the PDF text output (never retype from memory).
- If a claim relies on 2+ distinct passages, capture each passage as its own evidence bullet.
- If no local PDF contains verbatim support for a claim, do **not** stretch an unrelated quote—record the claim with `[?] unmatched` and note what is missing.

### 3. Write or Update `evidence_ledger.md`
- Add new claim blocks with sequential IDs (`[C01]`, `[C02]`, ...), setting new entries to `[ ] unverified` (or `[?] unmatched` if no verbatim backing was found).
- Fill in **Scope / Caveat** honestly for every entry.

### 4. Run Deterministic Verification (`verify_ledger.py`)
Run the verifier with `--update` to check every local-PDF quote against the actual PDF files and stamp `[MATCH p. N]` or `[NOT FOUND]` tags:

```bash
python3 /Users/gabrielribeiro/.gemini/config/skills/evidence-ledger/scripts/verify_ledger.py \
  --ledger <path/to/evidence_ledger.md> \
  --pdf-dir <path/to/pdfs> \
  --update
```

- Exit code `0`: every local-PDF quote matched verbatim.
- Exit code `1`: one or more quotes returned `[NOT FOUND]` or a referenced PDF file is missing. Inspect every `[NOT FOUND]` item immediately—either fix a copy/paste truncation using `--search` or downgrade the claim to `[?] unmatched`.

### 5. Present the Summary in Chat
- Surface a clickable `file://` link to `evidence_ledger.md`.
- Report counts: total claims, `[x] verified`, `[ ] unverified`, `[!] overstated`, `[?] unmatched`, and verifier match rate (`M/N quotes verified in PDFs`).
- Highlight any `[?] unmatched` or `[NOT FOUND]` claims first so the user can decide whether to soften, cite, or delete them.

## Common Mistakes

1. **Paraphrasing inside a `>` quote block or using multi-line `Ctrl+F` anchors:** Even a one-word tweak breaks `verify_ledger.py`, and long multi-line anchors fail `Ctrl+F` in Zotero due to PDF line breaks. Keep the full verbatim phrase in `> "..."` and put a short 3–6 word single-line anchor (no quotes, no line breaks) in the ```` ```text ```` code block.
2. **Pasting whole paragraphs:** Defeats fast auditing. Quote 1–2 crisp sentences (or two short phrases from different pages) that directly ground the claim.
3. **Overwriting `[x] verified` entries:** Always preserve user-confirmed rows when appending new sections or re-running checks.
4. **Skipping `Scope / Caveat`:** A real verbatim quote applied outside its tested regime (material, temperature, geometry) is still a misleading claim.
