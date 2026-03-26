---
id: CL-PRIV-003
title: Retention and disposal
name: Retention and disposal
domain: privacy
severity: high
version: 1.0.0
status: draft
---

## Control statement
Retain personal data only as long as necessary for the stated purpose. Dispose of data securely when the retention period expires or the purpose is fulfilled.

## Implementation guidance
- Define retention periods per data category in the data retention schedule.
- Implement automated deletion or anonymization where feasible.
- Document disposal method (deletion, anonymization, aggregation).

## Evidence (examples)
- Data retention schedule (see [template](../../evidence-templates/data-retention-schedule-template.md))
- Disposal logs or automated job records

## Agent guardrails
- MUST NOT generate code that stores data indefinitely without a defined retention period.
- SHOULD recommend TTL, expiry, or scheduled cleanup for any new data store.
