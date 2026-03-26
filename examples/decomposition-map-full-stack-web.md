# Decomposition Map: Full-Stack Web → Catalog Assets

This document maps the content areas of a full-stack web programming agent
skills profile to their target locations in the catalog. It follows the same
pattern established in `decomposition-map-planning-agent.md` and
`decomposition-map-c-cpp.md`.

## Mapping Rationale

The source document mixes four content types: a procedural workflow with
research discipline and default assumptions (skill), cross-cutting operating
rules covering security, type safety, API design, definition of done, safety
constraints, and project file structure (standard), per-language coding rules
for TypeScript/JavaScript, Go, and Python web backends (three separate
standards), and a set of new term definitions (glossary). Separating these
allows the language-specific standards to be composed independently of the
full-stack context — a project using only Go can load `go.md` alone, while a
full-stack project loads the full set.

## Content-to-Asset Map

| Content area | Content type | Target path | Asset name | Status |
|---|---|---|---|---|
| Default Workflow, Source Discipline, Recommended Frameworks, and Language Defaults | Skill (procedure) | `skills/coding/full-stack-web.md` | `coding-full-stack-web` | **Done** |
| TypeScript and JavaScript Coding Standards | Standard (rules) | `standards/coding/typescript-javascript.md` | `std-coding-ts-js` | **Done** |
| Go Web Service Coding Standards | Standard (rules) | `standards/coding/go.md` | `std-coding-go` | **Done** |
| Python Web Backend Coding Standards | Standard (rules, overlay) | `standards/coding/python-web.md` | `std-coding-python-web` | **Done** |
| Cross-Cutting Operating Principles, Definition of Done, Safety Constraints, and Project File Structure | Standard (rules) | `standards/coding/full-stack-web.md` | `std-coding-full-stack-web` | **Done** |
| Definitions | Glossary entries | `GLOSSARY.md` (append) | — | **Done** |

## Key Decisions

**Why the Default Workflow, Source Discipline, and Language Defaults land in one
skill.** The workflow (restate → clarify → plan → research → implement → verify
→ report), the research procedure (fetch from MDN, TypeScript docs, go.dev, the
advisory database before implementing), and the default version assumptions
(TypeScript 5.9, Go 1.26, Node.js 24 LTS, etc.) all describe *how the agent
operates* on a task. They are procedural steps and informative context, not
enforceable rules. Recommended frameworks (React 19+, Next.js 15+, FastAPI,
sqlc, etc.) are also informative inputs the agent states and asks the user to
correct — they belong in the skill's Inputs section.

**Why TypeScript/JavaScript rules fill the existing `typescript-javascript.md`
stub rather than a new full-stack overlay.** The naming, strictness, module
system, React component design, async error handling, and environment variable
rules in this content area apply to any TypeScript or JavaScript project, not
only to full-stack ones. Placing them in the canonical per-language stub makes
them composable: a non-full-stack TypeScript project can load this standard
without loading the full-stack standard.

**Why Go rules fill the existing `go.md` stub.** Although the Go content area
is framed around web services, most of the rules — naming conventions, error
wrapping, panic policy, goroutine safety — apply to any Go codebase. The
web-specific rules (HTTP handler shape, request body size limiting, handler
dependency injection) are a small subset that does not warrant a separate file
at this stage. If a separate general-purpose Go standard is needed later, the
web-specific sections can be extracted into a `go-web.md` overlay.

**Why Python web rules become a new `python-web.md` overlay rather than filling
`python.md`.** The content area is explicitly scoped to FastAPI, Pydantic v2,
SQLAlchemy async, and httpx — web-framework-specific constraints that would be
inappropriate for a general Python standard. The `python.md` stub is reserved
for general Python coding rules (type annotations, project layout, Ruff, mypy).
The overlay pattern mirrors the `c-cpp-misra.md` / `c-cpp-autosar.md`
precedent.

**Why cross-cutting rules form a separate `full-stack-web.md` standard.** The
operating principles (type safety, OWASP security controls, API design), the
multi-language definition of done (audit commands per language, coverage
thresholds, documentation requirements, lint/format steps), the additional
safety constraints, and the project file structure layouts (monorepo,
standalone frontend, standalone Go API, mandatory files, prohibited files) are
all normative and span multiple languages. Grouping them in one file makes it
clear what a full-stack project must satisfy *in addition to* each
per-language standard.
