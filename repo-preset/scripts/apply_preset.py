from __future__ import annotations

import argparse
import re
import shutil
import subprocess
import sys
import tomllib
from pathlib import Path

PRESETS_DIR = Path(__file__).resolve().parent.parent / "presets"
PRESET_PARENTS: dict[str, str] = {"python-eng": "python-uv"}
MARKER_START = "<!-- repo-preset:start -->"
MARKER_END = "<!-- repo-preset:end -->"


def _preset_chain(preset_name: str) -> list[str]:
    chain: list[str] = []
    current: str | None = preset_name
    seen: set[str] = set()
    while current is not None:
        if current in seen:
            msg = f"Cyclic preset inheritance detected: {current}"
            raise ValueError(msg)
        seen.add(current)
        chain.append(current)
        current = PRESET_PARENTS.get(current)
    chain.reverse()
    return chain


def _collect_preset_files(chain: list[str]) -> dict[str, Path]:
    files: dict[str, Path] = {}
    for name in chain:
        preset_dir = PRESETS_DIR / name
        if not preset_dir.is_dir():
            msg = f"Unknown preset: {name}"
            raise FileNotFoundError(msg)
        for item in sorted(preset_dir.rglob("*")):
            if item.is_file():
                files[item.relative_to(preset_dir).as_posix()] = item
    return files


def has_github_remote(target: Path) -> bool:
    if not (target / ".git").exists():
        return False
    res = subprocess.run(
        ["git", "-C", str(target), "remote", "-v"],
        capture_output=True,
        text=True,
        check=False,
    )
    return "github.com" in res.stdout.lower()


def merge_gitignore(src: Path, dst: Path, dry_run: bool) -> None:
    src_lines = [line.rstrip("\n") for line in src.read_text(encoding="utf-8").splitlines() if line.strip()]
    if not dst.exists():
        print(f"{'[DRY-RUN] Would create' if dry_run else 'Created'} {dst}")
        if not dry_run:
            dst.write_text("\n".join(src_lines) + "\n", encoding="utf-8")
        return
    existing = {line.strip() for line in dst.read_text(encoding="utf-8").splitlines() if line.strip()}
    missing = [line for line in src_lines if line not in existing]
    if missing:
        print(f"{'[DRY-RUN] Would update' if dry_run else 'Updated'} {dst} (+{len(missing)} entries)")
        if not dry_run:
            with dst.open("a", encoding="utf-8") as f:
                f.write("\n" + "\n".join(missing) + "\n")
    else:
        print(f"Unchanged {dst}")


def _extract_toml_section(src_text: str, header: str, all_headers: list[str]) -> str:
    start = src_text.index(header)
    next_idx = len(src_text)
    for other in all_headers:
        if other != header and other in src_text[start + len(header) :]:
            cand = src_text.index(other, start + len(header))
            next_idx = min(next_idx, cand)
    return src_text[start:next_idx].strip()


def merge_pyproject(src: Path, dst: Path, dry_run: bool) -> None:
    if not dst.exists():
        print(f"{'[DRY-RUN] Would create' if dry_run else 'Created'} {dst}")
        if not dry_run:
            shutil.copy2(src, dst)
        return

    dst_text = dst.read_text(encoding="utf-8")
    src_text = src.read_text(encoding="utf-8")
    parsed = tomllib.loads(dst_text)
    tool = parsed.get("tool", {})

    conflicts = [name for name in ("mypy", "pyright", "black", "isort") if name in tool]
    if conflicts:
        print(f"Warning: {dst} has existing tool configs that may conflict: {', '.join(conflicts)}")

    sections = ["[dependency-groups]", "[tool.pytest.ini_options]", "[tool.ruff]"]
    present = {
        "[dependency-groups]": "dependency-groups" in parsed,
        "[tool.pytest.ini_options]": "pytest" in tool and "ini_options" in tool.get("pytest", {}),
        "[tool.ruff]": "ruff" in tool,
    }
    added = [_extract_toml_section(src_text, h, sections) for h in sections if not present[h] and h in src_text]

    if "dependency-groups" in parsed:
        dev_deps = [d for d in parsed["dependency-groups"].get("dev", []) if isinstance(d, str)]
        names = {re.split(r"[^A-Za-z0-9._-]", d, maxsplit=1)[0].lower() for d in dev_deps}
        lacking = [name for name in ("ty", "pre-commit") if name not in names]
        if lacking:
            print(f"Warning: {dst} dev group lacks {', '.join(lacking)}; run: uv add --dev {' '.join(lacking)}")

    if added:
        print(f"{'[DRY-RUN] Would update' if dry_run else 'Updated'} {dst} (+{len(added)} sections)")
        if not dry_run:
            with dst.open("a", encoding="utf-8") as f:
                f.write("\n\n" + "\n\n".join(added) + "\n")
    else:
        print(f"Unchanged {dst}")


