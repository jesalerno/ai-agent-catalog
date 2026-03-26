---
name: std-coding-requirements-integrity
version: 1.0.0
status: draft
---

# Requirements Integrity

Enforceable rules governing the requirements register, bidirectional
traceability, and the relationship between requirements and their implementing
stories. These constraints apply whenever an agent maintains a requirements
register or produces a planning specification.

## Requirements

### Register Completeness

- The `requirements_register` array MUST NOT be empty in a delivered
  specification.
- Every requirement, constraint, and assumption from the source document
  MUST be extracted and assigned a unique `REQ-NNN` identifier before
  decomposition begins.
- Every registered requirement MUST preserve the source text verbatim in
  its `source_text` field.

### Forward Traceability (REQ → Story)

- Every `REQ-NNN` in the register MUST have at least one story identifier
  in its `implemented_by` field.
- A requirement with an empty `implemented_by` field MUST be flagged as an
  `open_question` with `blocking: true`.

### Backward Traceability (Story → REQ)

- Every story MUST reference at least one `REQ-NNN` identifier in its
  `source_refs` field.
- Every identifier in a story's `source_refs` MUST exist in the
  `requirements_register`. An unknown identifier MUST be treated as an
  error and corrected before output.

### Epic–Story Links

- Every story MUST reference the epic it belongs to in its `epic_ref` field.
- Every epic's `story_ids` array MUST include all stories that reference it.

### Story–Task Links

- Every task MUST reference the story it belongs to in its `story_ref` field.
- Every story's `task_ids` array MUST include all tasks that reference it.

### NFR Traceability

- Non-functional requirements stated in the source document MUST be registered
  in `requirements_register` with `type: non_functional` AND recorded in the
  `nfrs` array.
- The `requirements_register` entry for a source-document NFR MUST reference
  the corresponding `NFR-NNN` identifier in its `implemented_by` field.
- Every NFR MUST list the story identifiers constrained by it in its
  `implemented_by` field.
- The corresponding stories MUST reference the NFR in their `nfr_refs` field.
  Both directions MUST be populated.

### Traceability Matrix

- The specification MUST include a `traceability_matrix` object summarizing
  requirement-to-story and story-to-requirement mappings.
- The `traceability_matrix` MUST agree with the `source_refs` and
  `implemented_by` fields throughout the document.
- The `coverage_gaps` array MUST be empty in a complete specification.

### Traceability on Change

- If a requirement is modified after the initial decomposition, a change
  impact analysis MUST be performed before updating the JSON.
- A story MUST NOT be updated without updating the corresponding
  `requirements_register` entry and its `implemented_by` field.
- Adding a new story MUST be accompanied by either a new `REQ-NNN` entry
  or an explicit statement that the story implements an existing requirement.
- Every change to a `requirements_register` entry MUST append a record to
  that entry's `change_history` array stating what changed, why, and when.

## Related assets

- `skills/behavioral/traceability-validation.md` — the procedural skill
  that verifies compliance with these rules.
- `skills/behavioral/requirements-decomposition.md` — the skill that
  produces the specification governed by these rules.
- `standards/coding/requirements-quality.md` — quality criteria for
  individual requirements.
- `standards/coding/change-management.md` — broader change management
  rules that apply to the specification as a whole.
