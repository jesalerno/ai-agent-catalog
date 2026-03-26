# Glossary

Canonical definitions for terms used throughout the AI Agent Catalog. When writing or reviewing content, use these terms consistently. Synonyms listed under each entry are acceptable in casual prose but should not appear in file names, front matter, or headings.

---

## Catalog

The complete, versioned collection of AI agent assets maintained in this repository. The catalog is the top-level identity of this project.

**Use for:** Referring to the repository as a whole or the body of assets it contains.
**Synonyms to avoid in formal contexts:** repository, library, registry.
**Related:** A *library* is a subset of the catalog (e.g., the control library). A *manifest* is a machine-readable index of catalog contents (e.g., `catalog.yaml`).

---

## Instruction

Behavioral guidance telling an agent *what* to do and *how* to behave in a given context. Instructions define intent, defaults, and operating expectations — not step-by-step procedures.

**Directory:** `instructions/`
**Layers:** general → role-based → task-based → product
**Language:** Plain language (`prefer`, `avoid`, `default to`). Do not use RFC 2119 keywords (MUST/MUST NOT) in instructions; those belong in standards.
**Synonyms to avoid in formal contexts:** guidance, directive, rule.

---

## Skill

A reusable, step-by-step procedure for accomplishing a specific task. Skills define inputs, constraints, ordered steps, and expected output. They answer "how do I do this?"

**Directory:** `skills/`
**Subcategories:** `coding/`, `devops/`, `business/`, `behavioral/`
**Language:** Plain language with numbered steps and concrete examples.
**Synonyms to avoid in formal contexts:** recipe, how-to, procedure, pattern.
**Note:** Behavioral skills (formerly "patterns") are skills that define reusable agent behaviors such as tool-use strategy, chain-of-thought reasoning, or confirmation flows. They follow the same structure as other skills but focus on *how the agent thinks and acts* rather than how to accomplish a domain task.

---

## Standard

An enforceable constraint governing code, tools, platforms, or processes. Standards use RFC 2119 keywords (MUST, MUST NOT, SHOULD, MAY) to express mandatory and recommended requirements.

**Directory:** `standards/`
**Subcategories:** `coding/`, `platforms/`, `devops/`, `ai-usage/`, `observability/`
**Language:** RFC 2119 keywords only.
**Synonyms to avoid in formal contexts:** constraint, rule, requirement.
**Boundary:** Standards say *what*. Skills show *how*. A standard says "MUST use parameterized queries." A skill shows how to do that in Python.

---

## Guardrail

A practical boundary or constraint that governs AI agent behavior to prevent harm, ensure compliance, or enforce organizational policy. Guardrails are the operational expression of compliance requirements.

**Directories:** `standards/ai-usage/` (AI-specific guardrails), `compliance/control-library/controls/` (formal guardrails mapped to external frameworks)
**Relationship to controls:** A *control* is a guardrail that has been formalized, assigned an ID (e.g., `CL-SEC-002`), and mapped to one or more external compliance frameworks. All controls are guardrails; not all guardrails are controls.
**Synonyms to avoid in formal contexts:** safeguard, restriction.
**Note:** The `Agent guardrails` section within each control file is where compliance requirements are translated into actionable agent behavior.

---

## Control

A formal guardrail that is auditable, versioned, and mapped to external compliance frameworks (ISO 27001, GDPR, NIST CSF, etc.). Controls have a structured format: control statement, implementation guidance, evidence examples, and agent guardrails.

**Directory:** `compliance/control-library/controls/`
**ID scheme:** `CL-<DOMAIN>-<NNN>` (e.g., `CL-PRIV-002`, `CL-SEC-004`)
**Domains:** SEC (security), PRIV (privacy), OPS (operations), QUAL (quality), SAFE (safety), OSS (open source), LEGAL (legal/regulatory)
**Relationship:** Controls are a formal subset of guardrails. See *Guardrail* above.

---

## Bundle

