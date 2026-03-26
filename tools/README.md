# Tools

Validation and linting scripts for repository quality gates.

## Validators
- `validators/validate_repo.py` — Validates markdown/front matter, local links, schema references, JSON schema basics, and template metadata for `templates/**/*.template.md`.
- `validators/lint_schemas.py` — Enforces JSON Schema conventions in `schemas/json/`.
- `validators/validate_catalog.py` — Validates catalog definition files when used.
