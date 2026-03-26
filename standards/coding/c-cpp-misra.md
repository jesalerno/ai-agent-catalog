---
name: std-coding-c-cpp-misra
version: 1.0.0
status: draft
---

# C++ Coding Standard — MISRA C++:2023 Overlay

Enforceable rules that extend `standards/coding/c-cpp.md` when a project
adopts MISRA C++:2023 ([misra.org.uk](https://www.misra.org.uk)). Activate
this overlay in addition to the base standard; do not use it as a replacement.
Where this overlay conflicts with the base standard, this overlay takes
precedence.

MISRA C++:2023 targets C++17 and supersedes MISRA C++:2008.

## Requirements

### Rule Enforcement

- All MISRA C++:2023 **Required** rules MUST be enforced with zero violations.
- All MISRA C++:2023 **Advisory** rules SHOULD be enforced. Any unenforced
  Advisory rule MUST be documented as a deviation per the deviation process
  below.
- The agent MUST cite the MISRA C++:2023 rule identifier for every
  MISRA-related finding or suggestion. Rule identifiers MUST be verified from
  the published standard; the format `Rule M-N.N` is illustrative only — use
  the exact identifiers from the published MISRA C++:2023 standard.

### Tooling

- clang-tidy's `misra-cpp2008-*` checks are NOT sufficient for MISRA C++:2023
  compliance. A MISRA-certified static analysis tool MUST be used for formal
  compliance claims. Acceptable tools include Polyspace, PC-lint Plus, and
  Parasoft C/C++test.
- The agent MUST document which MISRA C++:2023 rules are not covered by the
  project's configured static analysis tooling and flag those rules for manual
  review.

### Deviation Process

When a departure from any MISRA C++:2023 Required or Advisory rule is
necessary:

- The agent MUST identify the specific MISRA C++:2023 rule by its identifier
  and the version of the standard.
- The agent MUST NOT implement code requiring a deviation until approval has
  been granted by the software engineering lead and the software product
  manager.
- Once approved, the agent MUST document the deviation inline at the point of
  deviation:

  ```cpp
  // DEVIATION: MISRA C++:2023 Rule [ID] — [Brief rule description]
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
