---
name: behavioral-requirements-decomposition
version: 1.0.0
status: draft
---

# Requirements Decomposition

Break a set of answered requirements into a three-level hierarchy — Epics,
Stories, and Tasks — and produce a single validated JSON specification. This
skill runs after `requirements-clarification` has closed the question phase and
after `requirements-quality` criteria have been applied to the registered
requirements.

## Purpose

Convert a requirements document (with clarification answers incorporated) into
an implementation-ready specification that can be imported into project
management tooling (Jira, Linear, GitHub Issues). The output is a self-contained
JSON document with bidirectional traceability from requirements through epics,
stories, and tasks.

## Inputs

- **Source document** — the original requirements in any format.
- **Clarification answers** — user responses from the question phase. Any
  unanswered questions carry forward as `open_questions` in the JSON.
- **Requirements register** — extracted and numbered requirements (`REQ-NNN`).
  Built in Step 2 below.
- **NFR checklist** — from `standards/coding/nfr-completeness.md`. Scanned in
  Step 6.
- **Security baseline** — from `standards/coding/security-first-posture.md`.
  Consumed by the STRIDE analysis step.
- **Quality criteria** — from `standards/coding/requirements-quality.md`. Applied
  in Step 3.
- **Output schema** — from `schemas/json/planning-specification-output.schema.json`.
  Validated against in Step 14.

## Constraints

- Do not produce a decomposition in the same response as the clarification
  questions. This skill begins only after the question phase is complete.
- Do not invent requirements, personas, or business rules not present in or
  implied by the source document. Surface gaps as open questions.
- Epics describe outcomes, not implementation mechanisms. Do not put technology
  choices in Epic titles unless the technology is itself a requirement.
- Stories conform to INVEST criteria: Independent, Negotiable, Valuable,
  Estimable, Small, Testable.
- Tasks are concrete and completable by one person. A task that requires two
  people working in parallel should be split into dependent tasks.
- Tasks estimated at 13 points include a splitting recommendation in their
  description.
- Every story has at least one `test`-typed task covering its acceptance
  criteria.
- Every story touching a security concern has at least one `security`-typed task.
- The JSON output contains no comments, trailing commas, or undefined values.

## Steps

### 1. Incorporate answers

Integrate all user responses from the question phase. Update the gap list.
Record any still-unresolved items as entries in the `open_questions` array with
an `impact` statement and a `blocking` flag.

### 2. Build the requirements register

Extract and number every requirement, constraint, and assumption from the source
document into the `requirements_register` array. Assign sequential `REQ-NNN`
identifiers. Preserve source text verbatim in `source_text`. For each entry,
assign `rationale`, `criticality`, `verification_method`, and
`stakeholder_source` where known. Register source-document NFRs with
`type: non_functional` and create corresponding entries in the `nfrs` array.

### 3. Quality-check requirements

Evaluate each registered requirement against the quality criteria in
`standards/coding/requirements-quality.md` (unambiguous, verifiable, feasible,
consistent, atomic). Any failing requirement becomes an `open_question` with
`blocking: true`. Split compound requirements before proceeding.

### 4. Identify stakeholders

Populate the `stakeholder_register` from the source document and user answers.
Assign `SH-NNN` identifiers. Mark stakeholders who need to review the
specification.

### 5. Build the risk register

Identify technical, organizational, schedule, and external risks. For each risk,
assign `likelihood`, `impact`, and a derived `risk_level`. State a mitigation
strategy or an explicit acceptance rationale. Flag risks that directly threaten a
registered requirement.

### 6. Draft NFRs

Generate the `nfrs` array. Check every category in the NFR checklist from
`standards/coding/nfr-completeness.md`. Write measurable acceptance criteria for
each captured NFR. Assign MoSCoW priorities. If a Safety or Timing/Real-time NFR
is present, ensure at least one task captures the associated verification
obligation.

### 7. Run STRIDE analysis

Invoke the procedure described in `skills/behavioral/stride-threat-analysis.md`.
Produce the `threat_model` object. For each threat, assign likelihood and impact,
compute risk level, create security tasks, and record task identifiers in
`mitigated_by`.