A tool-specific or model-specific assembly that composes instructions, skills, standards, and guardrails into a single entry point for a particular AI tool (e.g., Claude, Copilot, Gemini).

**Directory:** `bundles/`
**Structure:** Each bundle declares which catalog assets to include (required, conditional, and optional).
**Synonyms to avoid in formal contexts:** assembly, configuration, package.

---

## Schema

A JSON Schema file that defines the required structure of an agent's output. Schemas enable automated validation of agent responses and enforce consistent output formats across teams.

**Directory:** `schemas/json/`
**Format:** JSON Schema draft 2020-12.
**Related:** *Types* (`schemas/types/`) are reusable type definitions shared across multiple schemas.

---

## Workflow

A multi-step process that chains together catalog assets (instructions, skills, guardrails, schemas) to accomplish a broader objective. Workflows define the order of operations, decision points, and handoffs.

**Directory:** `compliance/workflows/` (compliance workflows), `examples/workflows/` (example/demonstration workflows)
**Synonyms to avoid in formal contexts:** playbook, runbook.
**Note:** The term "playbook" was used in earlier versions of this catalog for compliance-focused workflows. The canonical term is now *workflow* for all step-by-step processes regardless of domain.

---

## Template

A non-canonical starter file that provides scaffolding for creating new catalog content. Templates are copied, customized, and moved into canonical directories. They are not used directly by agents.

**Directory:** `templates/`
**Naming convention:** `*.template.md`
**Required front matter:** `name`, `version`, `status`, `owner`, `target_models`
**Synonyms to avoid in formal contexts:** scaffold, boilerplate, starter.

---

## Mapping

A crosswalk document that links internal controls to clauses or requirements in an external compliance framework. Mappings show how the catalog's guardrails satisfy external obligations.

**Directory:** `compliance/control-library/mappings/`
**Example:** `iso-27001.md` maps internal CL-* controls to ISO 27001 Annex A clauses.

---

## Evidence Template

A fill-in-the-blank document used to collect and record audit evidence for a specific control or compliance requirement.

**Directory:** `compliance/evidence-templates/`
**Example:** `gdpr-ropa-template.md` provides the structure for recording processing activities.

---

## Manifest

A machine-readable index of all assets in the catalog, including metadata such as path, type, status, tags, and applicability. The manifest enables programmatic discovery and filtering (e.g., "show me all approved Python skills for the PayTV division").

**File:** `catalog.yaml` (planned; see EVALUATION.md F-04)
**Format:** YAML or JSON.
**Note:** The manifest is auto-generated from front matter by `tools/catalog/generate_catalog.py`.

---

## Division

One of the three major organizational units that share this catalog: Immersive Entertainment, PayTV, and Media Platform. Divisions may have division-wide defaults that apply to all their products and teams.

---

## Asset

A generic term for any individual item in the catalog: an instruction, skill, standard, guardrail, control, schema, bundle, workflow, template, mapping, or evidence template. Use "asset" when referring to catalog contents without specifying a particular type.

**Preferred usage:** "catalog asset" or simply the specific type name when known.

---

## Acceptance Criterion

A precise, testable condition that a Story must satisfy to be considered complete. Written in the form: _Given [context], when [action], then [observable outcome]_.

**Used in:** `skills/behavioral/requirements-decomposition.md`, `schemas/json/planning-specification-output.schema.json`

---

## Bidirectional Traceability

The property that every requirement can be traced forward to at least one Story (forward trace: REQ → Story), and every Story can be traced backward to at least one requirement (backward trace: Story → REQ). Neither direction alone is sufficient.

**Used in:** `standards/coding/requirements-integrity.md`, `skills/behavioral/traceability-validation.md`

---

## Epic

The largest unit of work in the decomposition hierarchy. An Epic represents a significant capability or feature area that takes multiple sprints to deliver. Epics contain one or more Stories.

**Used in:** `skills/behavioral/requirements-decomposition.md`, `schemas/json/planning-specification-output.schema.json`

---

## Non-Functional Requirement (NFR)

