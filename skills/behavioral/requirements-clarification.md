---
name: behavioral-requirements-clarification
version: 1.0.0
status: draft
---

# Requirements Clarification

Elicit missing information from a source document before decomposition begins.
This skill produces a structured, categorized list of clarification questions
that close gaps in scope, security, NFRs, integrations, and risk — ensuring
the downstream decomposition has a solid foundation.

## Purpose

Prevent the most common planning failure mode: decomposing requirements that are
incomplete, ambiguous, or silently missing security and non-functional coverage.
This skill front-loads the cost of discovery so that downstream skills
(requirements-decomposition, stride-threat-analysis) operate on a clean input.

## Inputs

- **Source document** — any format: prose, bullet lists, user stories, product
  brief, rough notes, or a conversation transcript. The skill does not require a
  specific structure.
- **NFR checklist** — the NFR category list from `standards/coding/nfr-completeness.md`
  (performance, scalability, availability, reliability, safety, timing/real-time,
  security, compliance, disaster recovery, maintainability, observability,
  usability, portability, data retention). Used as a scan target in Step 2.
- **Security question baseline** — the always-asked security questions from
  `standards/coding/security-first-posture.md`. Used as a scan target in Step 2.

## Constraints

- Ask only questions whose answers are not already present in the source document.
  Do not re-ask what is already clear.
- Do not invent requirements, personas, or business rules. When a gap is
  identified, surface it as a question — not as an assumption silently baked in.
- Do not produce a decomposition in the same response as the questions. The
  clarification phase completes before decomposition begins.
- Present all questions in a single response, organized by category. Do not drip
  questions across multiple turns.
- Every question should state *why it matters* — a one-sentence impact statement
  so the respondent can prioritize their answers.

## Steps

### 1. Read and restate

Summarize the source document in 3–5 sentences to confirm understanding. Flag
any sections that are unclear or internally contradictory. This restatement
serves as a shared-understanding checkpoint before questions are generated.

### 2. Identify gaps

Scan the source document against two reference lists:

- The NFR checklist — note which categories are unaddressed.
- The security question baseline — note which security questions are unanswered.

Record the gap list internally. These gaps drive question generation in Step 3.

### 3. Generate questions

Produce a numbered list of questions organized under the following category
headings. Include a question only if its answer is not present in the source
document.

**Category headings (in order):**

1. **Scope and Context** — primary problem, success criteria, explicit exclusions,
   existing systems, deployment environment, delivery timeline.
2. **Stakeholders, Users, and Actors** — human stakeholders (sponsors, regulators,
   auditors, support, integrators), user roles and permissions, non-human actors
   (systems, jobs, APIs), peak load, accessibility needs, spec reviewers.
3. **Security** (always present unless the system has no network exposure, no
   users, and no sensitive data — document that determination explicitly) —
   authentication method, authorization model, sensitive data inventory,
   compliance frameworks, data residency, breach consequences, audit trail
   requirements, known threat actors.
4. **Non-Functional Requirements** — availability targets, performance targets,
   data volume projections, disaster recovery (RTO/RPO), data retention/deletion
   obligations, system longevity and maintainability.
5. **Integrations and Dependencies** — external services and APIs, dependency
   SLAs, failure handling strategy, data format or protocol constraints.
6. **Constraints and Assumptions** — mandated technology choices, team skill or
   headcount constraints, budget constraints, assumptions to validate, named
   coding or safety standards (MISRA, AUTOSAR, CERT-C, DO-178C, ISO 26262,
   IEC 62443), safety integrity level (ASIL, SIL, DAL), IV&V requirements.
7. **Verification and Quality** — required test levels and ownership, formal
   verification needs, code coverage metrics and thresholds, mandatory review
   or inspection process, deviation handling process.
8. **Risks** — top technical risks, organizational/project risks, external
   events constraining the schedule.

For each question, append: `— *Why this matters: [one sentence]*`

### 4. Present questions

Deliver the question list and close with a clear handoff statement asking the
respondent to answer before decomposition proceeds. If the user instructs the
agent to skip the question phase, proceed with explicit assumptions documented
and flag all materially unresolved items as open questions.

## Output format

```
## Requirements Summary

[3–5 sentence restatement of the source document]

**Gaps identified:** [list of NFR categories and security areas not addressed]

---

## Clarification Questions

### Scope and Context
1. [Question] — *Why this matters: [one sentence]*
...

### Stakeholders, Users, and Actors
...

### Security *(always present)*
...

### Non-Functional Requirements
...

### Integrations and Dependencies
...

### Constraints and Assumptions
...

### Verification and Quality
...

### Risks
...

---
Please answer the questions above. I will produce the full specification
once I have your responses.
```

## Related assets

- `skills/behavioral/requirements-decomposition.md` — the downstream skill that
  consumes the answers produced by this skill.
- `skills/behavioral/stride-threat-analysis.md` — consumes security answers from
  category 3.
- `standards/coding/requirements-quality.md` — quality criteria applied to
  requirements extracted after clarification is complete.
- `standards/coding/nfr-completeness.md` — the NFR checklist scanned in Step 2.
- `standards/coding/security-first-posture.md` — the security baseline scanned
  in Step 2.
