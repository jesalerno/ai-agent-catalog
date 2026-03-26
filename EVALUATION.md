# AI Agent Catalog — Framework Evaluation Report

**Evaluation date:** 2026-03-19
**Scope:** Instruction-only structural review (no live agent execution)
**Evaluator:** Claude Opus 4.6
**Framework version:** 0.1.0 (pre-release, mostly stub/draft)
**Overall rating:** 3.2 / 5.0 — Developing
**Deployment decision:** Conditional — strong architectural foundation, but content and discoverability gaps must be addressed before teams can adopt

---

## Executive Summary

The framework demonstrates strong architectural thinking: clear separation of concerns across 10 directories, a well-defined composition model (general → role → task → product), disciplined use of RFC 2119 keywords, and existing governance, versioning, and validation tooling. However, over 60% of content files are empty stubs, compliance mappings are unpopulated, the terminology oscillates between "Instruction Repository" and "Catalog," and there is no machine-readable manifest or catalog index for teams to discover which assets apply to them. The recommendations below are ordered by impact and focus on making this framework usable by your 3 divisions without requiring a full rewrite of what already exists.

---

## Scorecard Summary

| Dimension | Rating | Notes |
|-----------|--------|-------|
| Architectural clarity | 4 — Proficient | Composition model, boundary rules, and directory scope are well-defined |
| Naming and terminology | 3 — Developing | Inconsistent identity ("Repository" vs. "Catalog"); front-matter `name` conventions vary |
| Content completeness | 2 — Inadequate | 54 stubs, 34 drafts, 0 approved; most skills/standards have no actionable content |
| Metadata consistency | 2 — Inadequate | 46 files fail strict front-matter validation; mappings and evidence templates lack front matter entirely |
| Discoverability | 2 — Inadequate | No catalog index, no manifest per division/team/product, no tagging system |
| Governance docs | 4 — Proficient | CONTRIBUTING, GOVERNANCE, VERSIONING, SECURITY all present and coherent |
| Tooling and automation | 4 — Proficient | Repo validator, CI workflow, catalog generator scripts exist |
| Compliance library | 3 — Developing | Controls are well-structured; mappings and evidence templates are empty shells |
| Bundle composition | 3 — Developing | Concept is sound; format is prose rather than machine-readable |
| Onboarding experience | 2 — Inadequate | No clear path for a new team to know "what applies to me" |

---

## Findings

### F-01 — Terminology and Identity (Major)

**Location:** README.md title, repo-wide usage
**Issue:** The README calls this an "AI Agent Instruction Repository," but the stated goal is an "AI Agent Catalog." The word "instruction" also collides with the `instructions/` directory. Words like "skill," "standard," "bundle," "pattern," and "recipe" are used but never defined in a glossary.
**Recommendation:** Settle on a single identity term — "AI Agent Catalog" aligns well with the stated goal — and add a `GLOSSARY.md` at the root that defines each asset type. Suggested definitions:

| Term | Definition |
|------|-----------|
| **Instruction** | Behavioral guidance telling the agent *what* to do and *how* to behave |
| **Skill** | A reusable, step-by-step recipe for accomplishing a specific task |
| **Standard** | An enforceable constraint (MUST/MUST NOT) governing code, tools, or processes |
| **Control** | An auditable compliance requirement mapped to external frameworks |
| **Bundle** | A tool-specific assembly of instructions, skills, and standards |
| **Schema** | A JSON Schema defining the structure of an agent's output |
| **Pattern** | A reusable behavioral template (e.g., tool-use, chain-of-thought) |
| **Playbook** | An audit-focused step-by-step process for compliance activities |

---

### F-02 — Content Maturity Gap (Critical)

**Location:** `skills/`, `standards/`, `compliance/control-library/mappings/`
**Issue:** Of the markdown files with front matter, 56 are `status: stub` (empty scaffolding) and 35 are `status: draft` (minimal content). Zero files have reached `approved`. The skills for all programming languages and DevOps tools contain only headings with no steps. The compliance mappings are empty tables.
**Recommendation:** Prioritize filling out content for the assets your teams will use immediately. Suggested triage:

- **Priority 1 (Week 1–2):** Fill the 3–5 skills and 3–5 standards that match your most active teams/languages. Move them to `draft` with real content.
- **Priority 2 (Week 3–4):** Complete at least 3 compliance mappings most relevant to your industry (e.g., ISO 27001, GDPR, and one automotive standard).
- **Priority 3 (Month 2):** Fill remaining stubs based on division demand. Archive any that have no owner after 90 days.

---

### F-03 — Missing Front Matter on 46 Files (Major)

**Location:** `compliance/control-library/mappings/`, `compliance/evidence-templates/`, various README files
**Issue:** The repo validator in strict mode reports 46 files missing YAML front matter. The `CONTRIBUTING.md` says "every `.md` file (except READMEs) requires YAML front matter," but the validator also flags READMEs in canonical directories. Additionally, all 16 compliance mapping files and all 11 evidence templates lack front matter.
**Recommendation:**