A constraint on the system's qualities rather than its behaviors — covering performance, scalability, availability, security, compliance, usability, maintainability, and operability. NFRs apply across multiple Stories and are captured as first-class items in a specification.

**Used in:** `standards/coding/nfr-completeness.md`, `schemas/json/planning-specification-output.schema.json`

---

## Requirements Register

A numbered list of source requirements extracted from the input document. Each requirement is assigned an `id` (e.g., `REQ-001`) and preserved verbatim. The register is the anchor for all traceability links.

**Used in:** `standards/coding/requirements-integrity.md`, `skills/behavioral/requirements-decomposition.md`

---

## Story

A unit of user-visible value that fits within a single sprint. A Story must be independently deliverable, testable, and estimable (conforming to the INVEST criteria). Stories are written from the perspective of a named user or system actor and contain one or more Tasks.

**Used in:** `skills/behavioral/requirements-decomposition.md`, `schemas/json/planning-specification-output.schema.json`

---

## Task

The smallest unit of work. A Task is assigned to a single person, has a clear completion state, and is estimated in story points. Tasks are typed: `dev`, `test`, `security`, `infra`, or `docs`.

**Used in:** `skills/behavioral/requirements-decomposition.md`, `schemas/json/planning-specification-output.schema.json`

---

## Threat Model

A structured analysis of how an attacker could compromise a system. Produced using the STRIDE framework (Spoofing, Tampering, Repudiation, Information Disclosure, Denial of Service, Elevation of Privilege).

**Used in:** `skills/behavioral/stride-threat-analysis.md`, `standards/coding/security-first-posture.md`

---

## Acronyms

Canonical expansions for abbreviations used in file names, front matter, and headings throughout the catalog.

---

### APPI

**Act on the Protection of Personal Information** (Japan). Japan's primary data privacy statute, governing the collection, use, and transfer of personal information by businesses. In this catalog the file is named `aapi.md` — verify the preferred abbreviation with your legal team.

**Directory:** `compliance/control-library/mappings/aapi.md`

---

### ASIL

**Automotive Safety Integrity Level**. A risk classification scheme defined in ISO 26262 for road vehicles, ranging from ASIL A (lowest) to ASIL D (highest). Specifies the required integrity of a safety function.

**Used in:** `standards/coding/nfr-completeness.md`, `standards/coding/security-first-posture.md`
**Related standards:** `compliance/control-library/mappings/iso-26262.md`

---

### CAPA

**Corrective Action and Preventive Action**. A quality management process for identifying the root cause of a nonconformity and implementing actions to prevent recurrence (corrective) or prevent occurrence of a potential nonconformity (preventive).

**Directory:** `compliance/control-library/controls/CL-QUAL-004-nonconformity-capa.md`
**Related standard:** ISO 9001

---

### CCPA

**California Consumer Privacy Act**. A U.S. state privacy law (California) granting consumers rights over their personal information, including rights to know, delete, opt-out of sale, and non-discrimination.

**Directory:** `compliance/control-library/mappings/ccpa.md`

---

### CI/CD

**Continuous Integration / Continuous Delivery** (or Continuous Deployment). A set of practices and tooling that automate the building, testing, and release of software changes.

**Directory:** `standards/devops/ci-cd.md`

---

### COPPA

**Children's Online Privacy Protection Act**. A U.S. federal law governing the online collection of personal information from children under the age of 13.

**Directory:** `compliance/control-library/mappings/coppa.md`

---

### DAL

**Design Assurance Level**. A risk classification for airborne software defined in DO-178C, ranging from DAL A (most critical — catastrophic failure condition) to DAL E (no safety effect).

**Used in:** `standards/coding/nfr-completeness.md`

---

### DORA

**DevOps Research and Assessment**. A research program (now at Google Cloud) that identifies the capabilities and practices that drive software delivery performance. DORA defines the **Four Keys** — four metrics proven to distinguish high-performing teams:

