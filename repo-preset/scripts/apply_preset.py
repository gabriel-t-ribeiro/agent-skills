from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path

PRESETS_DIR = Path(__file__).resolve().parent.parent / "presets"


def merge_gitignore(src: Path, dst: Path) -> None:
    src_lines = [line.rstrip("\n") for line in src.read_text(encoding="utf-8").splitlines() if line.strip()]
    if not dst.exists():
        dst.write_text("\n".join(src_lines) + "\n", encoding="utf-8")
        print(f"Created {dst}")
        return
    existing = {line.strip() for line in dst.read_text(encoding="utf-8").splitlines() if line.strip()}
    missing = [line for line in src_lines if line not in existing]
    if missing:
        with dst.open("a", encoding="utf-8") as f:
            f.write("\n" + "\n".join(missing) + "\n")
        print(f"Updated {dst} (+{len(missing)} entries)")


def merge_pyproject(src: Path, dst: Path) -> None:
    if not dst.exists():
        shutil.copy2(src, dst)
        print(f"Created {dst}")
        return
    dst_text = dst.read_text(encoding="utf-8")
    src_text = src.read_text(encoding="utf-8")
    sections = ["[dependency-groups]", "[tool.pytest.ini_options]", "[tool.ruff]"]
    added: list[str] = []
    for header in sections:
        if header not in dst_text and header in src_text:
            start = src_text.index(header)
            next_idx = len(src_text)
            for other in sections:
                if other != header and other in src_text[start + len(header) :]:
                    cand = src_text.index(other, start + len(header))
                    next_idx = min(next_idx, cand)
            added.append(src_text[start:next_idx].strip())
    if added:
        with dst.open("a", encoding="utf-8") as f:
            f.write("\n\n" + "\n\n".join(added) + "\n")
        print(f"Updated {dst} (+{len(added)} sections)")


def copy_if_absent(src: Path, dst: Path) -> None:
    if dst.exists():
        print(f"Skipped {dst} (already exists)")
        return
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(src, dst)
    print(f"Created {dst}")


def apply_preset(target: Path, preset_name: str, mode: str, project_name: str | None) -> int:
    preset_dir = PRESETS_DIR / preset_name
    if not preset_dir.is_dir():
        sys.stderr.write(f"Unknown preset: {preset_name}\n")
        return 1

    target.mkdir(parents=True, exist_ok=True)
    if mode == "new":
        for item in preset_dir.rglob("*"):
            if item.is_file():
                rel = item.relative_to(preset_dir)
                dst = target / rel
                dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(item, dst)
        if project_name and (target / "pyproject.toml").exists():
            text = (target / "pyproject.toml").read_text(encoding="utf-8")
            (target / "pyproject.toml").write_text(
                text.replace('name = "python-project"', f'name = "{project_name}"', 1),
                encoding="utf-8",
            )
        print(f"Initialized {target} with preset '{preset_name}'")
        return 0

    merge_gitignore(preset_dir / ".gitignore", target / ".gitignore")
    merge_pyproject(preset_dir / "pyproject.toml", target / "pyproject.toml")
    for rel in [
        "AGENTS.md",
        ".pre-commit-config.yaml",
        ".github/workflows/ci.yml",
        "scripts/check_no_comments.py",
    ]:
        copy_if_absent(preset_dir / rel, target / rel)
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Apply a repo preset.")
    parser.add_argument("target", type=Path, help="Target repository directory")
    parser.add_argument("--preset", default="python-uv", help="Preset name")
    parser.add_argument("--mode", choices=["new", "adapt"], default="adapt")
    parser.add_argument("--name", default=None, help="Project name for new mode")
    args = parser.parse_args()
    return apply_preset(args.target.resolve(), args.preset, args.mode, args.name)


if __name__ == "__main__":
    raise SystemExit(main())