1. Update the validator to explicitly exclude `README.md` files from front-matter checks (the code already scopes to canonical dirs but doesn't skip READMEs).
2. Add front matter to all mapping and evidence-template files. Suggested minimal front matter for mappings:
   ```yaml
   ---
   name: mapping-iso-27001
   version: 0.1.0
   status: stub
   framework: ISO/IEC 27001:2022
   ---
   ```

---

### F-04 — No Catalog Index or Manifest (Major)

**Location:** Repo root
**Issue:** There is no machine-readable index of all assets, and no way for a team to say "show me everything that applies to PayTV + Python + AWS." The `tools/catalog/` directory has `generate_catalog.py` and `build_catalog.py`, but these appear to be generators that haven't been completed. Without this, the catalog is just a folder tree that requires manual browsing.
**Recommendation:** Create a `catalog.yaml` (or `catalog.json`) at the repo root that serves as the machine-readable manifest. It should list every asset with metadata: path, type, status, tags (division, language, platform), and dependencies. The `generate_catalog.py` script should auto-generate this from front matter. Example structure:

```yaml
# catalog.yaml — auto-generated, do not edit manually
version: 0.1.0
generated: 2026-03-19
assets:
  - path: instructions/general/instruction.md
    type: instruction
    status: draft
    tags: [enterprise, general]
  - path: skills/coding/python.md
    type: skill
    status: stub
    tags: [coding, python]
    divisions: [all]
```

---

### F-05 — Division/Team/Product Hierarchy Not Surfaced (Major)

**Location:** `instructions/product/`
**Issue:** The README mentions 3 divisions (Immersive Entertainment, PayTV, Media Platform), but the directory structure only has product-level overlays. There's no explicit layer for division-wide defaults, no team-level customization, and no way to express that a given team within a division has specific needs beyond the product overlay.
**Recommendation:** Extend the composition model to include a division layer. Two options:

- **Option A (recommended — minimal change):** Add a `_division-defaults.md` file inside each product directory (e.g., `instructions/product/immersive-entertainment/_division-defaults.md`) that carries division-wide context. Team-specific overrides can live as additional files alongside product overlays.
- **Option B (larger refactor):** Restructure `instructions/product/` into `instructions/divisions/<division>/products/<product>/`. This is more explicit but increases nesting depth.

Update the composition model in `ARCHITECTURE.md` to reflect the new layer:
```
instructions/general/          ← base (always applied)
  + standards/ai-usage/        ← tool-specific constraints
  + instructions/role-based/   ← persona overlay
  + instructions/task-based/   ← task-specific behavior
  + instructions/product/      ← division + product context  ← UPDATED
  + skills/                    ← reusable procedures (opt-in)
  + schemas/                   ← output validation (opt-in)
```

---

### F-06 — Bundle Format Is Not Machine-Readable (Minor)

**Location:** `bundles/claude/bundle.md`, `bundles/copilot/bundle.md`, etc.
**Issue:** Bundle files use markdown bullet lists to express which files to include, with `<product>` as a literal placeholder. This format can't be programmatically assembled without parsing prose. All four bundles are nearly identical, differing only in the AI-usage standard reference.
**Recommendation:** Convert bundles to YAML (or a structured markdown front-matter block) so that tooling can assemble prompts automatically:

```yaml
---
name: bundle-claude
version: 0.1.0
status: draft
model: claude
---
includes:
  required:
    - instructions/general/instruction.md
    - instructions/general/safety-and-compliance.md
    - standards/ai-usage/claude-code.md
    - standards/ai-usage/compliance-guardrails.md
  conditional:
    - path: instructions/product/${product}/*.md
      when: product is set
  optional:
    - skills/**
    - schemas/json/**
```

---

### F-07 — Instruction Files Lack Structural Completeness (Major)

**Location:** `instructions/general/`, `instructions/role-based/`, `instructions/task-based/`
**Issue:** The evaluator's four structural-completeness criteria (what to do, what never to do, edge-case handling, output format) are not consistently addressed. For example:

- `writing-style.md` has 3 bullet points and no edge-case guidance or "do not" directives.
- `output-formats.md` lists 4 default sections but doesn't define when each applies.
- `role-software-engineering.md` is a single sentence.
- `task-code-review.md` is a single sentence that defers to a schema but gives no behavioral guidance.

**Recommendation:** Adopt a consistent template for all instruction files. Each should address:

1. **Purpose** — one sentence on when this instruction applies
2. **Do** — the agent's expected behaviors (use "prefer," "default to")
3. **Do not** — explicit prohibitions (use "avoid," "never")
4. **Edge cases** — how to handle ambiguity, missing context, or conflicting inputs
5. **Output** — expected format, schema reference if applicable

---

### F-08 — Skill Template Needs an "Applicability" Field (Minor)

**Location:** `skills/` directory
**Issue:** Skills have no way to declare which divisions, products, or roles they apply to. A team browsing `skills/coding/python.md` can't tell if it's meant for all Python work or just embedded Python on SoC platforms.
**Recommendation:** Add `applicability` to the skill front-matter schema:

```yaml
---
name: coding-python
version: 0.1.0
status: stub
applicability:
  divisions: [all]
  roles: [software-engineering, devops]
  platforms: [gcp, aws, embedded-soc]
---
```

---

### F-09 — Compliance Control Structure Is Strong but Incomplete (Minor)

**Location:** `compliance/control-library/controls/`
**Issue:** Controls use a good structure (Control statement → Implementation guidance → Evidence → Agent guardrails) and have a well-designed ID scheme (CL-DOMAIN-NNN). However, most controls are stubs, and the "Agent guardrails" section — which is the most unique and valuable part of this catalog — is empty in all but one control (CL-PRIV-002).
**Recommendation:** Prioritize filling the "Agent guardrails" section across all controls, as this is the bridge between traditional compliance and AI-specific behavior. This is what makes this catalog more than a generic GRC tool.

---

### F-10 — Patterns Directory Is Underutilized (Minor)

**Location:** `instructions/patterns/`
**Issue:** Only one pattern exists (`tool-use.md`), and it's well-written. Patterns are a powerful concept for standardizing agent behavior across tasks and products, but the directory appears under-invested.
**Recommendation:** Add patterns for common agent behaviors. Candidates:

- `chain-of-thought.md` — when and how to use step-by-step reasoning
- `ask-before-acting.md` — confirmation flow for destructive or ambiguous operations
- `cite-sources.md` — how to attribute information and link to evidence
- `error-handling.md` — how the agent should respond to failures or unexpected inputs
- `context-gathering.md` — read-first strategy for multi-file or multi-system tasks

---

### F-11 — No `.gitignore` or `.editorconfig` (Minor)

**Location:** Repo root
**Issue:** There's a `.DS_Store` file committed, and no `.gitignore` or `.editorconfig` to enforce consistent formatting across contributors.
**Recommendation:** Add a `.gitignore` (exclude `.DS_Store`, `__pycache__/`, `*.pyc`, `node_modules/`) and an `.editorconfig` specifying UTF-8, LF line endings, 2-space indent for YAML/JSON, and trailing-newline insertion.

---

## Recommendations Summary (Prioritized)

| Priority | Finding | Effort | Impact |
|----------|---------|--------|--------|
| P0 | F-02: Fill priority content (top 5 skills + 5 standards) | Medium | High — unblocks team adoption |
| P0 | F-01: Settle terminology, add GLOSSARY.md | Low | High — eliminates confusion |
| P1 | F-04: Create catalog.yaml manifest and finish generate_catalog.py | Medium | High — enables discoverability |
| P1 | F-07: Apply consistent template to all instruction files | Medium | High — improves instruction quality |
| P1 | F-03: Fix front-matter gaps across mappings and templates | Low | Medium — unblocks validation |
| P1 | F-09: Fill "Agent guardrails" in all controls | Medium | High — the catalog's differentiator |
| P2 | F-05: Add division-level defaults | Low | Medium — clarifies hierarchy |
| P2 | F-06: Convert bundles to YAML | Low | Medium — enables automation |
| P2 | F-10: Add 3–5 more patterns | Low | Medium — standardizes behavior |
| P3 | F-08: Add applicability tags to skills | Low | Low-Medium — helps filtering |
| P3 | F-11: Add .gitignore and .editorconfig | Low | Low — hygiene |

---

## What's Working Well

These strengths should be preserved and built upon:

1. **Composition model** — The layered architecture (general → role → task → product) with "most specific wins" conflict resolution is a well-proven pattern.
2. **RFC 2119 discipline** — Restricting MUST/MUST NOT to `standards/` and `compliance/` while using plain language in `instructions/` and `skills/` is a smart boundary.
3. **Compliance control structure** — The CL-DOMAIN-NNN ID scheme, four-section format, and cross-reference links to framework mappings are professional-grade.
4. **Tool-use pattern** — The one completed pattern is a model for what the rest should look like: clear steps, instruction snippets, and anti-patterns.
5. **Repo validator** — Having automated validation from day one is excellent; it just needs to be extended to cover the new recommendations.
6. **Governance docs** — CONTRIBUTING, GOVERNANCE, VERSIONING, and SECURITY are all present, coherent, and appropriately scoped.
7. **Schema-driven outputs** — The JSON Schemas for structured outputs (code review, RCA, DPIA, TARA) enforce consistency and enable validation.

---

## Next Steps

1. Review and accept/modify the terminology recommendations (F-01).
2. Identify the 5 highest-demand skills and 5 highest-demand standards across your 3 divisions and fill them first (F-02).
3. Decide on the division hierarchy approach (F-05, Option A vs. B).
4. Build the catalog manifest and auto-generation tooling (F-04).
5. Schedule a follow-up evaluation after the P0 and P1 items are addressed.
