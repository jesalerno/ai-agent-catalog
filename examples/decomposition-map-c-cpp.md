# Decomposition Map: C/C++ Programming → Catalog Assets

This document maps the content areas of a C/C++ programming agent skills profile
to their target locations in the catalog. It follows the same pattern established
in `decomposition-map-planning-agent.md`.

## Mapping Rationale

A C/C++ skills profile mixes three content types: procedural workflows (skills),
enforceable coding rules (standards), and named-standard overlays (separate
standards composable on top of the base). Separating them allows teams to adopt
the core C/C++ standard universally and layer the MISRA or AUTOSAR overlays
only where required.

## Content-to-Asset Map

| Content area | Content type | Target path | Asset name | Status |
|---|---|---|---|---|
| Default Workflow, Source Discipline, and Defaults | Skill (procedure) | `skills/coding/c-cpp.md` | `coding-c-cpp` | **Done** |
| Version Targeting, Language Compliance, Definition of Done, Coding Rules, and Safety | Standard (rules) | `standards/coding/c-cpp.md` | `std-coding-c-cpp` | **Done** |
| MISRA C++:2023 | Standard (rules, conditional) | `standards/coding/c-cpp-misra.md` | `std-coding-c-cpp-misra` | **Done** |
| AUTOSAR C++14 and Deviation Process | Standard (rules, conditional) | `standards/coding/c-cpp-autosar.md` | `std-coding-c-cpp-autosar` | **Done** |
| Definitions | Glossary entries | `GLOSSARY.md` (append) | — | **Done** |

## Key Decisions

**Why Source Discipline becomes part of the skill, not the standard.** It
describes a *research procedure* — fetch from cppreference, cite the rule
identifier, check the advisory database. The procedural steps belong in the
skill. The obligation to cite authoritative sources at all is a standard rule
and is captured as such in `standards/coding/c-cpp.md`.

**Why the Default Workflow and Source Discipline are combined in one skill.**
Both describe how the agent *operates* during a task: one covers the research
discipline, the other covers the execution sequence. They are parts of the same
procedural workflow.

**Why MISRA C++:2023 and AUTOSAR C++14 are separate files.** They are named
standards that a given project either adopts or does not. Keeping them as
separate, composable overlays means teams that use only the base C++ standard do
not load irrelevant rules. The deviation process is included in
`c-cpp-autosar.md` because deviations arise in the context of named-standard
projects; general projects use the same process without the formal paperwork.

**Why the Defaults land in the skill, not the standard.** Default assumptions
are informative context that the agent states and asks the user to correct —
they are inputs to the workflow, not enforceable rules.
