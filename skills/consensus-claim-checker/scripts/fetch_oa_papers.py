#!/usr/bin/env python3
"""Lightweight OpenAlex search & open-access PDF downloader (stdlib only).

Reads OPENALEX_API_KEY and optional USER_EMAIL from environment or ~/.env
without printing secret values. Intended as a zero-Consensus-quota fallback
for engineering literature discovery and automated OA PDF collection for
NotebookLM and evidence-ledger.
"""

from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import re
import ssl
import sys
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
from typing import Any

OPENALEX_API = "https://api.openalex.org"
OPENALEX_CONTENT = "https://content.openalex.org"
UNPAYWALL_API = "https://api.unpaywall.org/v2"
USER_AGENT = "consensus-claim-checker/1.0 (https://openalex.org)"

_LAST_ARXIV_REQ = 0.0


def _load_dotenv(path: Path | None = None) -> None:
    env_path = path or (Path.home() / ".env")
    if not env_path.is_file():
        return
    try:
        for raw in env_path.read_text(encoding="utf-8").splitlines():
            line = raw.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, val = line.split("=", 1)
            key = key.strip()
            val = val.strip().strip('"').strip("'")
            if key and key not in os.environ:
                os.environ[key] = val
    except OSError:
        return


def _openalex_params(extra: dict[str, Any] | None = None) -> dict[str, str]:
    params: dict[str, str] = {}
    if extra:
        for k, v in extra.items():
            if v is not None and v != "":
                params[k] = str(v)
    if api_key := os.environ.get("OPENALEX_API_KEY"):
        params["api_key"] = api_key
    if email := os.environ.get("USER_EMAIL"):
        params["mailto"] = email
    return params


def _ssl_context() -> ssl.SSLContext:
    try:
        import certifi  # type: ignore[import-not-found]

        return ssl.create_default_context(cafile=certifi.where())
    except ImportError:
        pass
    for cafile in ("/etc/ssl/cert.pem", "/etc/ssl/certs/ca-certificates.crt"):
        if Path(cafile).is_file():
            return ssl.create_default_context(cafile=cafile)
    return ssl.create_default_context()


def _http_get(
    url: str,
    timeout: int = 20,
    accept: str = "application/json",
) -> tuple[bytes, dict[str, str]]:
    req = urllib.request.Request(
        url,
        headers={"User-Agent": USER_AGENT, "Accept": accept},
    )
    with urllib.request.urlopen(req, timeout=timeout, context=_ssl_context()) as resp:
        headers = {k.lower(): v for k, v in resp.headers.items()}
        return resp.read(), headers


def _http_get_json(url: str, timeout: int = 20) -> tuple[dict[str, Any], dict[str, str]]:
    data, headers = _http_get(url, timeout=timeout, accept="application/json")
    return json.loads(data.decode("utf-8")), headers


def _reconstruct_abstract(inverted_index: dict[str, list[int]] | None) -> str:
    if not inverted_index:
        return ""
    words: dict[int, str] = {}
    for token, positions in inverted_index.items():
        for pos in positions:
            words[pos] = token
    return " ".join(words[i] for i in sorted(words))


def _slugify(text: str, max_len: int = 40) -> str:
    norm = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode("ascii")
    norm = re.sub(r"[^a-zA-Z0-9]+", "_", norm).strip("_").lower()
    if len(norm) <= max_len:
        return norm
    cut = norm[:max_len].rsplit("_", 1)[0]
    return cut or norm[:max_len]


def _make_filename(work: dict[str, Any], fallback_id: str, prefix: str = "") -> str:
    authorships = work.get("authorships") or []
    author = "paper"
    if authorships:
        display = (authorships[0].get("author") or {}).get("display_name") or ""
        parts = display.strip().split()
        if parts:
            author = _slugify(parts[-1], max_len=20) or "paper"
    year = str(work.get("publication_year") or "nd")
    title = _slugify(work.get("display_name") or fallback_id, max_len=36) or "work"
    base = f"{prefix}{author}_{year}_{title}"
    return f"{base}.pdf"


