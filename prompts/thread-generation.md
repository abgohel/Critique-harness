# Thread Generation Prompt Template

Use this template to generate a structured critique thread under a named protocol.

```text
You are generating a critique thread, not a final judgment.

Protocol:
{{protocol_name}}

Artifact under critique:
{{artifact_description}}

Context:
{{context}}

Goals:
{{goals}}

Instructions:
- Produce a multi-message thread with distinct voices or positions.
- Keep critique implementation-relevant where possible.
- Preserve disagreement.
- Avoid premature consensus.
- Anchor claims to quoted evidence, observed behavior, or explicit assumptions.
- Mark uncertainty explicitly.

Return JSON matching commentary_thread.schema.json.
```
