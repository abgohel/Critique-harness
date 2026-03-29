#!/usr/bin/env python3
"""Placeholder runner for implementation delta application."""

from __future__ import annotations

import json
from pathlib import Path


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    template = root / "prompts" / "implementation-delta.md"
    print(
        json.dumps(
            {
                "status": "placeholder",
                "runner": "apply_deltas",
                "template": str(template),
                "next_step": "Map approved deltas to issues, patches, or change plans with explicit validation criteria."
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