def _clean_doi(raw: str) -> str:
    doi = raw.strip()
    for p in ("https://doi.org/", "http://doi.org/", "https://dx.doi.org/", "doi:"):
        if doi.lower().startswith(p):
            doi = doi[len(p) :]
    return doi.strip()


def _extract_arxiv_id(raw: str, work: dict[str, Any] | None = None) -> str | None:
    candidate = raw.strip()
    if re.match(r"^(arxiv:)?\d{4}\.\d{4,5}(v\d+)?$", candidate, flags=re.IGNORECASE):
        return re.sub(r"^arxiv:", "", candidate, flags=re.IGNORECASE)
    if work:
        ids = work.get("ids") or {}
        for key in ("doi", "openalex"):
            val = str(ids.get(key) or "")
            m = re.search(r"arxiv[./](\d{4}\.\d{4,5}(?:v\d+)?)", val, flags=re.IGNORECASE)
            if m:
                return m.group(1)
        for loc in _all_locations(work):
            for field in ("landing_page_url", "pdf_url"):
                u = str(loc.get(field) or "")
                m = re.search(r"arxiv\.org/(?:abs|pdf)/(\d{4}\.\d{4,5}(?:v\d+)?)", u)
                if m:
                    return m.group(1)
    return None


def _all_locations(work: dict[str, Any]) -> list[dict[str, Any]]:
    locs: list[dict[str, Any]] = []
    if best := work.get("best_oa_location"):
        locs.append(best)
    for loc in work.get("locations") or []:
        if loc and loc not in locs:
            locs.append(loc)
    return locs


def _is_valid_pdf(data: bytes) -> bool:
    return len(data) > 1024 and data.lstrip()[:4] == b"%PDF"


def _save_pdf(data: bytes, target: Path) -> Path:
    target.parent.mkdir(parents=True, exist_ok=True)
    out = target
    stem = target.stem
    idx = 2
    while out.exists():
        out = target.with_name(f"{stem}_{idx}.pdf")
        idx += 1
    out.write_bytes(data)
    return out


def _try_fetch_pdf(url: str, timeout: int = 30) -> bytes | None:
    try:
        data, _ = _http_get(url, timeout=timeout, accept="application/pdf,*/*")
        if _is_valid_pdf(data):
            return data
    except (urllib.error.URLError, urllib.error.HTTPError, TimeoutError, OSError):
        return None
    return None


def _try_arxiv_pdf(arxiv_id: str) -> bytes | None:
    global _LAST_ARXIV_REQ
    elapsed = time.monotonic() - _LAST_ARXIV_REQ
    if elapsed < 3.0 and _LAST_ARXIV_REQ > 0:
        time.sleep(3.0 - elapsed)
    _LAST_ARXIV_REQ = time.monotonic()
    return _try_fetch_pdf(f"https://arxiv.org/pdf/{arxiv_id}.pdf", timeout=35)


def _try_unpaywall_urls(doi: str) -> list[tuple[str, str]]:
    email = os.environ.get("USER_EMAIL")
    if not email or not doi:
        return []
    url = f"{UNPAYWALL_API}/{urllib.parse.quote(doi, safe='')}?email={urllib.parse.quote(email)}"
    try:
        data, _ = _http_get_json(url, timeout=15)
    except (urllib.error.URLError, urllib.error.HTTPError, TimeoutError, json.JSONDecodeError):
        return []
    urls: list[tuple[str, str]] = []
    best = data.get("best_oa_location") or {}
    if best.get("url_for_pdf"):
        urls.append((best["url_for_pdf"], str(best.get("license") or "unknown")))
    for loc in data.get("oa_locations") or []:
        u = loc.get("url_for_pdf")
        if u and all(existing != u for existing, _ in urls):
            urls.append((u, str(loc.get("license") or "unknown")))
    return urls


