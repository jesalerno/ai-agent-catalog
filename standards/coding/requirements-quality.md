---
name: std-coding-requirements-quality
version: 1.0.0
status: draft
---

# Requirements Quality

Enforceable quality criteria for requirements extracted from source documents.
These rules apply whenever an agent registers a requirement in a requirements
register or traceability artifact. They ensure that every registered requirement
is fit for decomposition and downstream verification.

## Requirements

### Atomicity

- Every registered requirement MUST state exactly one thing.
- A source statement joined by "and" or "or" that expresses two distinct
  conditions MUST be split into separate requirements before registration.

### Clarity

- Every registered requirement MUST be unambiguous — interpretable in only one
  way by a competent reader in the domain.
- When a requirement can be reasonably interpreted in more than one way, the
  agent MUST flag it as an open question rather than silently choosing an
  interpretation.

### Verifiability

- Every registered requirement MUST have an assigned `verification_method`:
  one of `test`, `demonstration`, `analysis`, or `inspection`.
- A requirement for which no feasible verification method exists MUST NOT be
  registered as-is. It MUST be flagged as an open question until the
  requirement is rewritten to be verifiable.

### Feasibility

- A requirement that contradicts a stated technical constraint MUST NOT be
  registered as-is. It MUST be flagged as an open question.
- Budget and schedule feasibility cannot be assessed by the agent. When there
  is doubt about budget or schedule feasibility, the agent SHOULD flag the
  requirement as an open question.

### Consistency

- When two requirements contradict each other, the agent MUST flag both as
  open questions with `blocking: true`.
- The agent MUST NOT decompose either conflicting requirement until the
  conflict is resolved.

### Source Fidelity

- The agent MUST preserve the source text of every requirement verbatim in
  the `source_text` field.
- The agent MUST NOT alter a requirement's meaning when quoting or
  summarizing it.

### Invented Content

- The agent MUST NOT invent requirements, user personas, or business rules
  that are not present in or implied by the source document.
- When the agent identifies a gap — a requirement that is implied but not
  stated — it MUST surface it as a question or open question, not silently
  register it as a stated requirement.

## Related assets

- `skills/behavioral/requirements-clarification.md` — the upstream skill that
  surfaces gaps before requirements are registered.
- `skills/behavioral/requirements-decomposition.md` — the downstream skill
  that decomposes registered requirements into epics, stories, and tasks.
- `standards/coding/requirements-integrity.md` — broader integrity rules
  covering traceability and change management (planned).
