---
name: systematic-sota-search
description: >-
  Runs, re-verifies, and audits systematic State of the Art (SotA) literature searches across Scopus and Web of Science Core Collection via the browser subagent, diffs live counts against the project's single verified search log, screens and classifies records, and keeps report tables, funnel figures, and Zotero/BibTeX references aligned. Trigger whenever the user asks to run or re-run Scopus or Web of Science queries, replicate a query across databases, audit or update a literature funnel/search log, check if changing a publication window changes hit counts, or back up a SotA section with reproducible database searches.
---

# Systematic SotA Database Search & Backing

Executes and audits reproducible database searches (Scopus primary, Web of Science cross-check), tracks every record in a single verified search log, and keeps the manuscript's query table, funnel figure, and citations consistent.

## Scope & Companion Skills

- **This skill owns:** Boolean query protocol (`Scopus`, `Web of Science`), browser execution and auth/subscription checks, title-by-title diffing against prior runs, screening verdicts, and funnel/log reconciliation.
- **Delegate outside work:**
  - Semantic search, OA discovery, and DOI-to-BibTeX lookup → `consensus-claim-checker`.
  - Verbatim quote verification against local PDFs → `evidence-ledger`.
  - Funnel/matrix visual restyling → `great-graphs`.
  - Manuscript edits, formatting invariants, and PDF compilation → `scientific-writing`.

## Workflow