def merge_agent_instructions(src: Path, target: Path, dry_run: bool) -> None:
    if (target / "AGENTS.md").exists():
        dst = target / "AGENTS.md"
    elif (target / "CLAUDE.md").exists():
        dst = target / "CLAUDE.md"
    else:
        dst = target / "AGENTS.md"

    block = f"{MARKER_START}\n{src.read_text(encoding='utf-8').strip()}\n{MARKER_END}\n"
    if not dst.exists():
        print(f"{'[DRY-RUN] Would create' if dry_run else 'Created'} {dst}")
        if not dry_run:
            dst.write_text(block, encoding="utf-8")
        return

    existing = dst.read_text(encoding="utf-8")
    if MARKER_START in existing and MARKER_END in existing:
        updated = re.sub(
            rf"{re.escape(MARKER_START)}.*?{re.escape(MARKER_END)}\n?",
            block,
            existing,
            flags=re.DOTALL,
        )
        if updated != existing:
            print(f"{'[DRY-RUN] Would update' if dry_run else 'Updated'} managed block in {dst}")
            if not dry_run:
                dst.write_text(updated, encoding="utf-8")
        else:
            print(f"Unchanged {dst}")
        return

    print(f"{'[DRY-RUN] Would append' if dry_run else 'Appended'} managed block to {dst}")
    if not dry_run:
        sep = "\n\n" if existing.strip() else ""
        dst.write_text(existing.rstrip() + sep + block, encoding="utf-8")


def copy_if_absent(src: Path, dst: Path, dry_run: bool) -> None:
    if dst.exists():
        print(f"Skipped {dst} (already exists)")
        return
    print(f"{'[DRY-RUN] Would create' if dry_run else 'Created'} {dst}")
    if not dry_run:
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)


def scaffold_new_project(target: Path, project_name: str, dry_run: bool) -> None:
    pkg_name = project_name.replace("-", "_")
    files: dict[Path, str] = {
        target / "README.md": f"# {project_name}\n\nPython project managed with `uv`.\n",
        target / "src" / pkg_name / "__init__.py": "",
        target / "tests" / "test_smoke.py": "def test_smoke() -> None:\n    assert True\n",
    }
    for path, content in files.items():
        if path.exists():
            continue
        print(f"{'[DRY-RUN] Would create' if dry_run else 'Created'} {path}")
        if not dry_run:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8")


def apply_preset(
    target: Path,
    preset_name: str,
    mode: str,
    project_name: str | None,
    dry_run: bool,
    force: bool,
    ci_mode: str,
) -> int:
    try:
        chain = _preset_chain(preset_name)
        preset_files = _collect_preset_files(chain)
    except (FileNotFoundError, ValueError) as exc:
        sys.stderr.write(f"{exc}\n")
        return 1

    use_github_ci = ci_mode == "github" or (ci_mode == "auto" and (mode == "new" or has_github_remote(target)))

    if not dry_run:
        target.mkdir(parents=True, exist_ok=True)

    if mode == "new":
        for rel_str, item in sorted(preset_files.items()):
            if rel_str == ".github/workflows/ci.yml" and not use_github_ci:
                continue
            dst = target / rel_str
            if dst.exists() and dst.stat().st_size > 0 and not force:
                sys.stderr.write(f"Refusing to overwrite non-empty file {dst} (use --force to override)\n")
                return 1
            print(f"{'[DRY-RUN] Would create' if dry_run else 'Created'} {dst}")
            if not dry_run:
                dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(item, dst)

        effective_name = project_name or target.name
        if "pyproject.toml" in preset_files:
            if not dry_run and (target / "pyproject.toml").exists():
                text = (target / "pyproject.toml").read_text(encoding="utf-8")
                (target / "pyproject.toml").write_text(
                    text.replace('name = "python-project"', f'name = "{effective_name}"', 1),
                    encoding="utf-8",
                )
            scaffold_new_project(target, effective_name, dry_run)
        print(f"{'[DRY-RUN] Would initialize' if dry_run else 'Initialized'} {target} with preset '{preset_name}'")
        return 0

    if ".gitignore" in preset_files:
        merge_gitignore(preset_files[".gitignore"], target / ".gitignore", dry_run)
    if "pyproject.toml" in preset_files:
        merge_pyproject(preset_files["pyproject.toml"], target / "pyproject.toml", dry_run)
    if "AGENTS.md" in preset_files:
        merge_agent_instructions(preset_files["AGENTS.md"], target, dry_run)

    handled = {".gitignore", "pyproject.toml", "AGENTS.md", ".github/workflows/ci.yml"}
    rel_files = sorted(rel_str for rel_str in preset_files if rel_str not in handled)
    if use_github_ci and ".github/workflows/ci.yml" in preset_files:
        rel_files.append(".github/workflows/ci.yml")
    elif not use_github_ci:
        print("Skipped .github/workflows/ci.yml (no GitHub remote detected; pass --ci github to force)")

    for rel_str in rel_files:
        copy_if_absent(preset_files[rel_str], target / rel_str, dry_run)

    hooks = target / ".pre-commit-config.yaml"
    if hooks.exists() and "ty check" not in hooks.read_text(encoding="utf-8"):
        print(f"Warning: {hooks} has no ty check; add the pre-push ty hook from the preset")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Apply a repo preset.")
    parser.add_argument("target", type=Path, help="Target repository directory")
    parser.add_argument("--preset", default="python-uv", help="Preset name")
    parser.add_argument("--mode", choices=["new", "adapt"], default="adapt")
    parser.add_argument("--name", default=None, help="Project name for new mode")
    parser.add_argument("--dry-run", action="store_true", help="Preview changes without writing")
    parser.add_argument("--force", action="store_true", help="Allow overwriting non-empty files in new mode")
    parser.add_argument("--ci", choices=["auto", "github", "none"], default="auto", help="CI workflow generation")
    args = parser.parse_args()
    return apply_preset(args.target.resolve(), args.preset, args.mode, args.name, args.dry_run, args.force, args.ci)


if __name__ == "__main__":
    raise SystemExit(main())
