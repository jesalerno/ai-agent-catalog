---
name: behavioral-stride-threat-analysis
version: 1.0.0
status: draft
---

# STRIDE Threat Analysis

Produce a structured threat model for a described system using the STRIDE
framework (Spoofing, Tampering, Repudiation, Information Disclosure, Denial of
Service, Elevation of Privilege). The output is a `threat_model` object suitable
for embedding in a planning specification or used standalone in a secure design
review.

## Purpose

Ensure every specification or design review includes a systematic security
analysis. This skill translates a system description into concrete, context-
specific threats with likelihood/impact ratings and traceable mitigation tasks —
not generic boilerplate.

## Inputs

- **System description** — architecture summary, component list, data flows,
  user roles, and external integrations. This can come from a source document,
  a `technical_approach` block, or a conversation.
- **Security answers** — responses to the security questions from the
  clarification phase (authentication method, authorization model, sensitive data
  inventory, compliance frameworks, breach consequences, audit requirements).
- **Always-present security NFRs** — the baseline NFR table from
  `standards/coding/security-first-posture.md`.

## Constraints

- Describe each threat in the context of *this specific system*, not as a
  generic STRIDE definition. "An attacker could forge a JWT token to access
  another user's dashboard" is useful; "Spoofing is when someone pretends to be
  someone else" is not.
- A threat category is "not applicable" only when the system has no components
  susceptible to that threat class (e.g., a system with no user identity has no
  Spoofing surface). When a category does not apply, state that determination
  explicitly rather than omitting the category silently.
- Every applicable threat category produces at least one `security`-typed task
  that mitigates the threat. The task identifier is recorded in the threat's
  `mitigated_by` field.
- Likelihood and impact ratings use the three-level scale: `high`, `medium`,
  `low`. Risk level is derived from the combination (e.g., high likelihood +
  high impact = critical risk).

## Steps

### 1. Identify the attack surface

List the system's trust boundaries, entry points, data stores, and external
dependencies. Note which components handle authentication, authorization, user
data, file uploads, external APIs, or privileged operations.

### 2. Walk each STRIDE category

For each of the six categories, evaluate whether the system has components
susceptible to that threat class:

| Category | What to look for |
|---|---|
| **Spoofing** | User identity, API authentication, service-to-service trust |
| **Tampering** | User input, stored data, messages in transit, configuration |
| **Repudiation** | Actions that need audit trails, financial or legal transactions |
| **Information Disclosure** | PII/PHI/PCI data, error messages, logs, API responses |
| **Denial of Service** | Public endpoints, resource-intensive operations, shared infrastructure |
| **Elevation of Privilege** | Role boundaries, admin functions, multi-tenant isolation |

For each applicable category, write a specific threat description grounded in
this system's architecture and data flows.

### 3. Rate each threat

Assign `likelihood` (high/medium/low) and `impact` (high/medium/low). Derive
`risk_level` using this matrix:

| | High impact | Medium impact | Low impact |
|---|---|---|---|
| **High likelihood** | critical | high | medium |
| **Medium likelihood** | high | medium | low |
| **Low likelihood** | medium | low | low |

### 4. Create mitigation tasks

For each threat, create one or more `security`-typed tasks that address it.
Reference the typical mitigations below as a starting point, but tailor to the
system:

| Category | Typical mitigations |
|---|---|
| Spoofing | Multi-factor authentication, mutual TLS, signed tokens, certificate pinning |
| Tampering | Input validation, parameterized queries, checksums, signed payloads, HTTPS |
| Repudiation | Append-only audit logs, non-repudiation tokens, timestamp signing |
| Information Disclosure | Least-privilege access, field-level encryption, output sanitization, CORS policy |
| Denial of Service | Rate limiting, input size limits, circuit breakers, resource quotas |
| Elevation of Privilege | Principle of least privilege, role enforcement at every layer, privilege separation |

Record the task identifiers in the threat's `mitigated_by` field.

### 5. Assemble the threat model object

Produce a `threat_model` object containing a `stride_analysis` array. Each entry
includes: `threat_category`, `description`, `likelihood`, `impact`, `risk_level`,
and `mitigated_by`. Verify every applicable category is represented.

## Output format

```jsonc
{
  "threat_model": {
    "stride_analysis": [
      {
        "threat_category": "Spoofing",
        "description": "[specific threat in this system's context]",
        "likelihood": "high | medium | low",
        "impact": "high | medium | low",
        "risk_level": "critical | high | medium | low",
        "mitigated_by": ["TASK-xxx"]
      }
      // ... one entry per applicable STRIDE category
    ]
  }
}
```

When a category does not apply, include an entry with a description explaining
why (e.g., "Not applicable — system has no user identity or authentication
surface").

## Related assets

- `skills/behavioral/requirements-decomposition.md` — invokes this skill in
  its Step 7.
- `standards/coding/security-first-posture.md` — the always-present security
  NFRs that provide the baseline for this analysis.
- `schemas/json/planning-specification-output.schema.json` — defines the
  `threat_model` object structure.
- `examples/workflows/secure-design-review-flow.md` — a workflow that uses
  this skill outside the planning context.