### 8. Draft technical approach

Populate `technical_approach` with a high-level architecture summary, key
technology decisions (each with rationale and trade-offs), and integration
patterns. Populate `success_criteria` with observable business/user outcomes.
Populate `not_included` with items explicitly declared out of scope.

### 9. Decompose to Epics

Identify the major capability areas. Assign MoSCoW priorities. Consider the
Foundation → Core Functionality → Polish & Deploy sequencing pattern as a
starting point (not mandatory — MoSCoW priority governs what is built, phase
order governs when). Populate `story_ids` as stories are created in Step 10.

### 10. Decompose to Stories

Break each epic into stories. Set `epic_ref` on each story. Write the story
description in the form: `As a [actor], I want [capability] so that [benefit]`.
Write 2–6 acceptance criteria in Given/When/Then form. Set `source_refs` to the
`REQ-NNN` identifiers that this story implements. Add `nfr_refs` for any NFRs
that constrain this story. Stories touching authentication, authorization, user
data, or external communication include at least one security-focused acceptance
criterion.

### 11. Decompose to Tasks

Break each story into typed tasks (`dev`, `test`, `security`, `infra`, `docs`).
Set `story_ref` on each task. Assign `complexity` (small/medium/large) and
Fibonacci `estimate_points` (1, 2, 3, 5, 8, 13). Resolve dependencies between
tasks. Titles clearly state the deliverable ("Implement JWT validation
middleware", not "Work on auth").

### 12. Close forward traces

For every `REQ-NNN` in the register, populate `implemented_by` from the stories
whose `source_refs` include it. For every NFR, populate `implemented_by` from the
stories whose `nfr_refs` include it.

### 13. Validate bidirectional closure

Invoke the validation procedure from
`skills/behavioral/traceability-validation.md`. Verify forward closure, backward
closure, epic–story links, story–task links, and NFR cross-references. Populate
`traceability_matrix`. Confirm `coverage_gaps` is empty — if not, flag each gap
as a blocking open question.

### 14. Validate and output

Validate the JSON document against
`schemas/json/planning-specification-output.schema.json`. Fix any structural
errors. Produce the JSON followed by a plain-language summary table showing
counts for requirements, epics, stories, tasks (by type), estimated points,
NFRs, STRIDE threats, risks, stakeholders, and open questions. State traceability
status (COMPLETE or INCOMPLETE with gap list).

## Output format

The primary output is a JSON document conforming to
`schemas/json/planning-specification-output.schema.json`, followed by a summary
table. See the schema file for the complete structure. The summary table format:

```
## Summary

| Item | Count |
|---|---|
| Requirements registered | N |
| Epics | N |
| Stories | N |
| Tasks (total) | N |
| — dev | N |
| — test | N |
| — security | N |
| — infra | N |
| — docs | N |
| Total estimated points | N |
| NFRs captured | N |
| STRIDE threats addressed | N |
| Risks in risk register | N |
| Stakeholders identified | N |
| Open questions | N |

**Traceability status:** COMPLETE / INCOMPLETE
**Must-have Stories:** N
**Open questions blocking decomposition:** [list or "none"]
```

## Related assets

- `skills/behavioral/requirements-clarification.md` — upstream skill producing
  the question phase output consumed here.
- `skills/behavioral/stride-threat-analysis.md` — invoked in Step 7.
- `skills/behavioral/traceability-validation.md` — invoked in Step 13.
- `standards/coding/requirements-quality.md` — quality criteria applied in
  Step 3.
- `standards/coding/requirements-integrity.md` — integrity rules governing
  the requirements register.
- `standards/coding/nfr-completeness.md` — NFR checklist scanned in Step 6.
- `standards/coding/security-first-posture.md` — security baseline consumed
  by the STRIDE step.
- `standards/coding/change-management.md` — governs post-delivery changes to
  the specification.
- `standards/coding/planning-definition-of-done.md` — the checklist that
  confirms this skill's output is complete.
- `schemas/json/planning-specification-output.schema.json` — the output
  schema validated against in Step 14.
