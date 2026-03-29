# critique-harness

A scaffold for a structured critique/commentary protocol that is:

- protocol-first
- distillation-first
- implementation-delta-oriented

The repo separates critique generation from summary distillation and from implementation planning. The intended workflow is:

1. Generate a commentary thread using a named protocol.
2. Distill the thread into evidence-backed conclusions.
3. Convert conclusions into concrete implementation deltas.

## Layout

- `protocol/`: role and platform-specific critique instructions
- `prompts/`: reusable prompt templates for generation, distillation, and deltas
- `schemas/`: JSON schemas for machine-readable artifacts
- `examples/`: worked placeholders using the ARC v2 concept
- `runners/`: placeholder scripts for future automation
- `docs/`: philosophy and anti-gaming notes
- `tests/`: minimal validation stub

## Core Artifacts

- `commentary_thread.schema.json`
  Defines the structure of a multi-message critique thread.
- `critique_summary.schema.json`
  Defines a distilled summary with prioritized implementation deltas.

## Intended Flow

### 1. Thread generation

Create a thread that simulates distinct critique modes or communities without collapsing them into one blended opinion.

### 2. Distillation

Extract repeated observations, disagreements, confidence, and supporting evidence.

### 3. Implementation deltas

Map only high-leverage critique into scoped changes:

- what to change
- why
- expected upside
- tradeoffs
- validation plan

## Principles

- Preserve disagreement until the distillation stage.
- Reward evidence and specificity over tone.
- Prefer deltas over vague recommendations.
- Track uncertainty explicitly.
- Make gaming expensive and easy to detect.

## Quick Start

This repo is a scaffold. The runner scripts are placeholders.

Basic validation:

```bash
python3 tests/validate_schemas.py
```

## Next Steps

- replace prompt placeholders with production prompts
- implement schema-aware generation and distillation runners
- add real examples with ARC v2 inputs and outputs
- connect implementation deltas to issue generation or patch planning
