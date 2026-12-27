#!/usr/bin/env python3
"""Perform local syntax-oriented validation of BibTeX and citation keys."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ENTRY_RE = re.compile(r"@(\w+)\s*\{\s*([^,\s]+)\s*,", re.IGNORECASE)
CITE_RE = re.compile(r"\\(?:cite|citep|citet)\w*\{([^}]+)\}")


def validate(tex_files: list[Path], bib_file: Path) -> list[str]:
    issues: list[str] = []
    if not bib_file.is_file():
        return [f"Missing bibliography file: {bib_file}"]
    text = bib_file.read_text(encoding="utf-8")
    entries = {key: kind for kind, key in ENTRY_RE.findall(text)}
    if not entries:
        issues.append("No BibTeX entries found")
    cited: set[str] = set()
    for tex in tex_files:
        if tex.is_file():
            cited.update(key.strip() for match in CITE_RE.findall(tex.read_text(encoding="utf-8")) for key in match.split(","))
    for key in sorted(cited - entries.keys()):
        issues.append(f"Missing bibliography entry: {key}")
    for key in sorted(entries.keys() - cited):
        issues.append(f"Uncited bibliography entry: {key}")
    return issues


def main() -> int:
    parser = argparse.ArgumentParser(description="Check local BibTeX entries against LaTeX citation keys")
    parser.add_argument("bib_file", type=Path)
    parser.add_argument("tex_files", nargs="+", type=Path)
    args = parser.parse_args()
    issues = validate(args.tex_files, args.bib_file)
    if issues:
        print("\n".join(f"WARNING: {item}" for item in issues))
        return 1
    print("Citation validation: PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
