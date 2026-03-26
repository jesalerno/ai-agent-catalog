---
name: workflow-oss-compliance
version: 1.0.0
status: draft
---

# OSS Compliance Workflow — OpenChain (ISO/IEC 5230:2020)

A step-by-step procedure for ensuring actions involving open-source software
conform to ISO/IEC 5230:2020 (OpenChain Specification). Each step is grounded
in a specific section of that standard.

## Purpose

Guide an agent through an auditable open-source compliance review before
performing any action that touches open-source software — including component
selection, distribution, contribution, or conformance claims.

## Scope

This workflow applies to any action within the organization's declared
OpenChain program scope (see Step 4). It does not replace legal review where
legal expertise is required.

## Halt-and-Escalate Rule

If any required documentation, process, or condition described in the steps
below is missing, ambiguous, or out-of-scope, stop immediately and escalate
to the assigned compliance owner. Do not interpret, infer, or act in the
absence of documented guidance.

---

## Steps

### Step 1 — Establish and Follow an Open Source Policy

*ISO/IEC 5230:2020 §3.1.1*

Before performing any action involving open-source software:

1. Verify that a documented open-source policy exists and is accessible.
2. Confirm the policy has been formally communicated internally — reference
   only rules explicitly defined in that policy.
3. If the required policy is missing or unclear, halt and escalate. Do not
   proceed.

---

### Step 2 — Validate Roles, Responsibilities, and Competence Requirements

*ISO/IEC 5230:2020 §3.1.2*

1. Confirm that all tasks to be performed map to defined organizational roles
   and responsibilities.
2. Verify that competence criteria (training records, documentation
   requirements, experience requirements) exist for those roles.
3. Do not perform actions related to open-source licensing unless the
   performing party has been declared competent per the organization's
   documented criteria. If competence is undocumented, halt and escalate.

---

### Step 3 — Confirm Awareness Requirements

*ISO/IEC 5230:2020 §3.1.3*

Before executing any compliance-related action, confirm awareness of all four
items:

1. The open-source policy.
2. The organization's open-source objectives.
3. The agent's own compliance responsibilities.
4. The consequences of non-compliance.

Do not take actions that contradict the policy, objectives, or assigned
responsibilities.

---

### Step 4 — Verify Program Scope Applicability

*ISO/IEC 5230:2020 §3.1.4*

1. Determine the organization's declared program scope (product line, business
   unit, or whole organization).
2. Confirm the action falls within that declared scope.
3. If the action falls outside the documented scope, do not proceed.

---

### Step 5 — Check License Obligation Review Processes

*ISO/IEC 5230:2020 §3.1.5*

For any open-source component referenced or used:

1. Confirm a documented procedure for reviewing and analyzing license
   requirements exists.
2. Apply only the obligations, restrictions, and rights documented in that
   procedure.
3. If no license analysis procedure exists for the component, halt and request
   appropriate review before proceeding.

---

### Step 6 — Ensure Proper Access and External Inquiry Handling

*ISO/IEC 5230:2020 §3.2.1*

1. Confirm the organization maintains a publicly visible means for receiving
   open-source compliance inquiries (e.g., a published contact address or
   portal).
2. When responding to or generating answers involving compliance matters:
   - Follow the organization's internal inquiry-response procedure.
   - Do not make statements outside the validated response scope.

---

### Step 7 — Confirm Resourcing and Legal Review Availability

*ISO/IEC 5230:2020 §3.2.2*

1. Verify that accountable roles are defined and staffed for the program.
2. Confirm that legal expertise is available for license interpretation
   questions.
3. If an action involves legal interpretation that goes beyond documented
   guidance, do not proceed — escalate to the appropriate legal resource.

---

### Step 8 — Enforce Bill of Materials Controls

*ISO/IEC 5230:2020 §3.3.1*

1. Confirm a documented BOM (Bill of Materials) process exists covering
   identification, tracking, review, approval, and archiving of open-source
   components.
2. Before referencing, approving, or distributing any software component,
   verify it is captured in the BOM following the documented procedure.
3. If a component is absent from the BOM or the BOM process is undocumented,
   halt and escalate.

---

### Step 9 — Apply Documented License Compliance Procedures

*ISO/IEC 5230:2020 §3.3.2*

1. Apply the organization's defined compliance procedures for each relevant
   use case, including:
   - Binary distribution of open-source components.
   - Distribution of modified open-source components.
   - Use of components with license incompatibilities.
   - Attribution and notice requirements.
2. If a use case is not covered by the documented procedures, do not
   interpret — escalate for formal procedure definition.

---

### Step 10 — Create and Validate Compliance Artifacts

*ISO/IEC 5230:2020 §3.4.1*

Before generating or distributing any software output:

1. Confirm that all required compliance artifacts can be produced following the
   documented procedure. Artifacts may include: license texts, copyright
   notices, source code offers, build scripts, and written offers.
2. Verify that a procedure for archiving these artifacts exists.
3. Do not claim compliance for a deliverable unless all required artifacts have
   been created and archived per the documented procedure.

---

### Step 11 — Follow Open-Source Contribution Policies (If Applicable)

*ISO/IEC 5230:2020 §3.5.1*

If open-source contributions are within scope for this action:

1. Confirm a documented contribution policy exists and is understood.
2. Follow the documented procedures governing how contributions are reviewed,
   approved, and submitted.
3. Verify that contribution-policy awareness requirements have been met.

If contributions are not within scope or no policy exists, do not take actions
that resemble contributions (e.g., posting patches, participating in public
upstream discussions on behalf of the organization).

---

### Step 12 — Ensure Conformance Assertions Are Valid

*ISO/IEC 5230:2020 §3.6.1, §3.6.2*

Before making or implying any OpenChain conformance claim:

1. Verify that a document affirming the program meets all ISO/IEC 5230:2020
   requirements exists.
2. Confirm the conformance validation is less than 18 months old. Conformance
   assertions based on validations older than 18 months are invalid.
3. Do not assert or imply conformance if either condition is unmet.

---

## Summary Rule

Only take actions that are explicitly allowed by documented policies,
procedures, roles, competence definitions, BOM processes, license-obligation
reviews, and artifact-creation requirements mandated under ISO/IEC 5230:2020.
If any required documentation or process is missing, ambiguous, or out of
scope, halt and escalate rather than act.

## Related assets

- `compliance/control-library/controls/CL-OSS-001-open-source-compliance.md`
  — associated control with evidence requirements
- `GLOSSARY.md` — see entries for SBOM, OSS
