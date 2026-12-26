---
name: scholar-kit
description: Runs the local scholar-kit toolkit for bilingual (EN / pt-PT) scientific writing checks (readability, Flesch/Flesch-Kincaid, ADPE style, PT-BR/AI-ism detection, pt-PT spelling via writecheck) and Obsidian university vault automation (uni.py watch/transcribe/organize/enrich/generate-note and vault_tidy.py naming checks). Use whenever the user asks to run writecheck or scholar-kit, audit a paper/report/note for readability, ADPE style, or PT-PT/PT-BR issues, or run vault tidy/organization/enrichment scripts.
---

# Scholar-Kit Toolkit

`scholar-kit` lives in `~/Documents/GitHub/scholar-kit` with its Python virtual environment at `~/Documents/GitHub/scholar-kit/.venv`.

Never create a `.venv` inside your Obsidian vault or cloud-synced folder. Always invoke the binaries from `~/Documents/GitHub/scholar-kit/.venv/bin/`.

## Executable Paths

```bash
VENV="$HOME/Documents/GitHub/scholar-kit/.venv/bin"
SK_REPO="$HOME/Documents/GitHub/scholar-kit"
```

- **Unified CLI:** `"$VENV/scholar-kit"`
- **Writing Guard direct:** `"$VENV/writecheck"`
- **Vault Hub:** `"$VENV/python" "$SK_REPO/uni_vault/uni.py"`
- **Vault Naming Checker:** `"$VENV/python" "$SK_REPO/uni_vault/vault_tidy.py"`

*(If running on another machine where `scholar-kit` is installed globally or in a different path, fall back to `command -v scholar-kit` / `command -v writecheck`.)*

---

## 1. Scientific Writing Guard (`writecheck` / `scholar-kit check`)

Zero-token bilingual (`en` / `pt-PT`) analyzer for `.tex`, `.pdf`, `.md`, `.docx`, `.txt`, or directories (follows LaTeX `\input`/`\include` recursively by default).

### Common Commands

```bash
# Full check (auto-detects EN vs pt-PT)
"$VENV/writecheck" "<target>"

# Enforce strict impersonal voice + readability thresholds
"$VENV/writecheck" "<target>" --lang pt --strict-impersonal --min-ease 35 --fail-on-issues

# Focus on a single mode: all | readability | style | spelling
"$VENV/writecheck" "<target>" --mode style

# Machine-readable or Markdown output
"$VENV/writecheck" "<target>" --json
"$VENV/writecheck" "<target>" --markdown --output report.md

# Add a valid technical term to the pt-PT spelling whitelist
"$VENV/writecheck" --whitelist-add "<term>"
```

### Useful Flags
- `--lang {auto,en,pt}` — Document language (default: `auto`)
- `--mode {all,readability,style,spelling}` — Subset of checks (default: `all`)
- `--no-sections` — Skip per-section readability breakdown
- `--top-sentences N` — Number of hardest sentences to show (default: `5`)
- `--no-recursive` — Do not follow `\input`/`\include` or subdirectories
- `--include-references` — Include bibliography/references sections
- `--strict-impersonal` — Flag first-person pronouns (`I`, `we`, `our`, `eu`, `nós`, `nosso`) outside Intro/Conclusions
- `--min-ease X` / `--max-grade Y` / `--fail-on-issues` — Non-zero exit gates for CI/verification

### Workflow When Checking a Document
1. **Choose the right mode:**
   - During iterative `.tex` editing, run `"$VENV/writecheck" "<target>" --mode style` as a fast post-edit lint gate.
   - For full-section or final reviews, run `"$VENV/writecheck" "<target>"` (full readability + style + spelling).
   - **Triage note for LaTeX:** Ignore `LONG_SENTENCE` hits inside `\preencher{...}` / TODO placeholders and `PT_BARE_SMALL_NUMERAL` false positives on standard polymer/norm codes (e.g., `PA6`, `ISO 20457`).
