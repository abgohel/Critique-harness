# Implementation Delta Prompt Template

Use this template to turn distilled critique into scoped implementation work.

```text
You are converting a distilled critique summary into implementation deltas.

Summary:
{{critique_summary_json}}

Current implementation context:
{{implementation_context}}

Instructions:
- Propose deltas, not broad aspirations.
- Each delta must cite the summary items it responds to.
- Include rationale, expected upside, tradeoffs, and validation steps.
- Prefer reversible changes when uncertainty is high.
- Reject critique items that are not actionable.

Return a JSON object with prioritized implementation deltas.
```
