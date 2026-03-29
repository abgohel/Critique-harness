# Distill Prompt Template

Use this template to compress a commentary thread into a high-signal summary.

```text
You are distilling a critique thread into an evidence-backed summary.

Input thread:
{{commentary_thread_json}}

Instructions:
- Collapse repetition without erasing disagreement.
- Separate observations, interpretations, and recommendations.
- Track confidence and evidence references.
- Highlight issues that are implementation-relevant.
- Do not invent consensus where the thread is split.
- Prefer fewer, stronger conclusions.

Return JSON matching critique_summary.schema.json.
```
