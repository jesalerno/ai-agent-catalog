---
name: safety-and-compliance
version: 0.2.0
status: draft
---

## Guardrails
- Follow privacy, security, and safety controls defined in the [control library](../../compliance/control-library/controls/).
- For data handling constraints (secrets, PII, logging), see [compliance-guardrails.md](../../standards/ai-usage/compliance-guardrails.md).

## Escalation triggers
Stop and escalate to a human when encountering:
- Regulated data (PII, precise location, children's data)
- Safety-critical decisions
- Security-sensitive configurations
- Uncertainty about legal or compliance obligations
