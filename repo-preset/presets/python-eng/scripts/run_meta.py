from __future__ import annotations

import hashlib
import json
import subprocess
from collections.abc import Mapping, Sequence
from datetime import UTC, datetime
from pathlib import Path
from typing import Any


def _sha256_file(path: Path) -> str:
    if not path.is_file():
        msg = f"Input file not found for provenance hash: {path}"
        raise FileNotFoundError(msg)
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _git_state(repo_dir: Path) -> dict[str, Any]:
    sha_res = subprocess.run(
        ["git", "-C", str(repo_dir), "rev-parse", "HEAD"],
        capture_output=True,
        text=True,
        check=False,
    )
    if sha_res.returncode != 0:
        return {"commit": None, "dirty": None}
    status_res = subprocess.run(
        ["git", "-C", str(repo_dir), "status", "--porcelain"],
        capture_output=True,
        text=True,
        check=False,
    )
    dirty = bool(status_res.stdout.strip()) if status_res.returncode == 0 else None
    return {"commit": sha_res.stdout.strip(), "dirty": dirty}


def write_run_meta(
    output_path: Path,
    *,
    inputs: Sequence[Path] = (),
    parameters: Mapping[str, Any] | None = None,
    units: Mapping[str, str] | None = None,
    seed: int | None = None,
    summary: Mapping[str, Any] | None = None,
    repo_dir: Path | None = None,
) -> Path:
    base_dir = repo_dir if repo_dir is not None else Path.cwd()
    input_records = [{"path": str(path), "sha256": _sha256_file(path)} for path in inputs]
    payload: dict[str, Any] = {
        "timestamp_utc": datetime.now(UTC).isoformat(),
        "git": _git_state(base_dir),
        "inputs": input_records,
        "parameters": dict(parameters) if parameters is not None else {},
        "units": dict(units) if units is not None else {},
        "seed": seed,
        "summary": dict(summary) if summary is not None else {},
    }
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return output_path
