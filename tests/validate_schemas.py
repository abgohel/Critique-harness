#!/usr/bin/env python3
"""Minimal schema validation stub for scaffold integrity."""

from __future__ import annotations

import json
from pathlib import Path


def load_json(path: Path) -> dict:
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    schema_dir = root / "schemas"
    checked = []

    for name in ("commentary_thread.schema.json", "critique_summary.schema.json"):
        data = load_json(schema_dir / name)
        if data.get("type") != "object":
            raise SystemExit(f"{name}: expected top-level type=object")
        checked.append(name)

    print("validated:", ", ".join(checked))


if __name__ == "__main__":
    main()