### 1. Lock the Search Protocol
Before touching any database, confirm in the project's search log (one authoritative `.md` file per project, e.g., `w48_dpe_literature_search.md`):
- **Research question:** One neutral question stating what the search surveys (without presupposing the user's proposed method).
- **Database roles:**
  - **Primary:** Scopus (`TITLE-ABS-KEY`, reproducible boolean syntax, structured export).
  - **Cross-check:** Web of Science Core Collection (`TS=`, institutional access required).
- **Verbatim query strings & window:** Keep `PUBYEAR > YYYY` (Scopus) and `PY=(YYYY-YYYY)` (WoS) consistent across sibling queries unless a specific query intentionally differs (document the reason explicitly). Note the exact operator: `PUBYEAR > 2019` means **2020+**; `PUBYEAR > 2020` means **2021+**.
- **Scope separation:** Record **database query hits** separately from non-database additions (Consensus, citation snowballing, prior Zotero foundational works).

*Done when:* Every query string, target database, date window, and inclusion/exclusion rule is written down verbatim.

### 2. Run Indexed Queries via the `browser` Subagent
Delegate live searches to the `browser` subagent (`Model: "flash"`). Pass verbatim query strings and exact URLs:

- **Scopus** (`https://www.scopus.com/pages/home#basic` → Advanced Document Search):
  - Syntax: `TITLE-ABS-KEY ( ... ) AND PUBYEAR > YYYY`
  - Confirm institutional session is unlocked.
  - Capture exact hit count, exact query string executed, run date, and every matching record (title, first author, year, venue).
- **Web of Science Core Collection** (`https://www.webofscience.com/wos/woscc/basic-search` — do **not** deep-link directly to `fielded-search` or `advanced-search`, as the Angular SPA can bounce direct loads to `/wos/error`):
  - Wait for `basic-search` to redirect to `smart-search` (`Smart Search - Web of Science Core Collection`). Do not paste Boolean `TS=(...) AND PY=(...)` queries into the Smart Search bar (it rejects them with an invalid-query error).
  - Even if the footer displays `"Web of Science Free View"`, click the in-app **Advanced Search** link (`href="/wos/woscc/fielded-search"`), which routes inside the SPA to `DOCUMENTS` (`Web of Science Core Collection`, `Editions: All`).
  - Click the **QUERY BUILDER** tab (`href="/wos/woscc/advanced-search"`), paste the verbatim query (`TS=( ... ) AND PY=(YYYY-YYYY)`) into **Query Preview**, and click **Search** (`exact: true`). Wait for `/results from Web of Science/i` on the summary page. (`TS` searches title, abstract, author keywords, and Keywords Plus — slightly broader than Scopus `TITLE-ABS-KEY`.)
  - If the SPA still denies access or shows a login/SSO prompt after checking in-app navigation, pause with `BLOCKED / AUTH_REQUIRED` and ask the user to sign in via institutional SSO (e.g., Universidade de Aveiro / b-on) in the browser pane. Resume the **same** subagent `conversationId` via `send_message` after login.

**Safety & verification rules:**
- Pause on login prompts, CAPTCHAs, or subscription walls; report the exact access limit cleanly. Never enter credentials or bypass paywalls/access controls.
- Cross-check subagent claims against `BROWSER_HOST_FACTS` (`visited_origins`, `blocked_origins`). Whenever an origin is flagged as blocked, note it clearly and ask the user to verify the count in their open browser tab before updating the manuscript.

*Done when:* Each accessible query returns exact count, query string, database scope, and record list — or is explicitly logged as blocked/subscription-limited with the exact reason.

### 3. Diff Against the Prior Verified Record (Re-runs & Window Changes)
When updating an existing search or testing a new `PUBYEAR`/`PY` cutoff:
1. Match live records **title-by-title** against the previous run in the search log.
2. Separate differences into three buckets:
   - **Window change:** Records intentionally dropped/added by the cutoff change (e.g., 2020 papers when moving `> 2019` to `> 2020`).
   - **New indexing:** Newly published/indexed records since the previous run date.
   - **Unexpected drops:** Records inside the same window that disappeared (flag for manual verification in the open database tab).
3. Check **downstream citation impact**: grep the manuscript (`chapters/`, `.typ`, `.tex`) for every dropped *kept* paper and tell the user where it is cited (prose, synthesis table, closest-competitor table, gap statement) so they can decide whether to remove it or retain it as a foundational work outside the query.

*Done when:* The user sees exact before/after counts, the exact list of added/dropped records, and every manuscript citation affected.

### 4. Screen, Access-Check, and Tag Records
Assign every unique database record exactly one verdict:
- **Retained (corpus):** On-topic, full text read and classified into a paradigm family.
- **Excluded (title/abstract):** Off-topic with explicit reason (e.g., pump sizing, IoT monitoring, forecasting without control, leak-detection review).
- **Excluded (full-text / out of scope):** Abstract looked eligible, dropped after reading (e.g., project overview without methods/results).
- **No access:** Eligible by abstract, paywalled outside university subscription (log title/venue; never claim it was analyzed).

Record AI assistance transparently (abstract screening/tagging assisted by LLM; retained records verified by the author).

*Done when:* `raw hits → unique records → eligible abstracts → retained full-text` arithmetic reconciles with zero unexplained records.

### 5. Reconcile the Single Verified Log & Manuscript Artifacts
After the user approves count/window changes, update in this order:
1. **Single verified search log (`.md`):** Update query table, run date, exact counts, per-record verdict table, and known limitations (e.g., `WoS Query D not run: Free View / no institutional subscription`).
2. **Manuscript query table & prose (`chapters/`):** Match verbatim query strings, database names (`Scopus`, `Web of Science Core Collection`), raw/new/kept counts, and any updated cross-check counts.
3. **Funnel figure (`.svg` / `.png`):** Keep database-retrieved counts distinct from separately added sources (or omit non-database additions if the figure strictly illustrates database queries). Ensure every box count matches the table and prose verbatim, with zero text/border overlaps.
4. **Zotero / BibTeX rule:** Only cite papers whose PDF exists in local Zotero. For any new retained paper missing from Zotero, provide its DOI to the user rather than editing `.bib` directly.
5. **Recompile & verify:** Compile the PDF via `scientific-writing` and visually inspect the rendered query table and funnel page.

*Done when:* Search log, query table, prose, and rendered funnel figure agree on every number, run date, and limitation.