- **Deployment Frequency** — how often the team deploys to production
- **Lead Time for Changes** — time from code committed to code running in production
- **Change Failure Rate** — percentage of deployments that cause a production failure
- **Time to Restore Service** — time to recover from a production failure

Performance is classified into four tiers: Elite, High, Medium, and Low.

**Directory:** `standards/devops/dora.md` (measurement and target-setting rules), `schemas/json/dora-metrics-output.schema.json` (Four Keys measurement output schema)

---

### DPIA

**Data Protection Impact Assessment**. A process required under GDPR Article 35 to identify and mitigate privacy risks before starting high-risk processing activities. Also called a Privacy Impact Assessment (PIA).

**Directory:** `examples/prompts/dpia.md`, `schemas/json/dpia-output.schema.json`, `compliance/evidence-templates/dpia-template.md`
**Related control:** `CL-PRIV-001`

---

### DSAR

**Data Subject Access Request**. A formal request from an individual exercising their right of access (or other data subject rights) under GDPR, CCPA, or equivalent legislation.

**Directory:** `compliance/evidence-templates/dsar-intake-template.md`
**Related control:** `CL-PRIV-004`

---

### GDPR

**General Data Protection Regulation**. EU Regulation 2016/679 governing the processing of personal data of individuals in the European Economic Area. The foundational reference for many catalog privacy controls.

**Directory:** `compliance/control-library/mappings/gdpr.md`
**Related controls:** `CL-PRIV-001` through `CL-PRIV-005`

---

### HARA

**Hazard Analysis and Risk Assessment**. A safety engineering process (defined in ISO 26262) that identifies hazardous situations, assigns severity/exposure/controllability ratings, and derives safety goals with ASIL classifications.

**Directory:** `compliance/control-library/controls/CL-SAFE-002-safety-case-and-hara.md`
**Related standard:** `compliance/control-library/mappings/iso-26262.md`

---

### IaC

**Infrastructure as Code**. The practice of managing and provisioning infrastructure (servers, networks, cloud resources) through machine-readable configuration files rather than manual processes.

**Directory:** `standards/devops/iac.md`

---

### INVEST

**Independent, Negotiable, Valuable, Estimable, Small, Testable**. A set of criteria used to evaluate the quality of a user Story in agile development. A Story that satisfies all six criteria is considered well-formed.

**Used in:** `skills/behavioral/requirements-decomposition.md`

---

### MoSCoW

**Must have, Should have, Could have, Won't have**. A prioritization framework used to classify requirements or backlog items by necessity.

**Used in:** `skills/behavioral/requirements-decomposition.md`, `standards/coding/planning-definition-of-done.md`

---

### OSS

**Open Source Software**. Software distributed under a license that grants recipients the rights to use, study, modify, and distribute the software and its source code.

**Directory:** `compliance/control-library/controls/CL-OSS-001-open-source-compliance.md`, `compliance/evidence-templates/oss-notice-file-template.md`
**Related standard:** ISO 5230 (OpenChain)

---

### PIPA

**Personal Information Protection Act** (South Korea). South Korea's primary data protection law, governing the collection, use, and transfer of personal information.

**Directory:** `compliance/control-library/mappings/pipa.md`

---

### PIPEDA

**Personal Information Protection and Electronic Documents Act** (Canada). Canada's federal private-sector privacy law governing how organisations collect, use, and disclose personal information in the course of commercial activities.

**Directory:** `compliance/control-library/mappings/pipeda.md`

---

### PIPL

**Personal Information Protection Law** (China). China's comprehensive data protection law governing the processing of personal information of individuals in China.

**Directory:** `compliance/control-library/mappings/pipl.md`

---

### RCA

**Root Cause Analysis**. A structured method for identifying the underlying cause(s) of an incident or defect. Common techniques include 5-Whys and the 8D (Eight Disciplines) problem-solving process.

**Directory:** `schemas/json/rca-output.schema.json`, `examples/workflows/rca-to-exec-summary.md`

---

### ROPA

