#!/usr/bin/env python3
"""Placeholder runner for critique summary distillation."""

from __future__ import annotations

import json
from pathlib import Path


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    template = root / "prompts" / "distill.md"
    print(
        json.dumps(
            {
                "status": "placeholder",
                "runner": "distill",
                "template": str(template),
                "next_step": "Load a commentary thread artifact, call an LLM, and validate output against critique_summary.schema.json."
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