def get_openalex_work(identifier: str) -> tuple[dict[str, Any] | None, dict[str, str]]:
    ident = identifier.strip()
    if re.match(r"^W\d+$", ident, flags=re.IGNORECASE):
        path = f"{OPENALEX_API}/works/{ident.upper()}"
    elif ident.lower().startswith("https://openalex.org/"):
        path = f"{OPENALEX_API}/works/{ident.rsplit('/', 1)[-1]}"
    else:
        doi = _clean_doi(ident)
        path = f"{OPENALEX_API}/works/https://doi.org/{urllib.parse.quote(doi, safe='/')}"
    qs = urllib.parse.urlencode(_openalex_params())
    url = f"{path}?{qs}" if qs else path
    try:
        return _http_get_json(url, timeout=20)
    except (urllib.error.URLError, urllib.error.HTTPError, TimeoutError, json.JSONDecodeError):
        return None, {}


def download_one(
    identifier: str,
    out_dir: Path,
    work: dict[str, Any] | None = None,
    prefix: str = "",
) -> dict[str, Any]:
    raw_doi = "" if re.match(r"^(W\d+|arxiv:|\d{4}\.\d{4,5})", identifier, re.I) else _clean_doi(identifier)
    if work is None and not re.match(r"^(arxiv:)?\d{4}\.\d{4,5}(v\d+)?$", identifier.strip(), re.I):
        work, _ = get_openalex_work(identifier)

    doi = raw_doi or _clean_doi(str((work or {}).get("doi") or ""))
    oa_id = str((work or {}).get("id") or "").rsplit("/", 1)[-1]
    title = (work or {}).get("display_name") or identifier
    filename = _make_filename(work or {}, doi or identifier, prefix=prefix)
    target = out_dir / filename

    attempts: list[str] = []

    arxiv_id = _extract_arxiv_id(identifier, work)
    if arxiv_id:
        attempts.append("arxiv")
        pdf = _try_arxiv_pdf(arxiv_id)
        if pdf:
            saved = _save_pdf(pdf, target)
            return {
                "id": doi or oa_id or identifier,
                "title": title,
                "status": "downloaded",
                "source": "arxiv",
                "license": "arXiv",
                "path": str(saved),
                "doi_url": f"https://doi.org/{doi}" if doi else "",
            }

    if oa_id and os.environ.get("OPENALEX_API_KEY"):
        attempts.append("openalex_content")
        qs = urllib.parse.urlencode({"api_key": os.environ["OPENALEX_API_KEY"]})
        pdf = _try_fetch_pdf(f"{OPENALEX_CONTENT}/works/{oa_id}.pdf?{qs}", timeout=35)
        if pdf:
            saved = _save_pdf(pdf, target)
            lic = ((work or {}).get("best_oa_location") or {}).get("license") or "unknown"
            return {
                "id": doi or oa_id,
                "title": title,
                "status": "downloaded",
                "source": "openalex_content",
                "license": str(lic),
                "path": str(saved),
                "doi_url": f"https://doi.org/{doi}" if doi else "",
            }

    if work:
        seen_urls: set[str] = set()
        for loc in _all_locations(work):
            pdf_url = loc.get("pdf_url")
            if not pdf_url or pdf_url in seen_urls:
                continue
            seen_urls.add(pdf_url)
            attempts.append(f"oa_location:{urllib.parse.urlparse(pdf_url).netloc}")
            pdf = _try_fetch_pdf(pdf_url, timeout=30)
            if pdf:
                saved = _save_pdf(pdf, target)
                return {
                    "id": doi or oa_id,
                    "title": title,
                    "status": "downloaded",
                    "source": "oa_location",
                    "license": str(loc.get("license") or "unknown"),
                    "path": str(saved),
                    "doi_url": f"https://doi.org/{doi}" if doi else "",
                }

    if doi:
        for pdf_url, lic in _try_unpaywall_urls(doi):
            attempts.append(f"unpaywall:{urllib.parse.urlparse(pdf_url).netloc}")
            pdf = _try_fetch_pdf(pdf_url, timeout=30)
            if pdf:
                saved = _save_pdf(pdf, target)
                return {
                    "id": doi,
                    "title": title,
                    "status": "downloaded",
                    "source": "unpaywall",
                    "license": lic,
                    "path": str(saved),
                    "doi_url": f"https://doi.org/{doi}",
                }

    is_oa = bool(((work or {}).get("open_access") or {}).get("is_oa"))
    return {
        "id": doi or oa_id or identifier,
        "title": title,
        "status": "oa_blocked" if is_oa else "not_oa",
        "source": None,
        "license": None,
        "path": None,
        "doi_url": f"https://doi.org/{doi}" if doi else str((work or {}).get("id") or ""),
        "attempts": attempts,
    }


