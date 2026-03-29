#!/usr/bin/env python3
"""Placeholder runner for commentary thread generation."""

from __future__ import annotations

import json
from pathlib import Path


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    template = root / "prompts" / "thread-generation.md"
    print(
        json.dumps(
            {
                "status": "placeholder",
                "runner": "generate_thread",
                "template": str(template),
                "next_step": "Load artifact input, select protocol, call an LLM, validate output against commentary_thread.schema.json."
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