2. **Interpret, don't just dump numbers.** Translate raw metrics into plain-English meaning, engineering benchmarks, and concrete next actions:
   - **Flesch Reading Ease (0–100, higher = easier):**
     - Engineering / scientific targets by language: **EN: 25–45** vs. **PT-PT: ~35–55** (the ADPE PT formula `226 - 1.04*ASL - 72*ASW` naturally scores ~15–20 points higher than EN `206.835 - 1.015*ASL - 84.6*ASW`). Dense technical prose is naturally lower than general news, but `< 20` (EN) or `< 30` (PT-PT) signals a wall of text.
     - Always inspect **per-section body scores** rather than trusting the overall FRE alone, since short annex captions or stub sections inflate the document average.
     - Explain *why* a body section is low: driven either by long sentences (**ASL** > 25–28 words/sentence) or heavy polysyllabic/nominalized phrasing (e.g., legal/normative text where technical terms cannot be simplified).
   - **ASL (Average Sentence Length):** An average of **15–25 words/sentence** is typical. About 30 words is a guide for a single sentence, not a limit. A longer one is fine if it is clear on first read, so check `LONG_SENTENCE` hits (> 35 words) before splitting them.
   - **FKGL (Flesch-Kincaid Grade Level):** Approximate years of education needed to read it on first pass. Engineering reports typically land around **12–16**; **> 16** means a reader has to re-read sentences to parse them.
   - **Before/After & Metric Formatting:** Start with a 1-sentence practical takeaway, then present a compact table (`Metric | Value (or Before -> After) | Target | Plain-English Meaning`) or short `— Meaning: ...` per line. Never just echo `writecheck`'s bracketed tags (`[OK]`, `[natural variation]`, `[dense technical]`); always translate what the number means for the reader.
   - **Grade-level indices (`FKGL`, `ARI`, `Coleman-Liau`):** Keep all three, and briefly explain what each measures—`FKGL` (syllables/word + sentence length), `ARI` (characters/word + sentence length; useful for technical terms), `Coleman-Liau` (characters/100 words; ignores syllables).
   - **Stylometry (only if shown):** Briefly translate them too—e.g. `Lexical Density 84.7%` -> *"Very noun/term-heavy; normal for specs, tiring in prose"*, `Sentence Length CV 0.318` -> *"Good mix of short and long sentences"*, `Adjacent Overlap 53.8%` -> *"Sentences link well to each other"*.
   - **Narrative hints (always LOW, never fail `--fail-on-issues`):** `PROSE_LIST`, `PROSE_SEMICOLON`, `PROSE_DASH`, and `PARAGRAPH_LINK` are prompts for judgement in report, paper, and dissertation body text. Ignore them for vault notes and slides. `PARAGRAPH_LINK` cannot see links made by meaning, so read both paragraphs before mentioning it. Summarize the ones that matter instead of listing every hit. The writing rules live in `scientific-writing`.
   - **Prose profile:** Semicolons, list items, and connectors per 1000 words beside five published papers. Information only. Never turn it into a score or target.
   - **Actionable Next Step:** Point to the 1–3 worst sections or hardest sentences and state *what* to do (e.g., *"Split the 38-word sentence in Section 2 into two"*, *"Replace PT-BR/AI-ism hits"*).
3. If the user asks to fix issues, apply edits while preserving technical meaning and PT-PT terminology, then re-run `writecheck` to verify.

---

## 2. Obsidian Vault Automation (`uni.py` / `scholar-kit vault`)

Hub script: `"$VENV/python" "$SK_REPO/uni_vault/uni.py" <command>` (or `"$VENV/scholar-kit" vault <command>`).

| Command | Purpose | Example |
|---|---|---|
| `organize [--dry-run]` | Move loose `.md`/audio/PDF/prints from vault root into course folders | `uni.py organize --dry-run` |
| `enrich <pdf_path>` | Extract slide text/structure from a lecture PDF | `uni.py enrich "vault/<course>/<disc>_pdfs/w38_<disc>_lecture1.pdf"` |
| `transcribe <audio_path>` | Local Metal MLX-Whisper transcription + note linking | `uni.py transcribe "vault/<course>/<disc>_mp/w39_<disc>_a1.m4a"` |
| `generate-note <weekly_note.md>` | Prepare folder/context for consolidated AI notes | `uni.py generate-note "vault/<course>/w39_<disc>_lecture.md"` |
| `watch <discipline>` | Real-time class folder monitor (e.g., `<discipline>`) | `uni.py watch <discipline>` |
| `test-cloud <audio>` | Benchmark cloud transcription (`--gemini` or `--groq`) | `uni.py test-cloud "<audio>" --gemini` |
| `test-model <audio>` | Benchmark alternative local MLX Whisper model | `uni.py test-model "<audio>"` |

- Always run `organize --dry-run` before `organize` so the user can review moves.
- `watch` is a long-running interactive terminal daemon; only start it if explicitly requested.

---

## 3. Vault Naming & Link Hygiene (`vault_tidy.py`)

Enforces `snake_case` English filenames in the configured Obsidian vault.

```bash
# List filenames outside the naming convention (safe, read-only)
"$VENV/python" "$SK_REPO/uni_vault/vault_tidy.py" check

# Generate rename plan CSV (uni_vault/rename_map.csv)
"$VENV/python" "$SK_REPO/uni_vault/vault_tidy.py" plan

# Apply approved renames and update all wikilinks + locator.md
"$VENV/python" "$SK_REPO/uni_vault/vault_tidy.py" apply

# Revert the last apply
"$VENV/python" "$SK_REPO/uni_vault/vault_tidy.py" undo
```

- Never rename vault files manually; always use `vault_tidy.py` (`plan` -> review -> `apply`) so wikilinks and `locator.md` stay intact.
- Run `vault_tidy.py check` after creating or modifying files in your Obsidian vault.
