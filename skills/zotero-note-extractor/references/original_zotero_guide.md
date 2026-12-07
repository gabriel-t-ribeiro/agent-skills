---
disciplina: GERAL
tipo: guide
origem: ai_made
assunto: How AI agents can access Zotero notes and annotations locally
tags:
  - zotero
  - agent_guide
  - sqlite
  - automation
---

# Direct Access to Zotero Notes and Annotations for AI Agents

This guide documents the technical procedure that AI agents must follow to query user notes, text highlights, freehand ink marks, and PDF comments directly from the user's local Zotero 7 library, bypassing active database file lock errors (`database is locked (5)`).

---

## 1. Why Direct SQLite Access Fails

When Zotero 7 is running, it holds an exclusive write/read lock on the primary database file (`~/Zotero/zotero.sqlite`). Attempting to read it directly often raises `sqlite3.OperationalError: database is locked (5)`.

### Standard Solution: Temporary Snapshot
To perform non-blocking, safe reads without interfering with Zotero:
1. Make a quick copy of `~/Zotero/zotero.sqlite` to `/tmp/zotero_copy.sqlite`.
2. Open the temporary snapshot in read-only mode using Python or the `sqlite3` CLI.

---

## 2. Reference Python Script

The following Python script extracts all annotations, highlights, and comments for any paper using its Zotero item or attachment key (e.g., `W3W5UTHF` or `9R22WZNS`):

```python
import os
import shutil
import sqlite3

# 1. Create a safe temporary copy to avoid database locks
src = os.path.expanduser('~/Zotero/zotero.sqlite')
dst = '/tmp/zotero_copy.sqlite'
shutil.copyfile(src, dst)

conn = sqlite3.connect(dst)
cur = conn.cursor()

# 2. Target item or attachment key (from a zotero:// link)
item_key = 'W3W5UTHF'

# 3. Query correlating annotations, annotation type, text, comments, and page labels
query = """
    SELECT 
        ia.pageLabel,
        ia.type,
        ia.text,
        ia.comment,
        ia.color
    FROM itemAnnotations ia
    JOIN items i ON ia.parentItemID = i.itemID
    WHERE i.key = ?
    ORDER BY CAST(ia.pageLabel AS INTEGER), ia.itemID
"""

cur.execute(query, (item_key,))
rows = cur.fetchall()

print(f"Total annotations found: {len(rows)}")
for page, ann_type, text, comment, color in rows:
    print(f"--- Page {page} (Type {ann_type}) ---")
    if text:
        print(f"  [Highlight]: {text}")
    if comment:
        print(f"  [Comment]: {comment}")

conn.close()
```

---

## 3. Zotero Annotation Types (`ia.type`)

* `1`: **Text Highlight** — The highlighted passage is stored in `ia.text`.
* `4`: **Ink / Freehand Drawing** — Hand-drawn shapes, curves, or lasso selections. `ia.text` is `NULL`.
* `5`: **Underline** — Underlined text stored in `ia.text`.

---

## 4. Resolving Attached PDF File Locations

Attached PDF file paths are stored in the `itemAttachments` table. You can retrieve the absolute path on disk using:

```sql
SELECT path, contentType 
FROM itemAttachments 
WHERE parentItemID = (SELECT itemID FROM items WHERE key = 'ITEM_KEY');
```

In this workspace, many literature PDFs are also stored directly inside the vault under `zotero/2m DPE/` or `zotero/2m1s MA/`.
