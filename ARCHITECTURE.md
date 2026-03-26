# Architecture

## Directory Scope & Boundaries

Each directory has a distinct purpose. Content belongs in exactly one place.

| Directory | Purpose | Content type | Example |
|-----------|---------|-------------|---------|
| `instructions/` | Behavioral intent — what the agent should do | Guidance, defaults, operating rules | "Prefer concise outputs" |
| `standards/` | Enforceable constraints — what code/tools MUST or MUST NOT do | Rules using RFC 2119 language | "MUST NOT log PII" |
| `skills/` | Reusable step-by-step skills (domain and behavioral) | Procedures with inputs, steps, outputs | "How to scaffold a Terraform module" |
| `compliance/` | Audit artifacts — guardrails, controls, mappings, evidence, workflows | Control definitions, framework crosswalks | "CL-PRIV-002 control statement" |
| `schemas/` | Structured output definitions — validation and automation | JSON Schema files | `code-review-output.schema.json` |
| `bundles/` | Tool/model entry points — compose canonical content | Include lists per AI tool | `bundle-copilot` |
| `examples/` | Non-canonical demonstrations — reference only | Sample prompts and compositions | "Example: run a DPIA" |
| `templates/` | Non-canonical starter scaffolding — copy and adapt | Bundle skeletons and boilerplates | `agent-bundle-template` |
| `evals/` | Placeholder for evaluation assets | Future datasets, rubrics, and quality gates | `evals/README.md` |
| `security/red-teaming/` | Placeholder for adversarial testing assets | Future attack suites and safety checks | `security/red-teaming/README.md` |
| `tools/` | Repo automation — validation, linting, catalog generation | Python scripts | `validate_repo.py` |

## Boundary Rules

- **Standards vs. Skills**: Standards are *constraints* (MUST/MUST NOT). Skills are *step-by-step procedures*. A standard says "MUST use parameterized queries"; a skill shows how to do it in Python.
- **Compliance workflows vs. Task-based instructions**: Compliance workflows (`compliance/workflows/`) are *auditable process steps* (collect evidence, map to controls). Task-based instructions are *agent behavioral instructions* (produce this output format).
- **Canonical workflows vs. Example compositions**: `compliance/workflows/` contains versioned, reusable workflow assets. `examples/workflows/` contains non-canonical demonstrations of how to compose multiple assets — they are for reference only and not intended for direct agent use.
- **Product overlays**: Thin files that reference `_shared-constraints.md` and add only product-specific scope. Do not duplicate shared content.
- **Templates vs. Canonical content**: `templates/` is non-canonical scaffolding. Finalized content belongs in canonical directories (`instructions/`, `standards/`, `skills/`, `bundles/`, `compliance/`).

## Composition Model

Layers stack from general to specific. When layers conflict, the most specific layer wins.

```
instructions/general/          ← base (always applied)
  + standards/ai-usage/        ← tool-specific constraints
  + instructions/role-based/   ← persona overlay
  + instructions/task-based/   ← task-specific behavior
  + instructions/product/      ← product-specific context
  + skills/                    ← reusable procedures (opt-in)
  + schemas/                   ← output validation (opt-in)
```

Bundles in `/bundles/` assemble these layers into tool-specific entry points.

## RFC 2119 Keyword Usage

This repo uses [RFC 2119](https://www.rfc-editor.org/rfc/rfc2119) keywords:

| Keyword | Meaning |
|---------|---------|
| **MUST** / **MUST NOT** | Absolute requirement or prohibition |
| **SHOULD** / **SHOULD NOT** | Recommended, with documented exceptions allowed |
| **MAY** | Truly optional |

Use these keywords only in `standards/` and `compliance/control-library/controls/`.
Use plain language ("prefer", "avoid", "default to") in `instructions/` and `skills/`.