def cmd_search(args: argparse.Namespace) -> int:
    filters: list[str] = []
    if args.year_min is not None:
        filters.append(f"from_publication_date:{args.year_min}-01-01")
    if args.year_max is not None:
        filters.append(f"to_publication_date:{args.year_max}-12-31")
    if args.oa_only:
        filters.append("is_oa:true")

    select = (
        "id,doi,display_name,publication_year,cited_by_count,"
        "authorships,primary_location,open_access,best_oa_location,locations,"
        "ids,abstract_inverted_index"
    )
    extra: dict[str, Any] = {
        "search": args.query,
        "per-page": max(1, min(args.limit, 100)),
        "select": select,
    }
    if filters:
        extra["filter"] = ",".join(filters)
    if args.sort and args.sort != "relevance":
        extra["sort"] = args.sort

    qs = urllib.parse.urlencode(_openalex_params(extra))
    url = f"{OPENALEX_API}/works?{qs}"
    try:
        payload, _ = _http_get_json(url, timeout=25)
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", errors="replace")[:400]
        print(f"OpenAlex HTTP {e.code}: {body}", file=sys.stderr)
        return 1
    except (urllib.error.URLError, TimeoutError) as e:
        print(f"OpenAlex request failed: {e}", file=sys.stderr)
        return 1

    results = payload.get("results") or []
    records: list[dict[str, Any]] = []
    out_dir = Path(args.download_dir).expanduser() if args.download_dir else None
    for work in results:
        doi = _clean_doi(str(work.get("doi") or ""))
        authors = [
            ((a.get("author") or {}).get("display_name") or "")
            for a in (work.get("authorships") or [])[:4]
        ]
        source_name = (
            ((work.get("primary_location") or {}).get("source") or {}).get("display_name")
            or ""
        )
        rec: dict[str, Any] = {
            "openalex_id": str(work.get("id") or "").rsplit("/", 1)[-1],
            "doi": doi,
            "doi_url": f"https://doi.org/{doi}" if doi else str(work.get("id") or ""),
            "title": work.get("display_name") or "",
            "year": work.get("publication_year"),
            "citations": work.get("cited_by_count"),
            "authors": [a for a in authors if a],
            "venue": source_name,
            "is_oa": bool((work.get("open_access") or {}).get("is_oa")),
            "abstract": _reconstruct_abstract(work.get("abstract_inverted_index")),
        }
        if out_dir is not None:
            ident = doi or rec["openalex_id"]
            rec["download"] = download_one(ident, out_dir, work=work, prefix=args.prefix)
        records.append(rec)

    if args.json:
        print(json.dumps({"count": len(records), "results": records}, indent=2, ensure_ascii=False))
        return 0

    print(f"OpenAlex results: {len(records)} (query: {args.query})")
    for i, r in enumerate(records, 1):
        oa_tag = "OA" if r["is_oa"] else "Closed"
        author_str = ", ".join(r["authors"][:2])
        if len(r["authors"]) > 2:
            author_str += " et al."
        print(f"\n[{i}] {r['title']} ({r['year']}) — {oa_tag} | {r['citations']} cites")
        print(f"    {author_str} | {r['venue']}")
        print(f"    {r['doi_url']}")
        if r.get("download"):
            dl = r["download"]
            if dl["status"] == "downloaded":
                print(f"    PDF: DOWNLOADED ({dl['source']}) -> {dl['path']}")
            else:
                print(f"    PDF: {dl['status'].upper()} (fetch via UA/b-on if needed)")
    return 0


