from __future__ import annotations

import io
import sys
import tokenize
from pathlib import Path

ALLOWED_PREFIXES = ("# noqa", "# type: ignore", "# pragma:")


def check_file(path: Path) -> list[tuple[int, str]]:
    violations: list[tuple[int, str]] = []
    source = path.read_text(encoding="utf-8")
    tokens = tokenize.generate_tokens(io.StringIO(source).readline)
    for tok_type, tok_str, start, _, _ in tokens:
        if tok_type == tokenize.COMMENT:
            stripped = tok_str.strip()
            if not stripped.startswith(ALLOWED_PREFIXES):
                violations.append((start[0], stripped))
    return violations


def main(argv: list[str]) -> int:
    targets = [Path(arg) for arg in argv[1:]] if len(argv) > 1 else sorted(Path().rglob("*.py"))
    failed = False
    for path in targets:
        if not path.is_file() or any(
            part in {".venv", ".git", "__pycache__"} for part in path.parts
        ):
            continue
        for line_no, comment in check_file(path):
            sys.stderr.write(f"{path}:{line_no}: disallowed comment: {comment}\n")
            failed = True
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
