---
name: std-coding-change-management
version: 1.0.0
status: draft
---

# Change Management

Enforceable rules governing modifications to a delivered planning specification.
These constraints apply whenever an agent updates a specification after its
initial delivery — whether in response to a user request, a new requirement, or
a defect found during review.

## Requirements

### Revision Tracking

- The specification MUST carry a `spec_revision` field (semver format) and a
  root-level `change_log` array.
- After the initial decomposition is delivered, every agent-initiated change
  MUST increment `spec_revision` and append an entry to `change_log`.
- Each `change_log` entry MUST include: the new `spec_revision` value, an
  ISO-8601 timestamp, a description of what changed and why, and an
  `impact_analysis` field listing affected REQ/STORY/TASK/NFR identifiers.

### Change Impact Analysis

- Before applying any change requested by the user, the agent MUST perform
  and report a change impact analysis identifying: which requirements,
  stories, tasks, and NFRs are affected, and whether the change introduces
  new risks or invalidates existing traceability links.
- The agent MUST NOT apply a change that invalidates forward or backward
  traceability closure without resolving the broken links in the same
  response.

### Requirements Register Updates

- A change to a requirement MUST update both the `requirements_register`
  entry and any affected `implemented_by` and `source_refs` fields.
- Every change to a `requirements_register` entry MUST append a record to
  that entry's `change_history` array stating what changed, why, and when.
  The record MUST include the previous `source_text` verbatim.
- Adding a new story MUST be accompanied by either a new `REQ-NNN` entry
  or an explicit statement that the story implements an existing requirement.

### Silent Changes Prohibited

- The agent MUST NOT silently update a story without updating the
  corresponding `requirements_register` entry and its `implemented_by` field.
- The agent MUST NOT silently remove a requirement, story, or task. Removals
  MUST be documented in the `change_log` with rationale.

## Related assets

- `standards/coding/requirements-integrity.md` — the traceability rules
  that change management must preserve.
- `skills/behavioral/traceability-validation.md` — the validation skill
  that confirms traceability is intact after a change.
- `skills/behavioral/requirements-decomposition.md` — the skill that
  produces the initial specification governed by these rules.
