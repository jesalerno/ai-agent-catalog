---
name: std-coding-nfr-completeness
version: 1.0.0
status: draft
---

# NFR Completeness

Enforceable rules ensuring that non-functional requirements are systematically
captured in every planning specification. These constraints apply whenever an
agent produces a specification or evaluates requirements coverage.

## Requirements

### NFR Array Is Never Empty

- The `nfrs` array MUST NOT be empty.
- At minimum, the agent MUST generate availability, security, and
  maintainability NFRs for every specification.

### NFR Checklist Coverage

- The agent MUST evaluate the source document against every category in the
  NFR checklist below.
- For any category not addressed in the source document, the agent MUST
  generate a clarification question or record an open question.

### Measurable Acceptance Criteria

- Every captured NFR MUST have a measurable acceptance criterion (e.g.,
  "p99 response time < 500 ms under 1,000 concurrent users").
- Vague criteria such as "the system must be fast" or "the system must be
  reliable" MUST NOT be accepted. The agent MUST refine or flag them.

### NFR Placement

- NFRs MUST be captured as named items in the JSON `nfrs` array at the
  specification root, not buried inside individual stories.
- Every story constrained by an NFR MUST reference the NFR by its `id` in
  the story's `nfr_refs` field.

### Source-Document NFR Registration

- Non-functional requirements stated in the source document MUST be
  registered in `requirements_register` with `type: non_functional` AND
  recorded in the `nfrs` array.
- The `requirements_register` entry MUST reference the corresponding
  `NFR-NNN` identifier in its `implemented_by` field.

## NFR Checklist

The following categories define the minimum scan surface. The agent MUST check
each one against the source document.

| Category | Key questions to assess |
|---|---|
| **Performance** | Response time targets, throughput (requests/sec), batch job SLAs |
| **Scalability** | Horizontal vs. vertical scaling strategy, data volume growth, user growth |
| **Availability** | Uptime SLA (e.g., 99.9%), planned maintenance, geographic redundancy |
| **Reliability** | Error rate tolerance, retry/backoff strategy, idempotency requirements |
| **Safety (Functional)** | Does system failure cause physical injury, death, or environmental damage? Safety integrity level (ASIL per ISO 26262, SIL per IEC 61508, DAL per DO-178C)? Fail-safe vs. fail-operational behavior? IV&V required? Named safety standards (AUTOSAR, MISRA, DO-178C) mandated? |
| **Timing / Real-time** | Hard vs. soft real-time deadlines? WCET bounds? End-to-end latency budget? Periodic task cycle times? Scheduling constraints? |
| **Security** | Authentication, authorization, encryption, audit, compliance (see `security-first-posture.md`) |
| **Compliance** | Regulatory framework (GDPR, HIPAA, PCI-DSS, SOC 2, ISO 27001, ISO 9001, etc.), data residency, named coding standards (MISRA, CERT-C, AUTOSAR Coding Guidelines) |
| **Disaster Recovery** | RTO (max downtime), RPO (max data loss), backup frequency and retention |
| **Maintainability** | Code coverage minimums, documentation standards, dependency update cadence, named coding standards driving review and static analysis |
| **Observability** | Logging format, metrics, tracing, alerting thresholds |
| **Usability** | Accessibility standard (WCAG 2.1 AA), localization/i18n, browser/device support |
| **Portability** | Deployment target constraints, containerization, cloud-vendor independence |
| **Data Retention** | How long data must be kept, when and how it must be deleted (right to erasure) |

### Safety and Timing NFR Obligations

- If a Safety (Functional) or Timing/Real-time NFR is captured, the
  specification MUST include at least one task capturing the associated
  verification obligation (formal analysis, WCET measurement, or IV&V
  review).
- If a safety integrity level (ASIL, SIL, or DAL) has been identified, at
  least one NFR MUST capture the classification and its verification
  obligations.

## Related assets

- `skills/behavioral/requirements-clarification.md` — the skill that generates
  NFR-related questions (category 4) when gaps are found.
- `skills/behavioral/requirements-decomposition.md` — the skill that builds
  the `nfrs` array using this checklist in its Step 6.
- `standards/coding/security-first-posture.md` — the security-specific subset
  of NFR rules.
- `standards/coding/planning-definition-of-done.md` — references NFR coverage
  as a completion criterion.
