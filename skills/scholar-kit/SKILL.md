---
name: scholar-kit
description: Runs the local scholar-kit toolkit for bilingual (EN / pt-PT) scientific writing checks (readability, Flesch/Flesch-Kincaid, ADPE style, PT-BR/AI-ism detection, pt-PT spelling via writecheck) and Obsidian university vault automation (uni.py watch/transcribe/organize/enrich/generate-note and vault_tidy.py naming checks). Use whenever the user asks to run writecheck or scholar-kit, audit a paper/report/note for readability, ADPE style, or PT-PT/PT-BR issues, or run vault tidy/organization/enrichment scripts.
---

# Scholar-Kit Toolkit

`scholar-kit` lives in `~/Documents/GitHub/scholar-kit` with its Python virtual environment at `~/Documents/GitHub/scholar-kit/.venv`.

Never create a `.venv` inside the Obsidian vault (`0_uni_obsidian`) or Google Drive. Always invoke the binaries from `~/Documents/GitHub/scholar-kit/.venv/bin/`.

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
1. Run `"$VENV/writecheck" "<target>"` (pass `--lang pt` or `--lang en` if known).
2. Summarize overall Flesch Reading Ease, Flesch-Kincaid Grade Level, hardest sentences, ADPE style findings, PT-BR/AI-ism hits, and spelling flags.
3. If the user asks to fix issues, apply edits while preserving technical meaning and PT-PT terminology, then re-run `writecheck` to verify.

---

## 2. Obsidian Vault Automation (`uni.py` / `scholar-kit vault`)

Hub script: `"$VENV/python" "$SK_REPO/uni_vault/uni.py" <command>` (or `"$VENV/scholar-kit" vault <command>`).

| Command | Purpose | Example |
|---|---|---|
| `organize [--dry-run]` | Move loose `.md`/audio/PDF/prints from vault root into course folders | `uni.py organize --dry-run` |
| `enrich <pdf_path>` | Extract slide text/structure from a lecture PDF | `uni.py enrich "vault/2m1s_ppfm/ppfm_pdfs/w38_ppfm_lecture1.pdf"` |
| `transcribe <audio_path>` | Local Metal MLX-Whisper transcription + note linking | `uni.py transcribe "vault/2m1s_ppfm/ppfm_mp/w39_ppfm_a1.m4a"` |
| `generate-note <weekly_note.md>` | Prepare folder/context for consolidated AI notes | `uni.py generate-note "vault/2m1s_ppfm/w39_ppfm_lecture.md"` |
| `watch <discipline>` | Real-time class folder monitor (`dpe`, `ppfm`, `savi`, `ma`, `sem`, `adpe`) | `uni.py watch ppfm` |
| `test-cloud <audio>` | Benchmark cloud transcription (`--gemini` or `--groq`) | `uni.py test-cloud "<audio>" --gemini` |
| `test-model <audio>` | Benchmark alternative local MLX Whisper model | `uni.py test-model "<audio>"` |

- Always run `organize --dry-run` before `organize` so the user can review moves.
- `watch` is a long-running interactive terminal daemon; only start it if explicitly requested.

---

## 3. Vault Naming & Link Hygiene (`vault_tidy.py`)

Enforces `snake_case` English filenames in `0_uni_obsidian`.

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
- Run `vault_tidy.py check` after creating or modifying files in `0_uni_obsidian`.