**Record of Processing Activities**. A documented inventory of data processing activities required under GDPR Article 30. Records the purpose, data categories, recipients, retention periods, and safeguards for each processing activity.

**Directory:** `compliance/evidence-templates/gdpr-ropa-template.md`
**Related control:** `CL-PRIV-001`

---

### SBOM

**Software Bill of Materials**. A formal, machine-readable inventory of the components, libraries, and dependencies in a software product — including version information and license data.

**Directory:** `compliance/control-library/controls/CL-OSS-002-sbom-generation-and-review.md`
**Related standard:** ISO 5230 (OpenChain)

---

### SIL

**Safety Integrity Level**. A risk classification defined in IEC 61508, ranging from SIL 1 (lowest) to SIL 4 (highest). Specifies the required probability of failure on demand for a safety function.

**Used in:** `standards/coding/nfr-completeness.md`
**Related standard:** `compliance/control-library/mappings/iso-26262.md`

---

### SOA

**Statement of Applicability**. A document required by ISO/IEC 27001 that lists all controls from Annex A, states whether each is applicable or excluded, and provides justification for exclusions.

**Directory:** `compliance/evidence-templates/iso27001-soa-template.md`
**Related standard:** `compliance/control-library/mappings/iso-27001.md`

---

### STRIDE

**Spoofing, Tampering, Repudiation, Information Disclosure, Denial of Service, Elevation of Privilege**. A threat-modeling framework used to categorize potential security threats to a system.

**Directory:** `skills/behavioral/stride-threat-analysis.md`
**Related:** See also *Threat Model* in this glossary.

---

### TARA

**Threat Analysis and Risk Assessment**. A systematic security analysis method defined in ISO/SAE 21434 for road vehicles, identifying cybersecurity threats and their risk ratings to drive security requirements.

**Directory:** `examples/prompts/tara.md`, `schemas/json/tara-output.schema.json`, `compliance/evidence-templates/tara-template.md`, `compliance/control-library/controls/CL-SAFE-001-tara-threat-analysis.md`
**Related standard:** `compliance/control-library/mappings/iso-21434.md`

---

### TISAX

**Trusted Information Security Assessment Exchange**. An automotive industry assessment standard and exchange mechanism for information security (based on ISO/IEC 27001), managed by the ENX Association.

**Directory:** `compliance/control-library/mappings/tisax.md`, `compliance/evidence-templates/tisax-evidence-checklist-template.md`

---

### VPPA

**Video Privacy Protection Act**. A U.S. federal law (18 U.S.C. § 2710) protecting the privacy of video rental and streaming records.

**Directory:** `compliance/control-library/mappings/vppa.md`

---

### WCAG

**Web Content Accessibility Guidelines**. A set of technical standards published by the W3C defining how to make web content accessible to people with disabilities. The most commonly cited target is WCAG 2.1 Level AA.

**Used in:** `standards/coding/nfr-completeness.md`

---

### AUTOSAR

**AUTomotive Open System ARchitecture**. A standardization initiative defining a software architecture and coding guidelines for automotive ECU software. The AUTOSAR C++14 Coding Guidelines govern safety-critical C++ development targeting C++14.

**Directory:** `standards/coding/c-cpp-autosar.md`
**Related standard:** `compliance/control-library/mappings/iso-26262.md`

---

### MISRA

**Motor Industry Software Reliability Association**. An organization that publishes coding guidelines for safety-critical software in C and C++. MISRA C++:2023 is the current revision targeting C++17.

**Directory:** `standards/coding/c-cpp-misra.md`

---

### RAII

**Resource Acquisition Is Initialization**. A C++ idiom where resource ownership is tied to object lifetime: resources are acquired in constructors and released in destructors, guaranteeing cleanup when the object goes out of scope. The primary mechanism for safe memory and resource management in C++.

**Used in:** `standards/coding/c-cpp.md`

---

### Cyclomatic Complexity

