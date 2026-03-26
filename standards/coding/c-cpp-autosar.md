---
name: std-coding-c-cpp-autosar
version: 1.0.0
status: draft
---

# C++ Coding Standard — AUTOSAR C++14 Overlay

Enforceable rules that extend `standards/coding/c-cpp.md` when a project
adopts the AUTOSAR C++14 Coding Guidelines
([autosar.org](https://www.autosar.org)). Activate this overlay in addition to
the base standard; do not use it as a replacement. Where this overlay conflicts
with the base standard, this overlay takes precedence.

AUTOSAR C++14 targets C++14 for automotive safety-critical software. Projects
using this overlay are typically subject to ISO 26262 functional safety
requirements.

## Requirements

### Rule Enforcement

- All AUTOSAR C++14 **Required** rules MUST be enforced with zero violations.
- The agent MUST cite the AUTOSAR rule identifier (e.g., A5-1-1) for every
  relevant finding or suggestion. Rule identifiers MUST be verified from the
  current published version; do not rely on training-data recall.
- clang-tidy includes a subset of AUTOSAR checks in the `autosar-*` group.
  The agent MUST document which AUTOSAR C++14 rules are not covered by the
  project's configured static analysis tooling and flag those rules for manual
  review.

### Language Version Constraint

- Projects under AUTOSAR C++14 MUST target C++14 (`-std=c++14`), not C++17,
  C++20, or C++23, regardless of the base standard's default. The base
  standard's C++23 default is overridden by this overlay for AUTOSAR projects.
- C++14 features not permitted by AUTOSAR C++14 MUST NOT be used even if the
  compiler supports them.

### Deviation Process

When a departure from any AUTOSAR C++14 Required rule is necessary:

- The agent MUST identify the specific AUTOSAR C++14 rule by its identifier and
  the published version of the guidelines.
- The agent MUST NOT implement code requiring a deviation until approval has
  been granted by the software engineering lead and the software product
  manager.
- Once approved, the agent MUST document the deviation inline at the point of
  deviation:

  ```cpp
  // DEVIATION: AUTOSAR C++14 Rule [ID] — [Brief rule description]
  // Justification: [Why the deviation is necessary]
  // Approved by: [Software Engineering Lead] / [Software Product Manager]
  // Ticket: [tracking reference]
  ```

- The agent MUST flag any open deviation (approval still pending) in the
  verification report and halt implementation of the affected code.

## Related assets

- `standards/coding/c-cpp.md` — base standard; always active alongside this
  overlay
- `skills/coding/c-cpp.md` — the procedural skill that applies both files
- `compliance/control-library/mappings/iso-26262.md` — ISO 26262 functional
  safety mapping relevant to most AUTOSAR projects
