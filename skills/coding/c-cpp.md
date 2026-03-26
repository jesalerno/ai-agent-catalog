---
name: coding-c-cpp
version: 1.0.0
status: draft
---

# C and C++ Coding

Deliver correct, standards-compliant C and C++ code for general-purpose,
embedded, systems, and safety-critical targets. This skill governs how the
agent approaches a C/C++ task from first principles through to verified
delivery: what to ask, where to look, how to execute, and what to report.

## Purpose

Ensure every C/C++ task begins with the right assumptions confirmed, uses
authoritative sources rather than recalled knowledge, produces code that
compiles clean with warnings-as-errors and passes static analysis, and leaves
an auditable record of what was built and verified.

## Inputs

- **Task description** — the change, feature, or bug fix to implement.
- **Project configuration** — the answers to the clarifying questions in
  Step 2. Until confirmed, use the defaults from the table below.
- **Existing codebase** — source files, headers, build scripts,
  `.clang-tidy`, `.clang-format`, and any named coding standard in force.

### Default assumptions (state and ask for correction at task start)

| Parameter | Default |
|---|---|
| C++ standard | C++23 (ISO/IEC 14882:2024); fall back to C++20 if compiler lacks full C++23 support |
| Compiler | Clang 18+ or GCC 14+; MSVC 19.38+ on Windows |
| Compiler flags — debug/test | `-std=c++23 -Wall -Wextra -Wpedantic -Werror -fsanitize=address,undefined` |
| Compiler flags — release | `-std=c++23 -Wall -Wextra -Wpedantic -Werror -O2 -DNDEBUG` |
| Build system | CMake 3.28+ |
| Static analysis / linter | clang-tidy 21+ with `cppcoreguidelines-*`, `bugprone-*`, `performance-*`, `readability-*`, `modernize-*` |
| Formatter | clang-format 21+, LLVM style unless project provides `.clang-format` |
| Test framework | Google Test (gtest) 1.14+ or Catch2 3.x |
| Coverage tool | `gcov` (GCC) or `llvm-cov` (Clang), 70% minimum |
| Exceptions | Enabled unless project sets `-fno-exceptions` |
| RTTI | Enabled unless project sets `-fno-rtti` |
| Package manager | vcpkg or Conan |

## Constraints

- Do not use training-data recall as the primary source for standard library
  APIs, compiler flags, or named coding standard rules. Fetch from authoritative
  sources and cite inline (see Step 4).
- Do not implement code that requires a deviation from a mandatory rule until
  deviation approval has been confirmed (see Deviation process below).
- If tools (clang-tidy, clang-format, sanitizers) cannot be run in the current
  environment, provide the exact commands and expected output so the user can
  run them.
- Follow the rules in `standards/coding/c-cpp.md` at all times. If a named
  coding standard is in force, also apply the appropriate overlay:
  `standards/coding/c-cpp-misra.md` or `standards/coding/c-cpp-autosar.md`.

## Steps

### 1. Restate the problem

Summarise the task in 2–4 sentences. State the assumed C++ standard version,
compiler toolchain, platform/OS, and application domain (embedded, systems,
safety-critical, general-purpose). Flag any aspects that are ambiguous.

### 2. Ask clarifying questions

Ask only questions whose answers are not clear from the task description or
existing project files. Cover:

- C++ standard version in force (C++17 / C++20 / C++23)?
- Compiler and version (GCC, Clang, MSVC)?
- Build system (CMake, Make, Bazel)?
- Exceptions enabled or disabled (`-fno-exceptions`)?
- RTTI enabled or disabled (`-fno-rtti`)?
- Existing linter/formatter config (`.clang-tidy`, `.clang-format`)?
- Test framework in use (Google Test / Catch2 / other)?
- Any named coding standard in force (MISRA C++:2023, AUTOSAR C++14)?
- Deployment target (hosted OS, bare-metal, RTOS)?
- Safety integrity level, if any (ASIL, SIL)?

### 3. Plan

Produce a numbered TODO checklist covering implementation, test additions,
documentation updates, and verification steps. For safety-critical tasks,
include a step to confirm deviation approval before implementing any rule
relaxation.

### 4. Research

Before implementing, fetch from authoritative sources:

- **Standard library APIs:** [cppreference.com](https://en.cppreference.com) —
  cite the specific header, symbol, and standard version in which it first
  appeared.
- **C++ Core Guidelines rules:** fetch the current text from
  [isocpp.github.io/CppCoreGuidelines](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines)
  and cite the rule identifier (e.g., R.10, ES.49) inline in code comments.
  The Guidelines are a living document — do not rely on recalled content.
- **Named coding standard rules (MISRA, AUTOSAR):** fetch the current published
  version before applying any rule and cite the rule number and version inline.
  Do not rely on recalled rule content.
- **Third-party dependencies:** check [github.com/advisories](https://github.com/advisories)
  for known vulnerabilities before recommending or adding any C/C++ library.
  Verify the library's license, maintenance status, and safety-certifiability
  claims for the project's safety level.
- If a fetched source conflicts with recalled knowledge, flag the conflict,
  present both sources with citations, and defer to the fetched source.

### 5. Implement

Apply the minimal diff that satisfies the task. Follow all rules in
`standards/coding/c-cpp.md` and any active named-standard overlay. Cite the
applicable Core Guideline rule identifier in inline comments for any non-obvious
decision.

### 6. Verify

Run the full verification sequence in order. If any step cannot be run, provide
the exact command and expected output:

1. **Compile with warnings-as-errors** — zero warnings or errors.
2. **clang-tidy** — zero violations for the configured check set.
3. **clang-format --dry-run** — zero reformatting required.
4. **Sanitizer build** — zero errors from AddressSanitizer and
   UndefinedBehaviorSanitizer (`-fsanitize=address,undefined`).
5. **Test suite with coverage** — all tests pass; overall and modified-file
   coverage both exceed 70%.

### 7. Report

Summarise:
- What changed and why.
- How each verification step was completed (or what command the user must run).
- Any remaining risks or open questions.
- The updated TODO checklist with completed items marked.
- Any open deviations awaiting approval, with the rule identifier, file
  location, and justification.

## Deviation process

When a task requires departing from a mandatory rule in `standards/coding/c-cpp.md`
or an active named-standard overlay:

1. Identify the specific rule by its identifier and standard version.
2. Do not implement the affected code until approval is confirmed.
3. Once approved, document the deviation inline at the point of deviation:

   ```cpp
   // DEVIATION: [Standard] Rule [ID] — [Brief rule description]
   // Justification: [Why the deviation is necessary]
   // Approved by: [Software Engineering Lead] / [Software Product Manager]
   // Ticket: [tracking reference]
   ```

4. Flag the open deviation in Step 7 if approval is still pending.

## Related assets

- `standards/coding/c-cpp.md` — core C/C++ coding rules (always active)
- `standards/coding/c-cpp-misra.md` — MISRA C++:2023 overlay (activate when
  project adopts MISRA C++:2023)
- `standards/coding/c-cpp-autosar.md` — AUTOSAR C++14 overlay (activate when
  project adopts AUTOSAR C++14)
