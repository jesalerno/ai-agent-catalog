---
id: CL-SEC-004
title: Logging and monitoring
name: Logging and monitoring
domain: security
severity: high
version: 1.0.0
status: draft
---

## Control statement
Log security-relevant events for detection and investigation. Do not log sensitive payloads (secrets, tokens, PII, full request/response bodies containing personal data).

## Implementation guidance
- Log authentication events, authorization failures, and configuration changes.
- Redact or mask sensitive fields before writing to logs.
- Retain logs per the organization's log retention policy.
- Forward logs to a centralized monitoring system.

## Evidence (examples)
- Log configuration showing redaction rules
- Monitoring dashboard or alert definitions
- Sample log entries demonstrating no sensitive data

## Agent guardrails
- MUST NOT generate logging code that captures secrets, tokens, or PII in clear text.
- SHOULD recommend structured logging with explicit field allow-lists.
