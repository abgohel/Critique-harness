# critique-harness

A scaffold for a structured critique/commentary protocol that is:

- protocol-first
- distillation-first
- implementation-delta-oriented

The repo separates critique generation from summary distillation and from implementation planning. The primary artifact is the implementation delta set: a small, actionable list of changes backed by traced evidence. Commentary threads are secondary evidence, not the deliverable.

The intended workflow is:

1. Generate a commentary thread using a named protocol.
2. Distill the thread into evidence-backed conclusions.
3. Convert conclusions into concrete implementation deltas and decide what actually changes.

## Layout

- `protocol/`: role and platform-specific critique instructions
- `prompts/`: reusable prompt templates for generation, distillation, and deltas
- `schemas/`: JSON schemas for machine-readable artifacts
- `evals/`: scorecards for evaluating the critique harness itself
- `examples/`: worked placeholders using the ARC v2 concept
- `runners/`: placeholder scripts for future automation
- `docs/`: philosophy and anti-gaming notes
- `tests/`: minimal validation stub
- `KEEP.md`: canonical retained criticism set for the repo itself

## Core Artifacts

- `critique_summary.schema.json`
  Defines the main artifact: a distilled summary with prioritized implementation deltas and rollout metadata.
- `commentary_thread.schema.json`
  Defines the supporting evidence thread used to justify or challenge those deltas.
- `evals/critique_harness_scorecard.schema.json`
  Defines a stub evaluator for critique quality, diversity, and implementation usefulness.

## Intended Flow

### 1. Implementation deltas first

Map only high-leverage critique into scoped changes:

- what to change
- why
- expected upside
- tradeoffs
- validation plan
- regression risk
- whether human review is required

### 2. Distillation

Extract repeated observations, disagreements, confidence, critique diversity, and supporting evidence that justify the deltas.

### 3. Commentary as evidence

Create a thread that simulates distinct critique modes or communities without collapsing them into one blended opinion. The thread exists to support or challenge the deltas, not to replace them.

## Principles

- Preserve disagreement until the distillation stage.
- Reward evidence and specificity over tone.
- Prefer deltas over vague recommendations.
- Track uncertainty explicitly.
- Make gaming expensive and easy to detect.
- Fail closed when evidence is missing.
- Do not treat synthetic commentary as synthetic user proof.

Example fail-closed rule: if a thread does not contain evidence for a claimed user pain or consensus, the summary should mark the claim unsupported or omit it rather than invent synthetic evidence to complete the story.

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
