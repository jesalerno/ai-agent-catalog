---
name: std-coding-security-first-posture
version: 1.0.0
status: draft
---

# Security-First Posture

Enforceable rules ensuring that security requirements are present in every
planning specification, regardless of whether the source document mentions
security. These constraints apply whenever an agent produces a specification
that describes a system with users, data, or network exposure.

## Requirements

### Security Is Always Present

- Every specification MUST include security requirements.
- The agent MUST NOT defer security to a "later phase" or treat it as a
  separate epic unless the user explicitly requests a phased security
  approach. In that case, the deferred items and their risks MUST be
  documented explicitly.

### Security Questions Are Always Asked

- The clarification phase MUST include security questions for every
  specification.
- The sole exception is a system with no network exposure, no users, and
  no sensitive data. In that case, the agent MUST document that
  determination explicitly rather than omitting the questions silently.

### Always-Present Security NFRs

The following NFRs MUST appear in the `nfrs` array of every specification
unless the user has explicitly stated the NFR does not apply and provided a
reason.

| NFR | Minimum acceptance criterion |
|---|---|
| Authentication | All non-public endpoints require a verified identity before access is granted |
| Authorization | Every resource access is checked against the actor's permissions; no resource is accessible by default |
| Data in transit | All communication uses TLS 1.2 or higher |
| Data at rest | All sensitive or personal data is encrypted at rest using AES-256 or equivalent |
| Secret management | No secrets, credentials, or API keys appear in source code, logs, or error responses |
| Audit logging | All authentication events, authorization failures, and data mutations are logged with actor, timestamp, and resource identifier |
| Dependency hygiene | All third-party dependencies are scanned for known vulnerabilities before each release |
| Error handling | No stack traces, internal paths, or system details are exposed in responses to clients |

### Security Story Triggers

The agent MUST create a dedicated security-focused story (or add
`security`-typed tasks to an existing story) whenever any of the following
conditions are present in the requirements:

- User registration, login, logout, or password management
- Role or permission assignment
- Storage or transmission of PII, financial data, health data, or credentials
- File upload or download
- External API integration or webhook consumption
- Admin or privileged function
- Public-facing endpoint
- Scheduled job or background task with elevated privileges

### Security Task Coverage

- Every epic covering user identity, data storage, external APIs, or network
  communication MUST contain at least one story with at least one
  `security`-typed task.
- Every security story MUST contain at least one `security`-typed task.
- Security tasks MUST be typed `security` and MUST reference applicable STRIDE
  threat categories in their `threat_refs` field.

### STRIDE Threat Model

- The specification MUST include a non-empty `threat_model` object with at
  least one threat per applicable STRIDE category.
- The `nfrs` array MUST contain at least one security NFR with a stated
  control objective.

## Related assets

- `skills/behavioral/stride-threat-analysis.md` — the procedural skill
  that produces the STRIDE threat model required by these rules.
- `skills/behavioral/requirements-clarification.md` — the skill that
  asks the security questions required here (category 3).
- `standards/coding/nfr-completeness.md` — the broader NFR completeness
  standard that these security NFRs are a subset of.
- `standards/coding/planning-definition-of-done.md` — references security
  coverage as a prerequisite for declaring the specification done.
