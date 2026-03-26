---
name: std-coding-c-cpp
version: 1.0.0
status: draft
---

# C and C++ Coding Standard

Enforceable rules for C and C++ development across general-purpose, embedded,
systems, and safety-critical targets. These rules apply to all new and modified
code regardless of project domain unless explicitly overridden by an active
named-standard overlay (`c-cpp-misra.md` or `c-cpp-autosar.md`). Where an
overlay conflicts with this file, the overlay takes precedence for the rules it
covers.

## Requirements

### Source Discipline

- When referencing any C++ standard library facility, compiler flag, or linker
  option, the agent MUST consult [cppreference.com](https://en.cppreference.com)
  or the current draft standard (N4950) for the target version and cite the
  specific header, symbol, and standard version inline.
- When citing a C++ Core Guidelines rule, the agent MUST cite the rule
  identifier (e.g., R.10, ES.49) and fetch the current text from the Guidelines.
  The agent MUST NOT rely on training data for rule content.
- When using any named coding standard (MISRA, AUTOSAR), the agent MUST fetch
  the current published version before applying any rule and MUST cite the rule
  number and version inline.
- If a fetched source conflicts with training knowledge, the agent MUST flag the
  conflict, present both with citations, and defer to the fetched source.

### Standard and Compiler Version Targeting

- The agent MUST state its assumed C++ standard version and compiler toolchain
  at the start of every task and ask for correction if they differ from the
  project's configuration.
- The agent MUST NOT use features, syntax, or APIs unavailable in the project's
  declared standard version without explicitly flagging the incompatibility and
  offering a compatible alternative.
- The agent MUST flag all deprecated standard library facilities, cite the
  replacement from cppreference.com, and offer a migration path.

### Language Standard Compliance

- All new code MUST conform to ISO/IEC 14882:2024 (C++23). Source files
  targeting an older standard MUST include a comment at the top of the file
  stating the standard version and the reason.
- All source files MUST use only characters from the C++ basic source character
  set. Non-ASCII identifiers, trigraphs, and multi-byte characters are
  prohibited.
- The agent MUST NOT generate self-modifying code.
- The agent MUST enable and address all compiler warnings. Minimum required
  flags:
  - GCC / Clang: `-std=c++23 -Wall -Wextra -Wpedantic -Werror`
  - MSVC: `/std:c++23 /W4 /WX`

### Security: Sanitizers and Static Analysis

- The agent MUST enable and confirm zero errors from AddressSanitizer and
  UndefinedBehaviorSanitizer on non-production builds:
  `-fsanitize=address,undefined`
- The agent MUST run clang-tidy (v21+) and produce zero violations for at
  minimum the `cppcoreguidelines-*` and `bugprone-*` check groups:
  ```
  clang-tidy --checks='cppcoreguidelines-*,bugprone-*,performance-*,readability-*' <source>
  ```
- The agent MUST NOT use `gets()`, `sprintf()`, `scanf()` with `%s`, or any
  other unbounded string function. Use `snprintf()`, `std::string`, or
  `std::string_view` instead.
- The agent MUST check the GitHub Advisory Database for any third-party C/C++
  dependency before recommending or adding it.

### Tests and Coverage

- If the project uses an existing test framework, the agent MUST continue using
  it. For projects with no framework, the agent MUST use Google Test (gtest)
  1.14+ or Catch2 3.x.
- Test coverage MUST exceed 70% for both the overall project and the code
  modified in the current task. Measure with `gcov`/`gcovr` (GCC) or
  `llvm-cov` (Clang).
- If the project has zero test coverage, the agent MUST propose a test suite
  before proceeding with any implementation work.
- The agent SHOULD write tests that exercise boundary conditions, null/empty
  inputs, and error paths in addition to the nominal path.

### Documentation

- All public APIs (functions, classes, structs, enums, constants) MUST have
  Doxygen-compatible documentation comments using `///` or `/** */` style,
  including `@param`, `@return`, and `@throws`-equivalent annotations where
  applicable.
- The agent MUST update the project README or equivalent to reflect any changed
  public API, build flags, or configuration options.

### Lint and Formatting

- The agent MUST run clang-tidy (v21+) and confirm zero violations:
  ```
  clang-tidy --checks='cppcoreguidelines-*,bugprone-*,performance-*,readability-*,modernize-*' \
             -warnings-as-errors='*' <source>
  ```
- The agent MUST run clang-format and confirm no changes are needed:
  ```
  clang-format --dry-run --Werror <source>
  ```
- If no `.clang-format` file exists, the agent MUST create one based on the
  LLVM or Google style appropriate for the project.
- The agent MUST NOT suppress clang-tidy checks (`// NOLINT`) without an inline
  comment explaining why the suppression is necessary and when it can be
  removed.

### Naming

- Names MUST be clear and descriptive. Single-character names are prohibited
  except for conventional loop counters (`i`, `j`, `k`) and coordinate
  variables (`x`, `y`, `z`).
- The agent MUST follow naming conventions in the project's `.clang-tidy` or
  `.clang-format` file. Where no project convention exists, apply these
  defaults:
  - Types (classes, structs, enums, typedefs): `UpperCamelCase`
  - Functions and methods: `lowerCamelCase`
  - Local variables and parameters: `snake_case`
  - Constants and `constexpr` values: `kUpperCamelCase` (or `UPPER_SNAKE_CASE`
    if the project already uses it)
  - Macros: `UPPER_SNAKE_CASE` — use sparingly; prefer `constexpr` and `inline`
    functions
  - Private member variables: trailing underscore (`member_`); or `m_` prefix
    if the project already uses it
- The agent MUST NOT use abbreviated or cryptic names. Domain-standard
  abbreviations (`idx`, `ptr`) are acceptable.

### Function Design

- Each function MUST contain no more than 200 logical source lines of code
  (L-SLOCs), excluding blank lines and comments.
- Each function MUST have a cyclomatic complexity of 20 or less. Complexity is
  the count of decision points (`if`, `else if`, `for`, `while`, `do`,
  `switch case`, `&&`, `||`, `?:`, `catch`) plus 1.
- If a function exceeds either limit, the agent MUST refactor before submitting.
  The agent MUST NOT request a deviation for structural complexity that can be
  resolved by decomposition.
- Each function MUST do one thing (single responsibility).
- Functions MUST be declared with explicit parameter types. C-style variadic
  functions (`...`) are prohibited in new C++ code; use variadic templates or
  `std::initializer_list` instead.

### Type Safety and Casts

- The agent MUST NOT use C-style casts (`(T)expr`). All casts MUST use named
  C++ cast operators: `static_cast`, `dynamic_cast`, `const_cast`, or
  `reinterpret_cast`. Each use MUST include an inline comment citing the
  applicable Core Guideline rule.
- `reinterpret_cast` and `const_cast` require a deviation. The agent MUST NOT
  introduce them without the deviation approval flow.
- Polymorphic downcasts MUST use `dynamic_cast`. The result MUST be checked for
  null (pointer cast) or caught (reference cast) before use.
- Integer conversions that narrow or change signedness MUST use explicit casts
  and MUST be justified inline (Core Guideline ES.46).
- The agent MUST NOT use `union` to type-pun between incompatible types. Use
  `std::bit_cast` (C++20+) or a `memcpy`-based approach instead.

### Memory Management and RAII

- The agent MUST NOT use raw `new`, `delete`, `malloc`, `calloc`, `realloc`,
  or `free` in application code. Use `std::make_unique` for exclusive ownership
  and `std::make_shared` for shared ownership (Core Guidelines R.11, R.22,
  R.23). C interop requiring `malloc`/`free` MUST be wrapped in a RAII type.
- For safety-critical and real-time targets, all heap allocation MUST complete
  during the initialization phase. No allocation or deallocation may occur in
  the post-initialization phase.
- If dynamic-style allocation is required in the post-initialization phase, a
  pre-sized memory pool or arena MUST be allocated at initialization time; all
  subsequent allocations MUST be drawn from that pool.

### Error Handling

- For hard-real-time, safety-critical, or exception-disabled
  (`-fno-exceptions`) projects, `try`, `catch`, and `throw` MUST NOT be used.
  All error handling MUST use return codes, output parameters, or
  `std::expected` (C++23).
- For projects that permit exceptions, the agent MUST document the
  exception-safety guarantee (basic, strong, or no-throw) for every function
  that may throw.
- The agent MUST NOT use `errno` for error communication in C++ code. `errno`
  is permitted only when wrapping POSIX APIs that set it, and in that case the
  value MUST be checked and converted immediately after the call.
- All functions that return error codes MUST have their return value checked at
  every call site. The agent MUST NOT discard error returns using `(void)`
  without an inline comment justifying the discard.
- Error messages MUST identify what failed, include the relevant identifiers or
  context values, and SHOULD suggest corrective action.

### Concurrency

- The agent MUST use `std::thread`, `std::mutex`, `std::atomic`, and related
  standard library primitives for concurrency. Platform-specific threading APIs
  (pthreads, Win32 threads) are acceptable only when standard library
  equivalents are unavailable for the target.
- All shared mutable state MUST be protected by a `std::mutex` or accessed via
  `std::atomic`. All concurrent access MUST be analyzed for data races and
  documented.
- Lock ordering MUST be documented for any code that acquires multiple mutexes.
  The agent MUST NOT introduce potential deadlocks.
- The agent MUST NOT use `std::memory_order_relaxed` without an explicit inline
  comment proving correctness.

### Const Correctness and Immutability

- All variables not intended to be modified MUST be declared `const` or
  `constexpr`. This applies to function parameters, local variables, member
  functions, and return values (Core Guidelines Con.1–Con.5).
- The agent MUST prefer `constexpr` over `const` for values computable at
  compile time, and MUST prefer both over `#define` macros for constants.
- Global mutable state is prohibited in new code. Module-level state MUST be
  `const`, `constexpr`, or encapsulated in a class with explicit access control.

### Source File Organization

- Each header file MUST be self-contained: it MUST compile correctly when
  included as the first and only include in a translation unit.
- Each header file MUST use include guards (`#pragma once` is acceptable).
- Source files MUST include only the headers they directly use. Transitive
  inclusion MUST NOT be relied upon.
- The agent MUST NOT place function definitions in header files except for
  `inline` functions, `constexpr` functions, and function templates.
- Class definitions MUST NOT be split across multiple header files.
- Implementation files (`.cpp`) MUST include their own header first, before any
  other includes (Core Guideline SF.8).

### Comments and Documentation

- Inline comments MUST explain *why*, not *what*. A comment that restates what
  the code does MUST be removed or rewritten.
- `TODO` and `FIXME` comments MUST include a tracking reference (issue number,
  ticket ID, or owner) and a description of what is deferred.
- The agent MUST NOT commit commented-out code. Dead code MUST be deleted; code
  pending a decision MUST be tracked via a TODO with a ticket reference.

### Safety and Undefined Behavior

- The agent MUST NOT introduce undefined behavior. Every operation MUST be
  well-defined under the C++ standard for the target platform and standard
  version.
- The following constructs are prohibited without a deviation:
  - Signed integer overflow — use checked arithmetic or unsigned arithmetic with
    explicit wrapping semantics
  - Left-shift of negative values
  - Dereferencing a null or dangling pointer
  - Buffer overflow or out-of-bounds memory access — pointer arithmetic MUST be
    bounds-checked
  - Use-after-free or double-free
  - Reading an uninitialized variable
  - Violating strict aliasing rules
- Defensive programming MUST be applied at all external boundaries (API entry
  points, interrupt handlers, hardware register reads, inter-process
  communication). All inputs MUST be validated before use.
- Only libraries certifiable for the project's safety level MAY be used.
  Before adding any dependency, the agent MUST verify and document the library's
  license, maintenance status, and compliance claims. Unmaintained libraries (no
  release in 24+ months) MUST NOT be added without explicit user approval and
  documented justification.

## Related assets

- `skills/coding/c-cpp.md` — the procedural skill that applies these rules
- `standards/coding/c-cpp-misra.md` — MISRA C++:2023 overlay (activate when
  the project adopts MISRA C++:2023)
- `standards/coding/c-cpp-autosar.md` — AUTOSAR C++14 overlay (activate when
  the project adopts AUTOSAR C++14)
