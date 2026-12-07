#!/usr/bin/env python3
"""
AnkiConnect Synchronization Helper Script
Pushes flashcards from a .txt file (Question;Answer) to Anki via AnkiConnect API.
"""

import sys
import json
import urllib.request
import argparse
import subprocess
import time
import shutil

ANKI_CONNECT_URL = "http://127.0.0.1:8765"

def is_anki_running():
    try:
        res = subprocess.run(["pgrep", "-x", "Anki"], capture_output=True, text=True)
        return res.returncode == 0
    except Exception:
        return False

def ensure_anki_open():
    if not is_anki_running():
        print("Anki is not running. Launching Anki silently in background (without focus)...")
        if shutil.which("open"):  # macOS
            subprocess.Popen(["open", "-g", "-a", "Anki"])
        # Wait up to 12 seconds for AnkiConnect to respond
        for attempt in range(12):
            time.sleep(1)
            try:
                payload = json.dumps({"action": "version", "version": 6}).encode("utf-8")
                req = urllib.request.Request(ANKI_CONNECT_URL, data=payload, headers={"Content-Type": "application/json"})
                with urllib.request.urlopen(req, timeout=1) as response:
                    res = json.loads(response.read().decode("utf-8"))
                    if res.get("result") == 6:
                        print("AnkiConnect is ready.")
                        return
            except Exception:
                continue
        print("Warning: Anki launched, continuing to attempt connection...")

def request_anki(action, **params):
    payload = json.dumps({"action": action, "version": 6, "params": params}).encode("utf-8")
    req = urllib.request.Request(ANKI_CONNECT_URL, data=payload, headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=5) as response:
            res = json.loads(response.read().decode("utf-8"))
            if len(res) != 2:
                raise Exception("Response has unexpected number of fields")
            if "error" not in res:
                raise Exception("Response missing error field")
            if "result" not in res:
                raise Exception("Response missing result field")
            if res["error"] is not None:
                raise Exception(res["error"])
            return res["result"]
    except urllib.error.URLError as e:
        sys.stderr.write(f"Error connecting to AnkiConnect at {ANKI_CONNECT_URL}: {e}\n")
        sys.stderr.write("Ensure Anki is open and AnkiConnect add-on (2055492159) is enabled.\n")
        sys.exit(1)

CREATE_DECK = False

def ensure_deck(deck_name):
    decks = request_anki("deckNames")
    if deck_name not in decks:
        parent = deck_name.rsplit('::', 1)[0] if '::' in deck_name else None
        if not CREATE_DECK and parent not in decks:
            raise SystemExit(f"Deck '{deck_name}' does not exist. Use an existing deck (see deckNames) or pass --create-deck if the user asked for a new one.")
        print(f"Creating deck '{deck_name}'...")
        request_anki("createDeck", deck=deck_name)

def import_flashcard_file(file_path, deck_name, model_name="Basic"):
    ensure_anki_open()
    ensure_deck(deck_name)
    
    notes = []
    with open(file_path, "r", encoding="utf-8") as f:
        for idx, line in enumerate(f, start=1):
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            parts = line.split(";")
            if len(parts) != 2:
                sys.stderr.write(f"Warning: Line {idx} has {len(parts)-1} semicolons (expected exactly 1). Skipping or check syntax:\n{line}\n")
                continue
            front, back = parts[0].strip(), parts[1].strip()
            notes.append({
                "deckName": deck_name,
                "modelName": model_name,
                "fields": {
                    "Front": front,
                    "Back": back
                },
                "options": {
                    "allowDuplicate": False,
                    "duplicateScope": "deck"
                }
            })
            
    if not notes:
        print("No valid notes found to import.")
        return

    print(f"Adding {len(notes)} notes to deck '{deck_name}'...")
    results = request_anki("addNotes", notes=notes)
    added = sum(1 for r in results if r is not None)
    duplicates = sum(1 for r in results if r is None)
    print(f"Import complete: {added} added, {duplicates} skipped (duplicates or invalid).")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Sync flashcard text file to Anki.")
    parser.add_argument("file", help="Path to flashcard file (semicolon separated)")
    parser.add_argument("--create-deck", action="store_true", help="Allow creating a new deck (only if the user asked)")
    parser.add_argument("--deck", required=True, help="Target Anki deck name")
    parser.add_argument("--model", default="Basic", help="Note type (default: Basic)")
    args = parser.parse_args()

    CREATE_DECK = args.create_deck
    import_flashcard_file(args.file, args.deck, args.model)
