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
    eval_dir = root / "evals"
    example_summaries = (
        root / "examples" / "arc-v2" / "critique_summary.json",
        root / "examples" / "critique-harness-self" / "critique_summary.json",
    )
    checked = []

    for name in (
        "commentary_thread.schema.json",
        "critique_summary.schema.json",
    ):
        data = load_json(schema_dir / name)
        if data.get("type") != "object":
            raise SystemExit(f"{name}: expected top-level type=object")
        checked.append(name)

    scorecard = load_json(eval_dir / "critique_harness_scorecard.schema.json")
    if scorecard.get("type") != "object":
        raise SystemExit("critique_harness_scorecard.schema.json: expected top-level type=object")
    checked.append("critique_harness_scorecard.schema.json")

    required_summary_keys = {
        "diversity_of_critique",
        "implementation_usefulness",
        "implementation_deltas",
    }
    required_delta_keys = {
        "regression_risk",
        "requires_human_review",
    }

    for path in example_summaries:
        data = load_json(path)
        missing = required_summary_keys.difference(data)
        if missing:
            raise SystemExit(f"{path.name}: missing keys {sorted(missing)}")
        for delta in data["implementation_deltas"]:
            missing_delta = required_delta_keys.difference(delta)
            if missing_delta:
                raise SystemExit(
                    f"{path.name}: delta {delta.get('delta_id', '<unknown>')} missing keys {sorted(missing_delta)}"
                )
        checked.append(str(path.relative_to(root)))

    print("validated:", ", ".join(checked))


if __name__ == "__main__":
    main()
