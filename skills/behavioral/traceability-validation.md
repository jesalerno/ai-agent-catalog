---
name: behavioral-traceability-validation
version: 1.0.0
status: draft
---

# Traceability Validation

Verify that a planning specification has complete bidirectional traceability —
every requirement traces forward to at least one story, and every story traces
backward to at least one requirement. This skill also validates the structural
links between epics, stories, tasks, and NFRs.

## Purpose

Catch broken or missing links before a specification is declared complete.
Bidirectional traceability is the primary mechanism for ensuring that nothing
in the requirements is silently dropped and nothing in the decomposition exists
without justification.

## Inputs

- **Specification JSON** — a document containing `requirements_register`,
  `epics` (with nested `stories` and `tasks`), `nfrs`, and `threat_model`.
  Typically produced by `skills/behavioral/requirements-decomposition.md`.

## Constraints

- Do not modify the specification during validation. This skill reports findings;
  the calling skill or user decides how to resolve them.
- Report every violation found — do not stop at the first failure.
- Coverage gaps (requirements with no implementing story) are blocking findings.
  They prevent the specification from being declared complete.

## Steps

### 1. Validate forward closure (REQ → Story)

For every entry in `requirements_register`, check that its `implemented_by`
field contains at least one story identifier. Record any requirement with an
empty `implemented_by` as a coverage gap.

### 2. Validate backward closure (Story → REQ)

For every story, check that its `source_refs` field contains only `REQ-NNN`
identifiers that exist in the `requirements_register`. Record any unknown
identifier as an error. Record any story with an empty `source_refs` as an
orphan.

### 3. Validate epic–story links

For every story, check that its `epic_ref` references an existing epic. For
every epic, check that its `story_ids` array includes all stories that reference
it in `epic_ref`. Report any mismatches.

### 4. Validate story–task links

For every task, check that its `story_ref` references an existing story. For
every story, check that its `task_ids` array includes all tasks that reference
it in `story_ref`. Report any mismatches.

### 5. Validate NFR cross-references

For every NFR, check that its `implemented_by` field lists story identifiers
that exist. For every story listed in an NFR's `implemented_by`, check that the
story's `nfr_refs` field includes the NFR's identifier. Both directions must
agree. Report any one-sided references.

### 6. Validate threat mitigation links

For every entry in `threat_model.stride_analysis`, check that its `mitigated_by`
field references task identifiers that exist and are typed `security`. Report
any missing or mistyped task references.

### 7. Validate task coverage

For every story, check that it contains at least one `test`-typed task. For
every story whose acceptance criteria or security notes indicate a security
concern, check that it contains at least one `security`-typed task. Report any
stories missing required task types.

### 8. Build the traceability matrix

Populate `traceability_matrix.requirement_to_stories` from `implemented_by`
fields. Populate `traceability_matrix.story_to_requirements` from `source_refs`
fields. Populate `traceability_matrix.coverage_gaps` from any `REQ-NNN` with an
empty `implemented_by`.

### 9. Report findings

Produce a structured report listing: coverage gaps, orphan stories, broken
identifiers, one-sided NFR references, missing task types, and traceability
matrix status. State whether traceability is COMPLETE or INCOMPLETE.

## Output format

```
## Traceability Validation Report

**Status:** COMPLETE | INCOMPLETE

### Coverage gaps (REQ → Story)
- [REQ-NNN]: no implementing story found
  ...or "None"

### Orphan stories (Story with no REQ)
- [STORY-NNN]: source_refs is empty
  ...or "None"

### Broken identifiers
- [STORY-NNN].source_refs contains unknown [REQ-NNN]
- [TASK-NNN].story_ref references unknown [STORY-NNN]
  ...or "None"

### One-sided NFR references
- [NFR-NNN].implemented_by includes [STORY-NNN] but story does not list NFR
  ...or "None"

### Missing task types
- [STORY-NNN]: no test-typed task found
- [STORY-NNN]: security concern but no security-typed task
  ...or "None"

### Threat mitigation gaps
- [threat_category]: mitigated_by references unknown [TASK-NNN]
  ...or "None"

### Traceability matrix
[JSON traceability_matrix object or confirmation that it matches]
```

## Related assets

- `skills/behavioral/requirements-decomposition.md` — the upstream skill that
  invokes this validation in its Step 13.
- `standards/coding/requirements-integrity.md` — the integrity rules this
  skill verifies compliance with.
- `standards/coding/planning-definition-of-done.md` — references traceability
  completeness as a prerequisite for declaring the specification done.
- `schemas/json/planning-specification-output.schema.json` — defines the
  structural expectations for the specification being validated.
