#!/usr/bin/env python3
"""
Zotero Local Database Annotation Extractor.
Safely extracts user highlights, text notes, and comments by reading from a temporary SQLite snapshot,
bypassing 'database is locked' errors when Zotero 7 is open.
"""

import os
import sys
import shutil
import sqlite3
import argparse

def get_zotero_annotations(item_key=None, search_term=None, db_path="~/Zotero/zotero.sqlite"):
    src = os.path.expanduser(db_path)
    if not os.path.exists(src):
        sys.stderr.write(f"Error: Zotero database not found at {src}\n")
        sys.exit(1)

    dst = "/tmp/zotero_snapshot.sqlite"
    shutil.copyfile(src, dst)

    conn = sqlite3.connect(dst)
    cur = conn.cursor()

    if item_key:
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
    elif search_term:
        query = """
            SELECT 
                ia.pageLabel,
                ia.type,
                ia.text,
                ia.comment,
                i.key
            FROM itemAnnotations ia
            JOIN items i ON ia.parentItemID = i.itemID
            WHERE ia.text LIKE ? OR ia.comment LIKE ?
            ORDER BY ia.itemID DESC
            LIMIT 50
        """
        term = f"%{search_term}%"
        cur.execute(query, (term, term))
    else:
        query = """
            SELECT 
                ia.pageLabel,
                ia.type,
                ia.text,
                ia.comment,
                i.key
            FROM itemAnnotations ia
            JOIN items i ON ia.parentItemID = i.itemID
            ORDER BY ia.itemID DESC
            LIMIT 25
        """
        cur.execute(query)

    rows = cur.fetchall()
    conn.close()

    if not rows:
        print("No annotations found matching the criteria.")
        return

    print(f"Total annotations retrieved: {len(rows)}")
    for row in rows:
        if item_key:
            page, ann_type, text, comment, color = row
            print(f"--- Page {page or 'N/A'} (Type {ann_type}) ---")
        else:
            page, ann_type, text, comment, key = row
            print(f"--- Item Key: {key} | Page {page or 'N/A'} ---")
        if text:
            print(f"  [Highlight]: {text}")
        if comment:
            print(f"  [Comment]: {comment}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Query local Zotero annotations safely.")
    parser.add_argument("--key", help="Zotero item or attachment key (e.g., W3W5UTHF)")
    parser.add_argument("--search", help="Search string inside highlights or comments")
    args = parser.parse_args()

    get_zotero_annotations(item_key=args.key, search_term=args.search)
