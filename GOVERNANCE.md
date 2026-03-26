# Governance

## Intent
Keep this repository high-signal and safe to reuse across divisions and teams.

## Review model

| Scope | Review type | Approvals | Reviewer criteria |
|-------|-------------|-----------|-------------------|
| `instructions/**`, `skills/**`, `examples/**` | Standard | 1 | Any team member |
| `standards/**`, `schemas/**`, `compliance/**`, `bundles/**` | Higher assurance | 2 | At least 1 CODEOWNER for the directory |
| `.github/**`, `tools/**`, root docs | Standard | 1 | Any maintainer |

## Content rules
- Do not include secrets, credentials, customer data, or personal data (see [SECURITY.md](SECURITY.md) for the full policy and incident reporting procedure).
- Do not copy/paste full text of external standards — store internal interpretation with links to authoritative sources.
- Prefer small, composable changes.
- Every file must have valid YAML front matter (see [CONTRIBUTING.md](CONTRIBUTING.md)).

## Conflict resolution
When guidance in multiple layers conflicts, the most specific layer wins:
`product overlay > task-based > role-based > general`.
If a conflict cannot be resolved by specificity, escalate to the CODEOWNERS for the affected directories.

## Deprecation
To deprecate a file, set `status: deprecated` in front matter, add a note pointing to the replacement, and remove after one release cycle.
