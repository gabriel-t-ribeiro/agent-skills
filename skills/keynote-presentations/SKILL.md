---
name: keynote-presentations
description: Safe procedure for creating, editing and checking Apple Keynote presentations (.key) in this vault via AppleScript, so live edits by the user are never lost and no extra file versions appear. Use whenever the user asks to change, fix, add a slide to, update notes of, or build a Keynote deck (AP1/AP2 presentations, dpe_keynotes folder), or to convert a .pptx to Keynote.
---

# Keynote Presentations Skill: Edit the Live Document, Never the Stale File

The user edits their Keynote deck by hand in the app, often while the agent works. Two incidents (Nov 2026) showed what goes wrong: a deck on disk silently rolled back to an older version, and live edits were discarded when documents were closed without saving. This skill prevents both.

## 1. Golden rules (read before touching any .key)

1. **Edit the open document, in place.** Use AppleScript against the document the user already has open in Keynote. The live document is the truth, not the file on disk.
2. **Never close a document with `saving no`, never `close every document`.** That discards the user's unsaved edits.
3. **Never overwrite the .key file from outside Keynote** (no `cp`, no `rm` + copy, no Save As over it). Do not reopen the file from disk to "refresh" a document that is already open.
4. **Never create a new version file** (`_v2`, `_v3`, `_v4`...). The user wants one file; Keynote's own version history (File > Revert To > Browse All Versions) is the safety net. If a recovery file is unavoidable, say so first and delete it afterwards.
5. **First save the open document, then work.** Saving the live document before any change makes Keynote store a restore point in its own version history, with the user's pending edits included. Only then start editing. (Only for a document that already has a file; an untitled document would raise a Save dialog, so ask the user first.)
6. **Also back up the file**, outside the vault: copy the .key to `~/Documents/claude_render/backup_<name>_<reason>.key`. A backup never replaces the live document.
7. **Do not guess what the user changed.** Read the current text of the slides you touch before editing (section 3) and edit on top of it.

## 2. Check the state first

```bash
# which documents are open, and are they unsaved?
osascript -e 'tell application "Keynote" to return (name of every document) & (modified of every document)'
# file on disk: modification time and size
ls -lT "<path>/<deck>.key"
```
- If the document is **open**: work on it (`document "<name>.key"`, or `document 1` after confirming the name).
- If it is **not open**: open it once, tell the user, and compare the disk file's mtime with what the user last said. If the content looks older than expected (fewer slides, old titles), **stop and tell the user** before doing anything else. Do not "fix" it silently.
- The document name in AppleScript includes the extension (`"deck.key"`).

## 3. Edit procedure

1. **Save the open document first** (`tell application "Keynote" to save document "<deck>.key"`) to create the version-history restore point, and copy a backup (rule 6).
2. Dump the text of the slides to be changed (text items with positions, group items, presenter notes).
3. Make the smallest edit that does the job. Find items **by their text**, not by index, because indices shift.
4. `save` the document again at the end of the edit, so the result is a second version in the history.
5. Export to PDF, render to PNG and **look at every changed slide** (section 5). Report what changed and anything suspicious (typos, overflow).
6. Update `locator.md` if a file was created or its keywords changed.

## 4. AppleScript pitfalls learned the hard way

- **Deleting items:** delete in descending index order (`repeat with i from n to 1 by -1`).
- **New text item:** `tell slide to make new text item with properties {object text:"..."}` is inserted *before* the trailing empty items. Find it by its text afterwards, then set size, colour, font and position. Setting position in the same call as creation is ignored.
- **Setting `object text`** resets run formatting to the first run. Re-apply size, colour and font afterwards. Colours are 16-bit RGB lists (hex value x 257): navy {2827,10794,15420}, teal {3598,31868,34438}, amber {62708,47288,24672}, grey {23387,27499,30069}.
- **Never write `set bold of ... to true`:** there is no such property and it overwrites the text with "true". Use `set font of characters a thru b of object text of t to "Calibri-Bold"`.
- Character ranges work for colour, size and font; setting text on a paragraph or a character range fails.
- `width` and `height` can raise an error on some text items; read `position` only.
- Items inside groups (circles with numbers, cards, boxes) are in `iWork items of group k`. Text items inside a group are not in `text items of slide`.
- Pictures: `delete image 1`, then `make new image with properties {file:POSIX file "..."}`, then set `width` and then `position`.
- A plain hyphen can break a word across lines ("Smart-" / "DLS"): use a non-breaking hyphen `(character id 8209)`.
- `move slide to before slide 7` works; `duplicate slide 6 of d to after slide n of d` works. After moving or adding slides, **renumber the hard-coded slide-number text items** (items near x 860-890, y 495-515).
- Slide numbers, titles and footers are ordinary text items in this project (not placeholders).
- **When writing scripts from the shell:** use a quoted heredoc (`<<'EOF'`) so backticks and dollar signs are not expanded. Never write generated text into a file that may be a symlink without checking it first.

## 5. Verify visually (every time)

```bash
osascript -e 'tell application "Keynote" to export (document "<deck>.key") to POSIX file "<dir>/deck.pdf" as PDF'
swift ~/.claude/skills/keynote-presentations/scripts/render_pdf_to_png.swift <dir>/deck.pdf <dir>
```
`pdftoppm` and LibreOffice are not installed on this Mac; the Swift script renders each page to `slide-NN.png`. Then open the PNGs of the changed slides.

## 6. Creating a deck or converting a .pptx

- Build with `python-pptx` (16:9, 13.333 x 7.5 in). Keynote **refuses to open a .pptx written directly by a script** (the open call hangs or returns missing value). Open it in PowerPoint first and re-save as Open XML (`save p in POSIX file "..." as Open XML presentation`), then open that file in Keynote and Save as .key.
- Charts from python-pptx convert, but Keynote changes the axis: set axis steps explicitly (minimum 0, maximum, `major_unit`) and the number format `0`.
- Pictures generated by code (matplotlib): keep the **generator script and the image** in `2m_dissertation/dpe_slides_assets/<week>_dpe_assets/` inside the vault, never only in a scratch folder. Scripts must run standalone from that folder.

## 7. Deck conventions for this project

- **Language:** English (US) for slides and notes; Portuguese only if the user asks.
- **Palette:** navy `0B2A3C`, teal `0E7C86`, amber `E8962E`, red `C8423B`, light `EEF6F7`, grey `5B6B75`. Fonts: Arial bold for titles, Calibri for body. Titles about 36 pt, body 19-24 pt, nothing below about 14 pt.
- **Slide count and time:** AP2 is 5 minutes: a hello slide, a thanks slide, references (about 10 s each), every other slide about 30 s.
- **Advisor feedback (Nov 2026):** do not use terms or abbreviations that were not introduced (ROA, MPC, WSS, KPI, EPANET, Smart-DLS...). Define them at first use, on the slide or at least in the notes. Do not put running times on slides (they depend on network size); say "real time". Avoid single-paper numbers (for example the 22% saving) as headline results.
- **Presenter notes:** time cue first (`[30 s]  TITLE`), short lines, one idea per line, `IF ASKED:` lines for likely questions, a short "if short on time" version for dense slides. Always match the notes to the current slide text.
- **Claims:** counts or classifications made by the agent are drafts; label them as such on the slide.

## 8. Final report to the user

State: which document was edited (and that it was the open one), what changed per slide, what was checked in the rendered export, what the user should verify, and where backups are. Never claim the deck is unchanged elsewhere without checking.
