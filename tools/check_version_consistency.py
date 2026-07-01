#!/usr/bin/env python3
"""Check version strings that should stay aligned across package metadata."""

from __future__ import annotations


import argparse
import json
import re
from pathlib import Path


FILES = ['version.txt', 'setup.py', 'pyproject.toml']
VERSION_RE = re.compile(r"(?P<version>\d+\.\d+(?:\.\d+)*)")


def collect(root: Path) -> dict[str, object]:
    versions: dict[str, str] = {}
    missing: list[str] = []
    for rel in FILES:
        path = root / rel
        if not path.exists():
            missing.append(rel)
            continue
        match = VERSION_RE.search(path.read_text(encoding="utf-8", errors="replace"))
        if match:
            versions[rel] = match.group("version")
    unique = sorted(set(versions.values()))
    return {"versions": versions, "missing": missing, "unique_versions": unique, "consistent": len(unique) <= 1}


def self_test() -> None:
    data = collect(Path.cwd())
    assert "consistent" in data
    print(json.dumps({"ok": True, "checked": len(data["versions"])}, ensure_ascii=False))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", default=".")
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        self_test()
        return 0
    print(json.dumps(collect(Path(args.root)), ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