def cmd_download(args: argparse.Namespace) -> int:
    identifiers: list[str] = []
    identifiers.extend(args.doi or [])
    identifiers.extend(args.id or [])
    if args.file:
        path = Path(args.file).expanduser()
        for line in path.read_text(encoding="utf-8").splitlines():
            clean = line.strip()
            if clean and not clean.startswith("#"):
                identifiers.append(clean)
    if not identifiers:
        print("No DOIs or IDs provided.", file=sys.stderr)
        return 2

    out_dir = Path(args.out_dir).expanduser()
    outcomes = [download_one(ident, out_dir, prefix=args.prefix) for ident in identifiers]

    if args.json:
        print(json.dumps(outcomes, indent=2, ensure_ascii=False))
        return 0

    downloaded = [o for o in outcomes if o["status"] == "downloaded"]
    missed = [o for o in outcomes if o["status"] != "downloaded"]

    print(f"Downloaded: {len(downloaded)}/{len(outcomes)} -> {out_dir}")
    for o in downloaded:
        print(f"  [OK] {o['source']} | {o['path']} ({o['license']})")
    if missed:
        print(f"\nNeeds manual university download ({len(missed)}):")
        for o in missed:
            print(f"  [{o['status'].upper()}] {o['title']} -> {o['doi_url'] or o['id']}")
    return 0


def cmd_quota(_args: argparse.Namespace) -> int:
    has_key = bool(os.environ.get("OPENALEX_API_KEY"))
    has_email = bool(os.environ.get("USER_EMAIL"))
    _, headers = get_openalex_work("W2741809807")
    print(f"OPENALEX_API_KEY: {'configured' if has_key else 'not set (shared $0.10/day IP pool)'}")
    print(f"USER_EMAIL (Unpaywall fallback): {'configured' if has_email else 'not set'}")
    for h in ("x-ratelimit-limit", "x-ratelimit-remaining", "x-ratelimit-reset"):
        if h in headers:
            print(f"{h}: {headers[h]}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Free OpenAlex search & open-access PDF downloader."
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_search = sub.add_parser("search", help="Search OpenAlex works (free).")
    p_search.add_argument("--query", required=True, help="Search query string.")
    p_search.add_argument("--limit", type=int, default=10, help="Results to return (1-100).")
    p_search.add_argument("--year-min", type=int, default=None, help="Minimum publication year.")
    p_search.add_argument("--year-max", type=int, default=None, help="Maximum publication year.")
    p_search.add_argument("--oa-only", action="store_true", help="Return only Open Access works.")
    p_search.add_argument(
        "--sort",
        choices=("relevance", "cited_by_count:desc", "publication_year:desc"),
        default="relevance",
        help="Sort order.",
    )
    p_search.add_argument("--download-dir", default=None, help="Optionally download OA PDFs here.")
    p_search.add_argument("--prefix", default="", help="Optional filename prefix for downloads.")
    p_search.add_argument("--json", action="store_true", help="Output JSON.")
    p_search.set_defaults(func=cmd_search)

    p_dl = sub.add_parser("download", help="Download OA PDFs for DOIs/OpenAlex/arXiv IDs.")
    p_dl.add_argument("--doi", action="append", help="DOI to download (repeatable).")
    p_dl.add_argument("--id", action="append", help="OpenAlex ID (W...) or arXiv ID (repeatable).")
    p_dl.add_argument("--file", help="Text file with one DOI/ID per line.")
    p_dl.add_argument("--out-dir", required=True, help="Directory to save downloaded PDFs.")
    p_dl.add_argument("--prefix", default="", help="Optional filename prefix.")
    p_dl.add_argument("--json", action="store_true", help="Output JSON.")
    p_dl.set_defaults(func=cmd_download)

    p_quota = sub.add_parser("quota", help="Check OpenAlex key status & rate-limit headers.")
    p_quota.set_defaults(func=cmd_quota)

    return parser


def main() -> int:
    _load_dotenv()
    args = build_parser().parse_args()
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
