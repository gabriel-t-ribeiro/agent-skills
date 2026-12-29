---
name: consensus-claim-checker
description: >-
  Verifies and critiques scientific or engineering claims in reports, papers, and drafts using Consensus MCP (default, https://mcp.consensus.app/mcp) with browser fallback (https://consensus.app), and extracts verified BibTeX citations via DOI/CrossRef or Consensus's "Cite paper -> BibTeX" modal. Trigger whenever the user asks to "check claims", "make a scientific claim check", "verify claims on Consensus", "fact-check this section", or back up a report or article section with lean literature references.
---

# Consensus Scientific Claim Checker & Lean Citation

## Overview

Verifies technical and scientific claims in a report or article section against peer-reviewed literature using **Consensus**, identifies confirmed vs. overstated claims and missing nuances, and extracts verified `BibTeX` entries while keeping token and quota usage low.

### Default Verification Order
1. **Prefer NotebookLM First (Conserve Consensus Usage):** Before spending Consensus queries, check whether the claims are already covered by local PDFs (articles, books, slides) or an existing NotebookLM notebook. Whenever sufficient sources exist locally or in NotebookLM, delegate verification to **`notebooklm-claim-checker`** first (where usage limits are much more generous), and reserve Consensus strictly for gaps or claims not backed by curated sources.
2. **Consensus MCP (Default Primary Path):** Always use the configured `consensus` MCP server (`https://mcp.consensus.app/mcp`) whenever its tools are available—it returns structured paper metadata, DOIs, abstracts, and open-access full-text excerpts in a single call with a fraction of the token usage and zero browser/history cleanup.
3. **Free OpenAlex Fallback & OA PDF Downloader (Zero Consensus Quota):** When Consensus quota is tight (`percent_used >= 80` or exhausted), or when you want to auto-download open-access PDFs from DOIs into a local folder for **NotebookLM** and **`evidence-ledger`**, run `scripts/fetch_oa_papers.py` (stdlib-only, reads `OPENALEX_API_KEY` and optional `USER_EMAIL` from `~/.env`).
4. **Browser Subagent (Fallback Only):** Use the `browser` subagent on `https://consensus.app` **only** when Consensus MCP is not configured/available, or when the user explicitly requests Consensus's web UI synthesis.

### Deliverable Mode
- **For Reports (`.typ` / `.tex` lab or CAE reports):** Immediately apply nuance fixes and add **1–2 lean, high-impact citations** to `.bib` and `.typ` (`@key` / `#cite(...)`) or `.tex` (`\cite{...}`), then compile the PDF via `scientific-writing` (`typst compile` or `build_paper.py`).
- **For Articles / Paper Reviews:** Present the structured claim-by-claim critique and citations in chat first and wait for user approval before editing any files.

## Dependencies

- **Consensus MCP server** (`consensus` in `~/.gemini/config/mcp_config.json`, `https://mcp.consensus.app/mcp` with `Authorization: Bearer <API_KEY>`):
  - `get_usage` — Free quota check (0 usage spent).
  - `search` — **Default primary lookup** (`page_size: 100`, capped at `<= 100` unless explicitly asked; 1 search charge covers up to 100 papers and returns title, authors, year, journal, citations, DOI, abstract, URL, and OA full-text excerpts on paid plans).
  - `list_collections` / `create_collection` / `add_papers_to_collection` — **Free library tools** (0 usage spent) to save actually cited/used papers.
  - `create_thread` / `get_thread` — **Thesis-level / deep work only** (never used automatically for routine checks; default `effort: "standard"`).
- **`scripts/fetch_oa_papers.py`** (Zero-dependency Python stdlib script, reads `OPENALEX_API_KEY` and optional `USER_EMAIL` from environment or `~/.env` — never prints secrets):
  - `search` — Free OpenAlex engineering/scientific discovery (`--query`, `--year-min`, `--year-max`, `--oa-only`, `--sort`, `--limit`, optional `--download-dir`).
  - `download` — Auto-downloads open-access PDFs from DOIs, OpenAlex IDs, or arXiv IDs (chain: **arXiv → OpenAlex Content API → OpenAlex `pdf_url` → Unpaywall**) into a local folder named in `snake_case`, and lists any paywalled DOIs for quick manual download via university VPN/b-on.
  - `quota` — Verifies `OPENALEX_API_KEY` / `USER_EMAIL` setup and prints OpenAlex rate-limit headers.
- **`browser` subagent** (Fallback only, Model `"flash"` by default): Used only when Consensus MCP is unavailable/unconfigured.
- **`evidence-ledger`**: Persists verified claims, verbatim passages/excerpts, scope/caveats, and human review status into `evidence_ledger.md`, and runs `verify_ledger.py` against local PDFs when available.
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
- Confirm local PDFs / NotebookLM do not already cover them; if they do, route to `notebooklm-claim-checker` instead.

### 2A. Primary Path — Consensus MCP
1. **Check usage (free):** Call `consensus:get_usage` before multi-search checks, before any `create_thread` call, or when quota may be tight (1 second, 0 quota spent). If `included_usage.percent_used >= 80` or `has_usage_remaining` is `false`, surface the usage note clearly and **pause to confirm before calling `create_thread`**.
2. **Search (default for all routine questions & reports):** Call `consensus:search` with `query` and **`page_size: 100`** (hard cap: **≤100 papers per call** unless the user explicitly asks for more). Because **1 search charge covers up to 100 papers**, `page_size: 100` gives 5× more candidates for the exact same quota cost as `page_size: 20` (while avoiding the 2–3× cost of `page_size: 200–300`).
   - **Consolidate queries:** Run **1 broad `search` call** by default (2 max only when topics are genuinely unrelated).
   - **Filters:** Leave filters unset unless the user explicitly asks for them (e.g., set `open_access: true` and/or `exclude_preprints: true` only when Open Access / peer-reviewed-only citations are requested).
   - **Research agent gate (`create_thread`):** Reserve `consensus:create_thread` strictly for **thesis/dissertation-level synthesis, multi-step citation snowballing, or when the user explicitly requests deep synthesis**. Never call it for routine lab/course report checks or quick questions. When used, default to `effort: "standard"` (never `"high"`/`"max"` unless explicitly requested) and poll `get_thread` at the returned `poll_after_seconds`.
3. **Evaluate each claim group** from the returned abstracts, full-text excerpts, and metadata:
   - **Verdict:** *Confirmed*, *Confirmed with Nuance*, or *Overstated / Contradicted*.
   - **Missing nuances or overstatements** (e.g., missing physical effects, calibration requirements, or validity bounds).
   - Attribute every finding to specific papers with inline numbered links using the exact URLs returned by `search`.
4. **Extract 1–2 Lean BibTeX Citations deterministically:**
   - Pick the **1–2 strongest, most relevant peer-reviewed papers** covering the section's core claims (never dump 5–10 references where 1–2 suffice).
   - Fetch exact BibTeX directly from each paper's returned DOI (never guess volume/pages/year):
     ```bash
     curl -sL -H "Accept: application/x-bibtex" "https://doi.org/<DOI>"
     ```
   - If a paper has no DOI, fall back to CrossRef lookup or the browser modal for that single paper.
5. **Save actually used papers to a Consensus Collection (free — 0 usage):**
   - Call `consensus:list_collections` and look for an existing adequate collection matching the course or project (e.g., `PPFM`, `MA`, `SAVI`, `Dissertation`).
   - If none fits, call `consensus:create_collection` with a short descriptive `name` and `description`.
   - Call `consensus:add_papers_to_collection` with the `collection_id` and the `paper_ids` (from `search` results) and/or `dois` for the papers actually cited/used in the work.
   - In your final summary, link the collection name to its returned `collection_url`.

### 2A-bis. Free OpenAlex Discovery & OA PDF Auto-Download (`scripts/fetch_oa_papers.py`)
Use this whenever Consensus quota is low/exhausted, or right after Consensus `search` to pull open-access PDFs locally for **NotebookLM** and **`evidence-ledger`** (zero Consensus quota spent):
```bash
# Check key setup & rate-limit headers (never prints the key)
python3 ~/.gemini/config/skills/consensus-claim-checker/scripts/fetch_oa_papers.py quota

# Free engineering paper search (optional --oa-only, --year-min, --sort cited_by_count:desc)
python3 ~/.gemini/config/skills/consensus-claim-checker/scripts/fetch_oa_papers.py search \
  --query "void fraction optical depth from defocus bubbly flow" \
  --limit 15 --oa-only

# Download OA PDFs from DOIs into a temporary Zotero staging inbox (never write directly into zotero/)
python3 ~/.gemini/config/skills/consensus-claim-checker/scripts/fetch_oa_papers.py download \
  --doi "10.1016/j.ijmultiphaseflow.2020.103456" \
  --out-dir "zotero_inbox/<collection>"
```
- **Zotero staging-inbox workflow (default):** Never write or modify files directly inside `0_uni_obsidian/zotero/`. Download OA PDFs into a temporary staging folder (e.g., `/tmp/zotero_inbox/<collection>/` or a repo-ignored `zotero_inbox/<collection>/`), link/reveal it so the user can drag-and-drop all PDFs into the matching Zotero collection (`2m DPE`, `2m1s MA`, `2m1s PPFM`, `CtF2`, `Learning`, `MyWork`) in one go (keeping Zotero's database & ZotMoov/ZotFile filing intact), and **delete the temporary staging folder once done**.
- **University access note:** OpenAlex only serves **open-access** PDFs; university logins/VPNs do not expand OpenAlex API downloads. Only open the paywalled DOIs listed in the script's `Needs manual university download` summary via your university network/b-on.
- **No shadow libraries:** Never attempt Sci-Hub/LibGen or bypass publisher access controls.

### 2B. Fallback Path — `browser` Subagent (Only When MCP Is Not Configured)
- Invoke the `browser` subagent (`Model: "flash"`) with a prompt instructing it to:
  1. Navigate to `https://consensus.app` and run **1–2 consolidated searches** by default (at most 3–4 only when claims are genuinely unrelated or requested) covering the extracted claims.
     - **Effort Level (`Standard` by default):** Leave or select **Standard** in the **Effort level** dropdown (bottom-right of the search box) unless the user explicitly asks for a different level.
     - **Open Access & Peer-Reviewed Filter:** When the user requests Open Access and/or peer-reviewed-only citations, enable **Open Access** and **Exclude Preprints** (`?exclude_preprints=true&oa=true`) and verify the Open Access badge / publisher license before extracting BibTeX.
  2. **Authentication check:** If redirected to `/sign-up/` or prompted to log in, pause and return `BLOCKED / AUTH_REQUIRED`. Ask the user to sign in inside the browser pane, then resume the **same** subagent `conversationId` via `send_message`.
  3. Determine the **Verdict** (*Confirmed*, *Confirmed with Nuance*, or *Overstated / Contradicted*) and missing nuances for each claim group.
  4. **Extract 1–2 Lean BibTeX Citations:** Open **`References <N> papers`**, click **`More actions`** (`...`) → **`Cite paper`** → **`BibTeX`** tab, and copy the exact BibTeX text.
  5. **Clean up temporary Consensus threads:** Navigate to `https://consensus.app/history/` and delete **only** the temporary search threads created during this check.

### 3. Persist to `evidence_ledger.md` & Apply Results Based on Document Type
- **Update `evidence_ledger.md` (via `evidence-ledger` skill):**
  - Append or update each checked claim in the project's `evidence_ledger.md` using the `evidence-ledger` schema (verbatim excerpts from local PDFs or Consensus full-text/abstracts—using `` `remote` `` when no local PDF exists—plus a mandatory **Scope / Caveat** line, preserving any existing `[x] verified` entries). Mark unsupported/inferred claims `[?] unmatched`.
  - Whenever local PDFs exist for the cited papers, run `evidence-ledger/scripts/verify_ledger.py --ledger evidence_ledger.md --pdf-dir <pdfs> --update` to verify quotes deterministically and stamp exact page numbers.
- **If the target is an Article or Paper Review:**
  - Present the claim-by-claim verdict, any flagged overstatements/nuances, and the extracted citations in chat. Wait for user approval before editing files.
- **If the target is a Report (e.g., university `.typ` or `.tex` report):**
  - Append the 1–2 extracted BibTeX entries to the `.bib` file preceded by a `% source: doi.org` comment (so `bibliography-formatter` skips redundant re-verification and only applies style/mechanical formatting), adjusting the citation key if needed to match project conventions (e.g., `AuthorYearKeyword`).
  - Edit the `.typ` or `.tex` section to refine any overstated claims/nuances and insert `@key` / `#cite(...)` (Typst) or `\cite{...}` (LaTeX) at the exact claims they support.
  - Compile the PDF via `scientific-writing` (`typst compile` for `.typ`, or `build_paper.py` for `.tex` to purge auxiliary files).
  - Present the claim-by-claim summary and applied changes concisely in chat.

## Rate Limiting & Usage Discipline

- **Exact billing rule:** Every **1–100 papers** returned by `consensus:search` counts as **1 search charge** (so `page_size: 100` costs the same as `page_size: 20`, while `page_size: 200–300` costs 2–3×).
- **Free MCP tools (0 usage):** `get_usage`, `list_collections`, `list_papers_in_collection`, `create_collection`, `update_collection`, and `add_papers_to_collection`.
- Keep query count low: run **1 broad `search` call (`page_size: 100`)** by default (2 max if topics are genuinely unrelated).
- **Never** run `consensus:create_thread` for routine questions or lab/course reports — reserve it strictly for thesis-level deep work or explicit requests.

## Common Mistakes

1. **Using the browser subagent when Consensus MCP is active:** Always use `consensus:search` first—it uses far fewer tokens, is deterministic, and creates no thread history clutter.
2. **Calling `create_thread` for routine checks or exceeding `page_size: 100` unprompted:** Burns monthly quota fast; stick to `consensus:search` with `page_size: 100` unless the user asks for thesis-level deep synthesis.
3. **Forgetting to save cited papers into a Consensus collection:** Always file actually used papers via the free library tools (`list_collections` → `create_collection` if needed → `add_papers_to_collection`).
4. **Spawning a new browser subagent after login (fallback path):** Always call `send_message` with the **existing** subagent `conversationId` to stay in the same authenticated tab.
5. **Citation bloat:** Do not add 6–10 papers for a single report section. Pick the **1–2 strongest papers** that cover multiple claims in the section.
6. **Guessing BibTeX fields:** Never invent volume, page numbers, or DOIs from memory—fetch via `https://doi.org/<DOI>` (`Accept: application/x-bibtex`) or Consensus's `... -> Cite paper -> BibTeX` modal.
7. **Adding unrequested MCP filters:** Do not set `year_min`, `sjr_max`, `study_types`, `domain`, or `open_access` unless the user explicitly asks for them.
