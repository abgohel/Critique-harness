# Anti-Gaming

Structured critique systems are easy to game if summaries reward style more than substance.

## Common Failure Modes

- repeated phrasing is mistaken for consensus
- repeated motifs across personas are mistaken for genuine diversity
- polished criticism outranks grounded criticism
- summaries erase disagreement to sound decisive
- critique is written to impress reviewers rather than improve implementation
- recommendations become too broad to test
- scorecards reward agreement with the rubric instead of improvement leverage
- synthetic commentary is presented as synthetic evidence for real user belief

## Guardrails

- require evidence references in the thread
- require confidence levels in summaries
- require critique-diversity judgments that distinguish repeated concerns from persona collapse
- require implementation-usefulness judgments tied to concrete deltas
- require source linkage from deltas back to findings
- prefer reversible deltas when confidence is low
- mark regression risk before elevating a delta
- require explicit `requires_human_review` flags for risky or irreversible deltas
- reject findings that have no implementation consequence
- fail closed when the evidence needed for a claim is absent

## Anti-Diversity-Collapse

- Do not reward superficial persona variation when the underlying criticism cluster is the same.
- Treat real disagreement as signal and cosmetic restatement as collapse.
- Penalize summaries that claim "broad consensus" when the evidence is a near-duplicate set of messages.

## Anti-Eval-Gaming

- Do not optimize the harness to satisfy its own scorecard with generic criticism.
- Prefer evaluators that ask whether critique changed the implementation in a useful way, not whether it sounded sharp.
- Keep commentary pressure tests separate from locked evaluator evidence. Synthetic threads may stress the design, but they do not count as proof of real user demand or real-world correctness.

## Review Questions

- does the summary preserve important disagreement?
- are the strongest conclusions actually supported?
- did the system preserve distinct critique types, or just produce stylistic duplicates?
- could a weaker system produce the same summary from rhetoric alone?
- are deltas traceable to evidence?
- would the same score still be possible with generic benchmark-friendly critique?
- what would falsify the current recommendation?
