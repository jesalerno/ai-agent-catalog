---
id: CL-PRIV-002
title: Data minimization and purpose limitation
name: Data minimization and purpose limitation
domain: privacy
severity: high
version: 1.0.0
status: draft
---

## Control statement
Collect and process only the personal data necessary for the stated purpose. Do not repurpose data without documented justification and, where required, consent.

## Implementation guidance
- Inventory data fields collected by each service or feature.
- Remove or anonymize fields that are not required for the stated purpose.
- Document the purpose for each data element in the ROPA (see CL-PRIV-001).

## Evidence (examples)
- Data field inventory with purpose justification
- ROPA entries showing minimization review

## Agent guardrails
- MUST NOT generate code that collects data beyond stated purpose.
- SHOULD flag fields that appear unnecessary and ask for justification.
