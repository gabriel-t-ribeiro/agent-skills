---
name: zotero-note-extractor
description: Extracts user notes, PDF highlights, comments, and annotations directly from local Zotero 7 SQLite database. Bypasses active database locks via temporary snapshot. Use when the user asks to fetch highlights, read Zotero paper notes, search annotations, or query literature citations by Zotero item key.
---

# Zotero Note Extractor Skill

This skill allows the agent to extract text highlights, colored annotations, and user comments directly from local Zotero 7 installations without triggering `database is locked (5)` errors.

---

## 1. Activation Scenarios

Trigger this skill when:
- The user asks to retrieve highlights or notes from Zotero (e.g. *"mostra os meus destaques do paper X"*, *"extrai as anotações do Zotero com a chave W3W5UTHF"*).
- Synthesizing related literature for thesis reviews (ADPE, DPE) using user annotations.
- Searching personal Zotero annotations for specific keywords or concepts.

---

## 2. Technical Invariant: Safe Snapshot Access

When Zotero 7 is open on macOS, `~/Zotero/zotero.sqlite` is locked by SQLite WAL mode. 

**Never** query `~/Zotero/zotero.sqlite` directly. Always run the bundled extraction script, which creates an instantaneous snapshot at `/tmp/zotero_snapshot.sqlite`:

```bash
# Query by specific Zotero item/attachment key:
python3 .agents/skills/zotero-note-extractor/scripts/extract_zotero_annotations.py --key W3W5UTHF

# Search across annotations:
python3 .agents/skills/zotero-note-extractor/scripts/extract_zotero_annotations.py --search "die swell"
```

---

## 3. Zotero Annotation Types Reference
- `type = 1`: Text highlight
- `type = 2`: Note / comment
- `type = 3`: Image/region highlight
- `type = 4`: Freehand ink drawing
