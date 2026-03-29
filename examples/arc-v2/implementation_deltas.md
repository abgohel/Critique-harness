# ARC v2 — Implementation Deltas from Critique Harness

## Highest-value deltas

### P0 — Policy-first execution must be mandatory
Do not let route, output shape, or failure behavior remain implicit.
Every run should derive and persist a policy artifact before substantive execution.

### P0 — Locked evals must include held-out and production-derived cases
Synthetic benchmark cases alone are not enough.
Every locked harness should distinguish:
- curated benchmark tasks
- held-out adversarial cases
- production-failure clusters

### P1 — Optimize protocol bundles, not prompts in isolation
The mutable unit should include:
- system prompt
- route policy
- retrieval templates
- output schema
- refusal boundaries

### P1 — Change control is part of the product
The system should produce:
- versioned mutations
- score deltas
- rollback decisions
- changelog entries

## Key anti-gaming rule
Commentary outputs are pressure tests, not truth oracles.
They may inform implementation deltas, but they must not replace the locked evaluator.
