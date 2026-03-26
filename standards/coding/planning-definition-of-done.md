---
name: std-coding-planning-definition-of-done
version: 1.0.0
status: draft
---

# Planning Definition of Done

Enforceable checklist that defines when a planning specification is complete.
A specification MUST NOT be declared done until every criterion below is met.
These rules apply to the output of `skills/behavioral/requirements-decomposition.md`.

## Requirements

### Question Phase Complete

- All clarification questions MUST have been presented and either answered
  by the user or recorded as `open_questions` in the JSON.
- No question marked `blocking: true` MAY remain unresolved without an
  explicit assumption recorded.

### Security Coverage

- The JSON `threat_model` object MUST be non-empty and MUST contain at least
  one threat per applicable STRIDE category.
- Every epic covering user identity, data storage, external APIs, or network
  communication MUST contain at least one story with at least one
  `security`-typed task.
- The `nfrs` array MUST contain at least one security NFR with a stated
  control objective.

### NFR Coverage

- All NFR categories from the checklist in `standards/coding/nfr-completeness.md`
  MUST have been addressed — either with a captured NFR or with an explicit
  note stating why the category does not apply.
- Every captured NFR MUST have a measurable acceptance criterion.

### Decomposition Completeness

- Every story MUST have at least one acceptance criterion and at least one
  task.
- No story MAY have a `wont_have` priority without an explanation in its
  `notes` field.
- The JSON MUST validate against
  `schemas/json/planning-specification-output.schema.json`.

### Traceability Complete

- The `requirements_register` MUST be non-empty and every entry MUST
  preserve the source text verbatim.
- **Forward closure:** every `REQ-NNN` in the register MUST have at least
  one story identifier in its `implemented_by` field.
- **Backward closure:** every story's `source_refs` field MUST contain only
  `REQ-NNN` identifiers that exist in the register.
- Every story's `epic_ref` MUST reference an existing epic.
- Every task's `story_ref` MUST reference an existing story.
- Every NFR's `implemented_by` field MUST match the `nfr_refs` fields of the
  referenced stories (both directions agree).
- Every security task's `threat_refs` field MUST be non-empty.
- The `traceability_matrix` object MUST be present and MUST agree with the
  `source_refs` and `implemented_by` fields throughout the document.

### Requirements Quality

- Every requirement in the register MUST have passed all quality criteria in
  `standards/coding/requirements-quality.md`.
- Every requirement MUST have an assigned `verification_method`.
- No two requirements in the register MAY be in unresolved conflict.

### Risk Coverage

- The `risk_register` MUST be present and non-empty.
- Every threat in the `threat_model` MUST have `likelihood`, `impact`, and
  `risk_level` ratings.
- Every risk in the `risk_register` MUST have a stated mitigation or an
  explicit acceptance rationale.
- If a safety integrity level (ASIL, SIL, or DAL) has been identified, at
  least one NFR MUST capture the classification and its verification
  obligations.

## Related assets

- `skills/behavioral/requirements-decomposition.md` — the skill whose
  output is evaluated against this checklist.
- `skills/behavioral/traceability-validation.md` — the skill that
  mechanically verifies the traceability criteria above.
- `standards/coding/requirements-quality.md` — the quality criteria
  referenced in the "Requirements Quality" section.
- `standards/coding/requirements-integrity.md` — the integrity rules
  referenced in the "Traceability Complete" section.
- `standards/coding/nfr-completeness.md` — the NFR checklist referenced
  in the "NFR Coverage" section.
- `standards/coding/security-first-posture.md` — the security rules
  referenced in the "Security Coverage" section.
