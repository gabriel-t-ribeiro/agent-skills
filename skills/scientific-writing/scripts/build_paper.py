#!/usr/bin/env python3
"""
LaTeX Build & Cleanup Automation Runner.
Compiles LaTeX documents with latexmk or pdflatex, checks for errors, and purges auxiliary files.
"""

import os
import sys
import argparse
import subprocess
import shutil

AUX_EXTENSIONS = [
    ".aux", ".log", ".synctex.gz", ".fdb_latexmk", ".fls",
    ".bbl", ".blg", ".out", ".toc", ".lof", ".lot", ".nav",
    ".snm", ".vrb", ".run.xml", "-blx.bib"
]

def clean_auxiliary(target_dir):
    cleaned = 0
    for root, _, files in os.walk(target_dir):
        for f in files:
            ext = os.path.splitext(f)[1]
            if ext in AUX_EXTENSIONS or f.endswith(".synctex.gz"):
                file_path = os.path.join(root, f)
                try:
                    os.remove(file_path)
                    cleaned += 1
                except OSError as e:
                    print(f"Warning: Could not remove {file_path}: {e}")
    print(f"Cleaned {cleaned} auxiliary files.")

def build_pdf(tex_file, clean_after=True):
    abs_tex = os.path.abspath(tex_file)
    if not os.path.exists(abs_tex):
        sys.stderr.write(f"Error: Target file {abs_tex} does not exist.\n")
        sys.exit(1)

    work_dir = os.path.dirname(abs_tex)
    base_name = os.path.basename(abs_tex)
    pdf_name = os.path.splitext(base_name)[0] + ".pdf"

    latexmk_bin = shutil.which("latexmk")
    if latexmk_bin:
        cmd = [latexmk_bin, "-pdf", "-interaction=nonstopmode", "-synctex=1", base_name]
    else:
        pdflatex_bin = shutil.which("pdflatex")
        if not pdflatex_bin:
            sys.stderr.write("Error: Neither 'latexmk' nor 'pdflatex' found on PATH.\n")
            sys.exit(1)
        cmd = [pdflatex_bin, "-interaction=nonstopmode", "-synctex=1", base_name]

    print(f"Running build in {work_dir}: {' '.join(cmd)}")
    proc = subprocess.run(cmd, cwd=work_dir, capture_output=True, text=True)

    if proc.returncode != 0:
        print("--- LaTeX Compilation Failed ---")
        lines = proc.stdout.splitlines()
        for idx, line in enumerate(lines):
            if line.startswith("!") or "Error" in line:
                start = max(0, idx - 2)
                end = min(len(lines), idx + 5)
                print("\n".join(lines[start:end]))
        sys.exit(proc.returncode)

    print(f"Build successful: {os.path.join(work_dir, pdf_name)}")

    if clean_after:
        clean_auxiliary(work_dir)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Build LaTeX document and clean clutter.")
    parser.add_argument("tex_file", help="Path to the primary .tex file")
    parser.add_argument("--clean-only", action="store_true", help="Only clean auxiliary files without compiling")
    parser.add_argument("--no-clean", action="store_true", help="Keep auxiliary files after compilation")
    args = parser.parse_args()

    if args.clean_only:
        clean_auxiliary(os.path.dirname(os.path.abspath(args.tex_file)))
    else:
        build_pdf(args.tex_file, clean_after=not args.no_clean)
