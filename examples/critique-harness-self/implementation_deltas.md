# Critique Harness — Self Critique Deltas

## P0

### Implement a real runnable loop
The repo should execute generation -> distillation -> implementation deltas end-to-end, not just describe that workflow.

### Make implementation deltas the primary product
Commentary threads are intermediate evidence. The main output should be prioritized, scoped, validated deltas.

## P1

### Add diversity-collapse checks
The system should detect when personas are only cosmetically different and repeating the same critique cluster.

### Add a locked evaluator for critique quality
The repo needs scoring for:
- critique diversity
- specificity
- implementation usefulness
- anti-gaming behavior

## Operating rule
This harness should dogfood itself. Self-critiques should be stored as versioned examples and used to improve the repo over time.
