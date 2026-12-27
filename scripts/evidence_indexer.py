#!/usr/bin/env python3
"""Find candidate evidence files and locations. It never verifies claims."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

CANDIDATE_NAMES = ("model", "train", "eval", "dataset", "data", "api", "route", "controller", "architecture", "test", "result", "experiment")


def index_repository(root: Path) -> list[dict[str, object]]:
    root = root.resolve()
    findings: list[dict[str, object]] = []
    if not root.is_dir():
        raise ValueError(f"Repository directory does not exist: {root}")
    for path in root.rglob("*"):
        if not path.is_file() or any(part in {".git", "node_modules", ".venv", "venv", "__pycache__", "dist", "build"} for part in path.parts):
            continue
        name = path.name.lower()
        if any(token in name for token in CANDIDATE_NAMES):
            findings.append({"source_file": str(path.relative_to(root)).replace("\\", "/"), "candidate_type": "documentation_or_implementation", "verified": False})
    return findings


def main() -> int:
    parser = argparse.ArgumentParser(description="Index candidate evidence files without marking claims verified")
    parser.add_argument("repository", help="Local repository directory")
    parser.add_argument("--output", help="Optional JSON output file")
    args = parser.parse_args()
    try:
        findings = index_repository(Path(args.repository))
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    text = json.dumps(findings, indent=2)
    if args.output:
        Path(args.output).write_text(text + "\n", encoding="utf-8")
    else:
        print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
