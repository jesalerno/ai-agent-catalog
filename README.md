# AI Agent Catalog

Curated, versioned collection of AI agent instructions, skills, standards, and compliance guardrails — designed for reuse across divisions, teams, and products. See [GLOSSARY.md](GLOSSARY.md) for canonical term definitions.

## Divisions
- Immersive Entertainment
- PayTV
- Media Platform

## Supported tools & platforms
- **Engineering AI**: GitHub Copilot (VS Code), Claude Code/Cowork, Gemini, OpenAI/Codex
- **Business AI**: M365 Copilot (Word, Excel, PowerPoint, Outlook, Teams, OneDrive, SharePoint)
- **Languages**: C/C++, C#, Python, Go, TypeScript/JavaScript, Java/Kotlin, Swift/Objective-C
- **Platforms**: Embedded SoC, operating systems, GCP, AWS
- **DevOps**: Jenkins, Ansible, Terraform, AWS Control Tower

---

## Operating Model

1. **Model-agnostic first** — Write core guidance once. Tool/model specifics go in `/bundles/`.
2. **Composable, small files** — One responsibility per file. Reusable across products and teams.
3. **Governed like code** — PR-based changes, [CODEOWNERS](.github/CODEOWNERS) by directory, [semantic versioning](VERSIONING.md).
4. **Rules separate from examples** — Canonical content in `/instructions/`, `/standards/`, `/compliance/`. Demos in `/examples/`.
5. **Internal interpretation, not copied standards** — Store guardrails, workflows, and mappings with links to authoritative sources.
6. **Structured outputs** — Use `/schemas/` for JSON Schema validation of code reviews, RCA, DPIA/TARA, etc.
7. **Thin product overlays** — Product context starts from the [generic product template](instructions/product/product-template.md) and adds only product-specific details.
8. **Write for humans and agents** — Use [RFC 2119](https://www.rfc-editor.org/rfc/rfc2119) keywords in standards/controls; plain language in instructions/skills.

See [ARCHITECTURE.md](ARCHITECTURE.md) for directory scope boundaries, composition model, and keyword usage.

---

## Repository Structure

| Directory | Purpose |
|-----------|---------|
| [`instructions/`](instructions/) | Behavioral intent — how the agent should behave (general → role → task → product) |
| [`skills/`](skills/) | Reusable step-by-step skills for languages, DevOps, M365, and agent behavior |
| [`standards/`](standards/) | Enforceable constraints (MUST/MUST NOT) for coding, platforms, DevOps, and AI tools |
| [`compliance/`](compliance/) | Guardrails, controls, framework mappings, workflows, and evidence templates |
| [`schemas/`](schemas/) | JSON Schema definitions for structured outputs |
| [`bundles/`](bundles/) | Tool/model entry points assembling canonical content |
| [`examples/`](examples/) | Non-canonical sample prompts and composition demonstrations |
| [`templates/`](templates/) | Starter scaffolding for drafting new instruction bundles |
| [`evals/`](evals/) | Placeholder for future evaluation datasets, rubrics, and quality gates |
| [`security/red-teaming/`](security/red-teaming/) | Placeholder for adversarial prompt and tool-use testing assets |
| [`tools/`](tools/) | Validation, linting, and catalog generation scripts |

---

## Governance
- [GLOSSARY.md](GLOSSARY.md) — Canonical term definitions for the catalog
- [CONTRIBUTING.md](CONTRIBUTING.md) — How to contribute (workflow, style, front matter, naming)
- [GOVERNANCE.md](GOVERNANCE.md) — Review model, content rules, conflict resolution
- [VERSIONING.md](VERSIONING.md) — Semantic versioning and status field definitions
- [SECURITY.md](SECURITY.md) — Content security rules and reporting
- [ARCHITECTURE.md](ARCHITECTURE.md) — Directory scope boundaries and composition model


---

## Automation
GitHub Actions validates repo structure and schemas on PRs and pushes to `main`:
- [`.github/workflows/validate.yml`](.github/workflows/validate.yml)

---

## Quick Start
1. **Start here**: [`instructions/general/instruction.md`](instructions/general/instruction.md)
2. **Scaffold a new bundle (optional)**: [`templates/agent-bundle-template/`](templates/agent-bundle-template/)
3. **Add a skill**: `skills/<area>/<name>.md`
4. **Add constraints**: `standards/<area>/<topic>.md`
5. **Add a guardrail/control**: `compliance/control-library/controls/<control>.md`
6. **Add a compliance workflow**: `compliance/workflows/<name>.md`
7. **Add structured output**: `schemas/json/<topic>.schema.json`
8. **Bundle for a tool**: `bundles/<tool>/bundle.md`
