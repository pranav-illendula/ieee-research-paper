#!/usr/bin/env python3
"""Check required LaTeX files, bibliography references, and figure paths."""

from __future__ import annotations

import argparse
import re
import shutil
import subprocess
from pathlib import Path


def validate(main_tex: Path) -> list[str]:
    issues: list[str] = []
    if not main_tex.is_file():
        return [f"Missing main LaTeX file: {main_tex}"]
    text = main_tex.read_text(encoding="utf-8")
    root = main_tex.parent
    if not re.search(r"\\documentclass(?:\[[^]]*\])?\{IEEEtran\}", text):
        issues.append("Document does not reference the IEEEtran document class")
    for match in re.findall(r"\\input\{([^}]+)\}", text):
        if not (root / f"{match}.tex").is_file():
            issues.append(f"Missing input file: {match}.tex")
    for match in re.findall(r"\\(?:includegraphics)\[[^]]*\]\{([^}]+)\}|\\(?:includegraphics)\{([^}]+)\}", text):
        name = next(item for item in match if item)
        if not (root / name).is_file():
            issues.append(f"Missing figure: {name}")
    bib = re.findall(r"\\bibliography\{([^}]+)\}", text)
    if not bib:
        issues.append("Missing bibliography declaration")
    else:
        for name in bib[0].split(","):
            if not (root / f"{name.strip()}.bib").is_file():
                issues.append(f"Missing bibliography file: {name.strip()}.bib")
    return issues


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate a LaTeX manuscript structure")
    parser.add_argument("main_tex", type=Path)
    parser.add_argument("--compile", action="store_true", help="Compile with pdflatex if available")
    args = parser.parse_args()
    issues = validate(args.main_tex)
    if args.compile:
        if shutil.which("pdflatex"):
            result = subprocess.run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error", str(args.main_tex)], cwd=str(args.main_tex.parent))
            if result.returncode:
                issues.append("pdflatex compilation failed")
        else:
            issues.append("pdflatex is unavailable")
    if issues:
        print("\n".join(f"WARNING: {item}" for item in issues))
        return 1
    print("LaTeX validation: PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
