# Decomposition Map: Planning Agent → Catalog Assets

This document maps the content areas of a planning-agent skills profile to their
target locations in the catalog. It serves as a worked example of how to break a
monolithic agent-skills document into the catalog's directory structure.

## Mapping Rationale

The catalog separates content by *content type*, not by *topic*. A single source
document typically contains procedural how-to material (skills), enforceable
rules (standards), and structured output definitions (schemas) interleaved
together. The decomposition below teases these apart.

## Content-to-Asset Map

| Content area | Content type | Target path | Asset name | Status |
|---|---|---|---|---|
| Clarification Question Framework | Skill (procedure) | `skills/behavioral/requirements-clarification.md` | `behavioral-requirements-clarification` | **Done** |
| Decomposition Workflow | Skill (procedure) | `skills/behavioral/requirements-decomposition.md` | `behavioral-requirements-decomposition` | **Done** |
| STRIDE Threat Analysis | Skill (procedure) | `skills/behavioral/stride-threat-analysis.md` | `behavioral-stride-threat-analysis` | **Done** |
| Bidirectional Traceability Validation | Skill (procedure) | `skills/behavioral/traceability-validation.md` | `behavioral-traceability-validation` | **Done** |
| Requirements Integrity | Standard (rules) | `standards/coding/requirements-integrity.md` | `std-coding-requirements-integrity` | **Done** |
| Requirements Quality | Standard (rules) | `standards/coding/requirements-quality.md` | `std-coding-requirements-quality` | **Done** |
| Security-First Posture and Always-Present NFRs | Standard (rules) | `standards/coding/security-first-posture.md` | `std-coding-security-first-posture` | **Done** |
| NFR Completeness and Checklist | Standard (rules) | `standards/coding/nfr-completeness.md` | `std-coding-nfr-completeness` | **Done** |
| Change Management | Standard (rules) | `standards/coding/change-management.md` | `std-coding-change-management` | **Done** |
| Definition of Done | Standard (rules) | `standards/coding/planning-definition-of-done.md` | `std-coding-planning-definition-of-done` | **Done** |
| JSON Output Schema | Schema | `schemas/json/planning-specification-output.schema.json` | — | **Done** |
| Definitions | Glossary entries | `GLOSSARY.md` (append) | — | **Done** |

## Key Decisions

**Why the Clarification Question Framework becomes a skill, not a standard.** It
describes a *procedure*: read the source doc, identify gaps, generate questions,
present them. That is a step-by-step how-to — the defining characteristic of a
skill. The question categories (scope, security, NFRs, etc.) are the skill's
reference material, not enforceable rules.

**Why Requirements Quality becomes a standard, not a skill.** It defines quality
*criteria* that requirements must pass — unambiguous, verifiable, feasible,
consistent, atomic. These are MUST/MUST NOT constraints. They belong in
`standards/` with RFC 2119 language.

**Why STRIDE Threat Analysis becomes its own skill.** STRIDE analysis is a
self-contained, reusable procedure that could be invoked independently of the
planning workflow. Keeping it separate allows it to be composed into other
workflows (e.g., a secure design review).

**Why the JSON Output Schema becomes a schema, not a standard.** The JSON schema
is a machine-readable output definition — it validates structure, not behavior.
It belongs in `schemas/json/` where tooling can consume it.
