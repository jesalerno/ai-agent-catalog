# Contributing

## Contribution process
1. Create a branch from `main`.
2. Make small, scoped changes — one concern per PR.
3. Update examples and schemas when introducing new skills or output types.
4. Submit a PR using the [PR template](.github/PULL_REQUEST_TEMPLATE.md) with summary + rationale.

## Style
- Markdown first; YAML front matter required on all instruction, standard, skill, workflow, and compliance files.
- Use RFC 2119 keywords (`MUST`, `MUST NOT`, `SHOULD`, `MAY`) in `standards/` and `compliance/control-library/controls/` only.
- Use plain language (`prefer`, `avoid`, `default to`) in `instructions/` and `skills/`.
- See [ARCHITECTURE.md](ARCHITECTURE.md) for directory scope boundaries.

## Front matter
Every `.md` file (except READMEs) requires YAML front matter with at least:
```yaml
---
name: <category>-<topic>
version: <semver>
status: stub | draft | review | approved
---
```

For `templates/**/*.template.md`, include these additional keys:
```yaml
owner: <team-or-owner>
target_models: <model-family-or-scope>
```

The repository validator checks template metadata by default.

## Review expectations
- **Standard review** (`instructions/`, `skills/`, `examples/`): 1 approving review.
- **Higher-assurance review** (`standards/`, `schemas/`, `compliance/`, `bundles/`): 2 approving reviews, at least one from a [CODEOWNER](.github/CODEOWNERS) for that directory.

## Naming conventions
- Filenames: lowercase, hyphens, no spaces (e.g., `code-review.md`).
- Front-matter `name` by asset type:
  - Instructions: `<layer>-<topic>` (e.g., `task-code-review`, `role-software-engineering`)
  - Standards: `std-<area>-<topic>` (e.g., `std-coding-python`)
  - Skills: `<area>-<topic>` (e.g., `coding-python`, `behavioral-tool-use`)
  - Workflows: `workflow-<topic>` (e.g., `workflow-dpia`, `workflow-tara`)
  - Bundles: `bundle-<tool>` (e.g., `bundle-claude`, `bundle-copilot`)
- Control IDs: `CL-<DOMAIN>-<NNN>` (e.g., `CL-PRIV-002`).
