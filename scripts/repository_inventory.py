#!/usr/bin/env python3
"""Inventory a project repository without executing project code."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

EXCLUDED = {".git", ".hg", ".svn", "__pycache__", ".pytest_cache", "node_modules", "venv", ".venv", "dist", "build"}


def inventory(root: Path) -> dict:
    root = root.resolve()
    files: list[dict[str, object]] = []
    extensions: dict[str, int] = {}
    if not root.is_dir():
        raise ValueError(f"Repository directory does not exist: {root}")

    for path in root.rglob("*"):
        if any(part in EXCLUDED for part in path.parts) or path.is_symlink():
            continue
        if path.is_file():
            suffix = path.suffix.lower() or "[none]"
            extensions[suffix] = extensions.get(suffix, 0) + 1
            files.append({"path": str(path.relative_to(root)).replace("\\", "/"), "size": path.stat().st_size})

    return {"root": str(root), "file_count": len(files), "extensions": dict(sorted(extensions.items())), "files": files}


def main() -> int:
    parser = argparse.ArgumentParser(description="Inventory files in a repository without executing project code")
    parser.add_argument("repository", help="Local repository directory")
    parser.add_argument("--output", help="Optional JSON output file")
    args = parser.parse_args()
    try:
        report = inventory(Path(args.repository))
    except (OSError, ValueError) as exc:
        parser.error(str(exc))

    text = json.dumps(report, indent=2)
    if args.output:
        Path(args.output).write_text(text + "\n", encoding="utf-8")
    else:
        print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
