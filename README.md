# agent-skills

A curated collection of production-ready skills for **Google Antigravity**, **Claude Code**, and compatible AI coding agents—built for scientific research, LaTeX publishing, engineering workflows, and strict repository automation.

Instead of copy-pasting prompts across projects, `./install.sh` installs every skill via **per-skill symlinks**, so updates (`git pull`) go live everywhere immediately and you can mix in colleagues' skill repos without conflicts.

---

## Included Skills

### Research, Writing & Publishing
- **`scientific-writing`** — Minimum Viable Complexity (MVC) prose, epistemic calibration, 1:1 nomenclature (zero synonyms), upright descriptive subscripts, LaTeX invariants (`\autoref`, subfigure spacing), and automated `latexmk` PDF build + clutter purge.
- **`evidence-ledger`** — Builds and deterministically verifies a NotebookLM-style `evidence_ledger.md` mapping claims to exact verbatim PDF phrases, page numbers, scope/caveats, and human review status.
- **`notebooklm-claim-checker`** — Verifies scientific claims against curated sources in Google NotebookLM and persists cited passages to `evidence_ledger.md`.
- **`consensus-claim-checker`** — Verifies scientific claims against Consensus literature (MCP default with browser fallback), extracts exact BibTeX citations, and persists cited passages to `evidence_ledger.md`.
- **`systematic-sota-search`** — Runs and audits reproducible Scopus and Web of Science Core Collection queries via the browser subagent, diffs counts against the verified search log, screens records, and reconciles query tables and funnel figures.
- **`paper-speed-reading`** — Triages and coaches 3-pass critical reading of research papers.
- **`zotero-note-extractor`** — Extracts PDF highlights, comments, and annotations directly from local Zotero 7 SQLite databases.
- **`scholar-kit`** — Bilingual (EN / PT-PT) readability, ADPE style, and PT-BR/AI-ism checks plus university vault automation.

### Learning, Presentations & Media
- **`anki-flashcards`** — Generates high-retention engineering flashcards (Theory, Method, Mental Model) and syncs via AnkiConnect.
- **`concept-explainer`** — Socratic engineering mentor (Main Idea $\to$ Visual Explanation $\to$ Socratic Question).
- **`keynote-presentations`** — Safe AppleScript workflow for editing `.key` decks without losing live edits.
- **`audio-transcription`** — Local Apple Silicon GPU (`mlx-whisper`) and Gemini transcription with automatic terminology injection.

### Agent & Repository Workflows
- **`repo-preset`** — Scaffolds new Python repos and non-destructively adapts existing ones with `uv`, maximum-strictness Ruff, `ty`, `pytest`, and a hard no-comments gate.
- **`caveman`** — Ultra-dense, zero-fluff communication mode to save tokens.
- **`delegate-gemini`** — Offloads mechanical bulk tasks to Gemini CLI (`agy -p`).

---

## Quick Start

```bash
git clone git@github.com:gabriel-t-ribeiro/agent-skills.git ~/Documents/GitHub/agent-skills
cd ~/Documents/GitHub/agent-skills
./install.sh
```

By default, `./install.sh` symlinks every skill in `skills/` into `~/.gemini/config/skills/` so Antigravity discovers them globally.

## Working with Colleagues' Skills

Because `~/.gemini/config/skills/` uses individual per-skill symlinks, you can mix these skills with other repositories cleanly:

```bash
git clone <colleague-repo-url> ~/Documents/GitHub/colleague-skills
./install.sh --link ~/Documents/GitHub/colleague-skills
```

To update later, run `git pull`—the symlinks stay live.

## Installer Options

- `./install.sh --status` — list all installed skills and their symlink sources
- `./install.sh --prune` — remove broken symlinks after deleting or renaming a skill
- `./install.sh --link <path>` — symlink an external skill or skill repo into your targets
- `./install.sh --claude` — also link into `~/.claude/skills/`
- `./install.sh --agents` — also link into `~/.agents/skills/`
- `./install.sh --all` — link into Antigravity, Claude, and `~/.agents/skills/`
- `./install.sh --replace` — replace existing non-symlink directories at the target
