#!/usr/bin/env python3
"""Deterministic Ctrl+F verifier and search helper for evidence_ledger.md."""

from __future__ import annotations

import argparse
import re
import shutil
import subprocess
import sys
import unicodedata
from dataclasses import dataclass
from pathlib import Path

LIGATURES = {
    "\ufb00": "ff",
    "\ufb01": "fi",
    "\ufb02": "fl",
    "\ufb03": "ffi",
    "\ufb04": "ffl",
    "\ufb05": "ft",
    "\ufb06": "st",
}

PUNCT_TRANSLATION = str.maketrans(
    {
        "\u2018": "'",
        "\u2019": "'",
        "\u201a": "'",
        "\u201c": '"',
        "\u201d": '"',
        "\u201e": '"',
        "\u2013": "-",
        "\u2014": "-",
        "\u2212": "-",
        "\u00a0": " ",
        "\u00ad": "",
    }
)

CLAIM_RE = re.compile(r"^###\s+\[(C\d+)\]\s*(.*)$")
EVIDENCE_RE = re.compile(
    r"^(?P<indent>\s*-\s+)`(?P<pdf>[^`]+)`(?P<meta>.*?)(?:\s*\[(?P<tag>MATCH[^\]]*|NOT FOUND[^\]]*|MISSING PDF|REMOTE[^\]]*)\])?\s*:\s*$"
)
QUOTE_RE = re.compile(r'^\s*>\s*"?(.*?)"?\s*$')


@dataclass
class QuoteCheck:
    claim_id: str
    line_index: int
    pdf_name: str
    quote: str
    status: str
    pages: list[int]
    detail: str = ""