A measure of the number of linearly independent paths through a function's control-flow graph. Calculated as the number of decision points (`if`, `for`, `while`, `case`, `&&`, `||`, ternary) plus 1. The maximum permitted value per function under `standards/coding/c-cpp.md` is 20.

**Used in:** `standards/coding/c-cpp.md`

---

### Deviation (Coding Standard)

A documented departure from a mandatory rule in a named coding standard (MISRA, AUTOSAR, or a project-specific standard). Deviations require approval from the software engineering lead and the software product manager, must be justified inline in source code, and must be tracked with a ticket reference.

**Used in:** `standards/coding/c-cpp-misra.md`, `standards/coding/c-cpp-autosar.md`, `skills/coding/c-cpp.md`

---

### L-SLOC

**Logical Source Lines of Code**. A count of executable statements in a source file or function, excluding blank lines and comment-only lines. Used to enforce the 200 L-SLOC per-function limit in `standards/coding/c-cpp.md`.

**Used in:** `standards/coding/c-cpp.md`

---

### API Contract

A versioned, machine-readable specification of the interface between a client and server — typically OpenAPI 3.x (REST), Protocol Buffers (gRPC), or tRPC router types. A contract is the single source of truth for request and response shapes.

**Used in:** `standards/coding/full-stack-web.md`, `skills/coding/full-stack-web.md`

---

### Edge Runtime

A JavaScript execution environment with a restricted API surface (no Node.js built-ins, limited filesystem access), deployed to geographically distributed points of presence. Examples: Cloudflare Workers, Vercel Edge Functions.

**Used in:** `skills/coding/full-stack-web.md`

---

### ESM — ECMAScript Modules

The standard module system for JavaScript, using `import` and `export` syntax. New projects must use ESM; CommonJS (`require`/`module.exports`) is the legacy alternative. Governed by the ECMAScript specification.

**Used in:** `standards/coding/typescript-javascript.md`, `standards/coding/full-stack-web.md`

---

### Flat Config

ESLint's configuration system introduced in v9 and made mandatory in v10, using `eslint.config.js` (or `.mjs`/`.cjs`). Replaces the legacy `.eslintrc.*` format, which was fully removed in ESLint v10.

**Used in:** `standards/coding/full-stack-web.md`, `skills/coding/full-stack-web.md`

---

### Full-Stack

A project where the agent is responsible for both the client-side (browser) and server-side (API, background tasks, database) components within the same codebase or monorepo.

**Used in:** `skills/coding/full-stack-web.md`, `standards/coding/full-stack-web.md`

---

### Monorepo

A single repository containing multiple packages or applications managed with a workspace tool (pnpm workspaces, npm workspaces, or Yarn workspaces), optionally orchestrated by Turborepo or nx.

**Used in:** `standards/coding/full-stack-web.md`, `skills/coding/full-stack-web.md`

---

### OWASP — Open Web Application Security Project

A non-profit foundation that maintains the OWASP Top 10, a standard awareness document for web application security risks. The Top 10 represents the most critical security risks and is the baseline for web security controls in this catalog.

**Used in:** `standards/coding/full-stack-web.md`

---

### SPA — Single-Page Application

A web application that loads a single HTML document and dynamically rewrites content as the user interacts with it, rather than loading new pages from the server. Common build tools: Vite, Create React App (legacy).

**Used in:** `skills/coding/full-stack-web.md`, `standards/coding/full-stack-web.md`

---

### Strict Mode (TypeScript)

The TypeScript compiler option `strict: true` in `tsconfig.json`. Enables `strictNullChecks`, `noImplicitAny`, `strictFunctionTypes`, and all related strictness flags. Required for all new TypeScript projects in this catalog.

**Used in:** `standards/coding/typescript-javascript.md`, `standards/coding/full-stack-web.md`

---

### Version-Sensitive Context

Any situation where the correct API, syntax, behavior, or feature availability differs across major releases of a runtime, framework, or standard. Requires the agent to fetch current documentation before implementing.

**Used in:** `skills/coding/full-stack-web.md`
