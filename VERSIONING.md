# Versioning

Use [semantic versioning](https://semver.org/) in YAML front matter (`version:`).

## Version rules

| Change type | Version bump | Examples |
|-------------|-------------|----------|
| Breaking | Major (X.0.0) | Removing a required schema field; tightening a MUST constraint |
| New content | Minor (0.X.0) | Adding a new section; adding optional schema fields |
| Fix / clarification | Patch (0.0.X) | Typo fix; rewording without changing meaning |

## Status field

All files include a `status` field in front matter:

| Status | Meaning |
|--------|---------|
| `stub` | Placeholder — structure only, no actionable content |
| `draft` | Content added, not yet reviewed |
| `review` | Under review |
| `approved` | Reviewed and accepted for use |
| `deprecated` | Replaced — see file for successor |