def normalize_text(text: str, casefold: bool = False) -> str:
    text = unicodedata.normalize("NFKC", text)
    for src, dst in LIGATURES.items():
        text = text.replace(src, dst)
    text = text.translate(PUNCT_TRANSLATION)
    text = re.sub(r"(\w)-\s*\n\s*(\w)", r"\1\2", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text.casefold() if casefold else text


def extract_pdf_pages(pdf_path: Path) -> list[str]:
    try:
        import fitz

        with fitz.open(pdf_path) as doc:
            return [page.get_text("text") or "" for page in doc]
    except ImportError:
        pass

    try:
        from pypdf import PdfReader

        reader = PdfReader(str(pdf_path))
        return [(page.extract_text() or "") for page in reader.pages]
    except ImportError:
        pass

    if shutil.which("pdftotext"):
        proc = subprocess.run(
            ["pdftotext", str(pdf_path), "-"],
            check=True,
            capture_output=True,
            text=True,
        )
        return proc.stdout.split("\f")

    raise RuntimeError(
        "No PDF text extractor found. Install pypdf or pymupdf, or ensure pdftotext is on PATH."
    )


def index_pdfs(pdf_dirs: list[Path]) -> dict[str, Path]:
    index: dict[str, Path] = {}
    for directory in pdf_dirs:
        if not directory.exists():
            continue
        for pdf_path in sorted(directory.rglob("*.pdf")):
            index.setdefault(pdf_path.name, pdf_path)
            index.setdefault(pdf_path.name.casefold(), pdf_path)
    return index


def resolve_pdf(pdf_name: str, pdf_index: dict[str, Path], ledger_dir: Path) -> Path | None:
    candidate = Path(pdf_name)
    if candidate.is_absolute() and candidate.exists():
        return candidate
    rel = (ledger_dir / pdf_name).resolve()
    if rel.exists():
        return rel
    if pdf_name in pdf_index:
        return pdf_index[pdf_name]
    basename = Path(pdf_name).name
    return pdf_index.get(basename) or pdf_index.get(basename.casefold())


def find_quote_pages(quote: str, pages: list[str]) -> tuple[list[int], str]:
    exact_needle = normalize_text(quote, casefold=False)
    if not exact_needle:
        return [], "empty quote"

    exact_hits = [
        idx + 1
        for idx, page_text in enumerate(pages)
        if exact_needle in normalize_text(page_text, casefold=False)
    ]
    if exact_hits:
        return exact_hits, "exact"

    folded_needle = normalize_text(quote, casefold=True)
    folded_hits = [
        idx + 1
        for idx, page_text in enumerate(pages)
        if folded_needle in normalize_text(page_text, casefold=True)
    ]
    if folded_hits:
        return folded_hits, "case-insensitive"

    full_joined = normalize_text(" ".join(pages), casefold=True)
    if folded_needle in full_joined:
        return [], "cross-page"

    return [], "not found"


def format_pages(pages: list[int]) -> str:
    if not pages:
        return ""
    if len(pages) == 1:
        return f"p. {pages[0]}"
    return "pp. " + ", ".join(str(p) for p in pages)


def verify_ledger(
    ledger_path: Path, pdf_dirs: list[Path], update: bool = False
) -> tuple[list[QuoteCheck], bool]:
    lines = ledger_path.read_text(encoding="utf-8").splitlines()
    pdf_index = index_pdfs(pdf_dirs)
    page_cache: dict[Path, list[str]] = {}
    results: list[QuoteCheck] = []
    updated_lines = list(lines)

    current_claim = "HEADER"
    i = 0
    while i < len(lines):
        claim_match = CLAIM_RE.match(lines[i])
        if claim_match:
            current_claim = claim_match.group(1)
            i += 1
            continue

        ev_match = EVIDENCE_RE.match(lines[i])
        if not ev_match:
            i += 1
            continue

        pdf_name = ev_match.group("pdf").strip()
        indent = ev_match.group("indent")
        meta = ev_match.group("meta").rstrip()

        quote_parts: list[str] = []
        anchor_parts: list[str] = []
        j = i + 1
        while j < len(lines) and not lines[j].strip():
            j += 1

        while j < len(lines) and lines[j].lstrip().startswith(">"):
            q_match = QUOTE_RE.match(lines[j])
            if q_match and q_match.group(1).strip():
                quote_parts.append(q_match.group(1).strip())
            j += 1

        k = j
        while k < len(lines) and not lines[k].strip():
            k += 1
        if k < len(lines) and lines[k].lstrip().startswith("```"):
            k += 1
            while k < len(lines) and not lines[k].lstrip().startswith("```"):
                if lines[k].strip():
                    anchor_parts.append(lines[k].strip())
                k += 1
            if k < len(lines) and lines[k].lstrip().startswith("```"):
                k += 1
            j = k

        quote = " ".join(quote_parts).strip() or " ".join(anchor_parts).strip()

        if pdf_name.casefold() in {"remote", "abstract", "consensus", "web"}:
            tag = "[REMOTE]"
            results.append(QuoteCheck(current_claim, i, pdf_name, quote, "REMOTE", []))
        else:
            pdf_path = resolve_pdf(pdf_name, pdf_index, ledger_path.parent)
            if pdf_path is None:
                tag = "[MISSING PDF]"
                results.append(
                    QuoteCheck(current_claim, i, pdf_name, quote, "MISSING PDF", [])
                )
            else:
                if pdf_path not in page_cache:
                    page_cache[pdf_path] = extract_pdf_pages(pdf_path)
                pages, mode = find_quote_pages(quote, page_cache[pdf_path])
                if pages:
                    page_str = format_pages(pages)
                    tag = f"[MATCH {page_str}]"
                    results.append(
                        QuoteCheck(current_claim, i, pdf_name, quote, "MATCH", pages, mode)
                    )
                elif mode == "cross-page":
                    tag = "[MATCH cross-page]"
                    results.append(
                        QuoteCheck(current_claim, i, pdf_name, quote, "MATCH", [], mode)
                    )
                else:
                    tag = "[NOT FOUND]"
                    results.append(
                        QuoteCheck(current_claim, i, pdf_name, quote, "NOT FOUND", [], mode)
                    )

        if update:
            updated_lines[i] = f"{indent}`{pdf_name}`{meta} {tag}:"

        i = j

    if update and updated_lines != lines:
        ledger_path.write_text("\n".join(updated_lines) + "\n", encoding="utf-8")

    has_failure = any(r.status in {"NOT FOUND", "MISSING PDF"} for r in results)
    return results, not has_failure


def search_pdfs(pdf_dirs: list[Path], query: str, max_hits: int = 15) -> int:
    pdf_index = index_pdfs(pdf_dirs)
    seen_paths = sorted(set(pdf_index.values()))
    if not seen_paths:
        print("No PDF files found in the provided --pdf-dir path(s).", file=sys.stderr)
        return 1

    needle = normalize_text(query, casefold=True)
    hits = 0
    for pdf_path in seen_paths:
        try:
            pages = extract_pdf_pages(pdf_path)
        except Exception as exc:
            print(f"[ERROR] {pdf_path.name}: {exc}", file=sys.stderr)
            continue

        for page_num, page_text in enumerate(pages, start=1):
            norm_page = normalize_text(page_text, casefold=False)
            norm_lower = norm_page.casefold()
            start = 0
            while True:
                pos = norm_lower.find(needle, start)
                if pos == -1:
                    break
                left = max(0, pos - 120)
                right = min(len(norm_page), pos + len(needle) + 160)
                snippet = norm_page[left:right].strip()
                print(f"{pdf_path.name} (p. {page_num}):")
                print(f'  > "{snippet}"')
                hits += 1
                if hits >= max_hits:
                    print(f"... reached max_hits={max_hits}")
                    return 0
                start = pos + len(needle)

    if hits == 0:
        print(f"No matches found for: {query!r}")
        return 1
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Verify verbatim quotes in evidence_ledger.md against local PDFs."
    )
    parser.add_argument(
        "--ledger",
        type=Path,
        help="Path to evidence_ledger.md to verify.",
    )
    parser.add_argument(
        "--pdf-dir",
        type=Path,
        action="append",
        default=[],
        help="Directory containing local PDFs (may be passed multiple times).",
    )
    parser.add_argument(
        "--update",
        action="store_true",
        help="Update [MATCH p. N] / [NOT FOUND] tags in-place in evidence_ledger.md.",
    )
    parser.add_argument(
        "--search",
        type=str,
        help="Search local PDFs for an exact substring and print verbatim snippets + page numbers.",
    )
    parser.add_argument(
        "--max-hits",
        type=int,
        default=15,
        help="Maximum snippets to print in --search mode (default: 15).",
    )
    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()

    if args.search:
        if not args.pdf_dir:
            parser.error("--search requires at least one --pdf-dir")
        return search_pdfs(args.pdf_dir, args.search, max_hits=args.max_hits)

    if not args.ledger:
        parser.error("Provide --ledger <path> (or --search <query> with --pdf-dir)")

    if not args.ledger.exists():
        print(f"Ledger not found: {args.ledger}", file=sys.stderr)
        return 1

    pdf_dirs = args.pdf_dir or [args.ledger.parent]
    results, ok = verify_ledger(args.ledger, pdf_dirs, update=args.update)

    matched = sum(1 for r in results if r.status == "MATCH")
    remote = sum(1 for r in results if r.status == "REMOTE")
    missing = sum(1 for r in results if r.status == "MISSING PDF")
    not_found = sum(1 for r in results if r.status == "NOT FOUND")

    for r in results:
        loc = format_pages(r.pages) if r.pages else r.detail
        suffix = f" ({loc})" if loc else ""
        preview = (r.quote[:77] + "...") if len(r.quote) > 80 else r.quote
        print(f"[{r.status}]{suffix} {r.claim_id} | {r.pdf_name} | {preview}")

    print(
        f"\nSummary: {len(results)} quote(s) checked — "
        f"{matched} MATCH, {remote} REMOTE, {not_found} NOT FOUND, {missing} MISSING PDF."
    )
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
