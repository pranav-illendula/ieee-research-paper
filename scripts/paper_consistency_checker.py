#!/usr/bin/env python3
"""Detect candidate terminology, metric, and evidence inconsistencies."""

from __future__ import annotations

import argparse
import re
from pathlib import Path


def check(tex_files: list[Path], evidence_file: Path | None) -> list[str]:
    issues: list[str] = []
    metrics: dict[str, set[str]] = {}
    text_parts: list[str] = []
    for tex in tex_files:
        if not tex.is_file():
            issues.append(f"Missing paper file: {tex}")
            continue
        text = tex.read_text(encoding="utf-8")
        text_parts.append(text)
        for label, value in re.findall(r"(accuracy|precision|recall|f1-score|auc)\s*(?:=|of)?\s*([0-9]+(?:\.[0-9]+)?%)?", text, re.IGNORECASE):
            metrics.setdefault(label.lower(), set()).add(value.lower())
    for metric, values in metrics.items():
        if len(values) > 1:
            issues.append(f"Inconsistent {metric} values: {sorted(values)}")
    if evidence_file:
        if not evidence_file.is_file():
            issues.append(f"Missing evidence matrix: {evidence_file}")
        else:
            evidence = evidence_file.read_text(encoding="utf-8")
            for claim in re.findall(r"\|[^|]+\|[^|]+\|[^|]+\|[^|]+\|[^|]+\|\s*(MISSING|CONTRADICTORY)\s*\|", evidence, re.IGNORECASE):
                issues.append(f"Evidence matrix contains {claim.upper()} claim")
    return issues


def main() -> int:
    parser = argparse.ArgumentParser(description="Check paper consistency against evidence records")
    parser.add_argument("tex_files", nargs="+", type=Path)
    parser.add_argument("--evidence", type=Path)
    args = parser.parse_args()
    issues = check(args.tex_files, args.evidence)
    if issues:
        print("\n".join(f"WARNING: {item}" for item in issues))
        return 1
    print("Paper consistency check: PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
