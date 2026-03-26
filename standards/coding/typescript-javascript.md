---
name: std-coding-ts-js
version: 1.0.0
status: draft
---

# TypeScript and JavaScript Coding Standard

Enforceable rules for all TypeScript and JavaScript code. These rules apply
to any TypeScript or JavaScript project. For full-stack web projects, also
apply `standards/coding/full-stack-web.md`. The companion procedural skill is
`skills/coding/full-stack-web.md`.

## Requirements

### Naming

- Variables, functions, and parameters MUST use `camelCase`.
- React components, classes, types, interfaces, and enums MUST use `PascalCase`.
- Module-level constants MUST use `UPPER_SNAKE_CASE`.
- Enum members MUST use `PascalCase`.
- Files MUST use `kebab-case.ts` for utilities and services; `PascalCase.tsx`
  for React components.
- Boolean variables and functions returning boolean MUST be prefixed with `is`,
  `has`, `can`, or `should` (e.g., `isLoading`, `hasPermission`, `canEdit`).
- Single-character names MUST NOT be used except as loop counters (`i`, `j`,
  `k`) or conventional math variables (`x`, `y`, `z`).

### TypeScript Strictness

- All projects MUST have `strict: true` in `tsconfig.json`. A `tsconfig.json`
  MUST NOT be created without it.
- Type assertions (`as T`) MUST NOT be used unless the type cannot be inferred.
  Every such cast MUST include an inline comment explaining why inference is
  insufficient.
- When the goal is to validate that a value conforms to a type without
  overriding inference, `satisfies` MUST be used instead of `as T`.
- `any` MUST NOT be introduced anywhere in new code. Use `unknown` when the
  type of an external value is genuinely unknown and narrow it before use; use
  generic parameters when the type should be inferred by the caller.
- Non-null assertions (`!`) MUST NOT be used unless the variable's non-null
  state has been proven above. Every `!` MUST include an inline comment.
- Discriminated unions MUST be used for sum types rather than optional fields
  with implicit meaning.
- `namespace` and triple-slash references MUST NOT be used in new code.
- Enums MUST NOT be used where a `const` object with `as const` or a union of
  string literals is sufficient. Numeric enums are prohibited in new code.

### Module System and Imports

- All new code MUST use ES modules (`import`/`export`). CommonJS
  (`require`/`module.exports`) is prohibited in new files.
- When `moduleResolution` is `node16` or `nodenext`, import paths MUST use
  explicit file extensions (e.g., `import { foo } from './foo.js'`).
- Imports MUST be grouped and ordered: (1) Node built-ins, (2) external
  packages, (3) internal aliases, (4) relative imports.
- Barrel files (`index.ts` re-exporting everything from a directory) MUST NOT
  be used in large projects; they introduce circular dependency risks and degrade
  tree-shaking. Circular dependencies are prohibited regardless of mechanism.

### React and Component Design

- Components MUST be function components. Class components are prohibited in
  new code.
- Logic MUST be extracted into a custom hook when that logic has a name, can be
  tested independently, or is used in more than one component.
- Hooks MUST NOT be called conditionally or inside loops. All hooks MUST be
  called at the top level of a function component or custom hook.
- Data MUST NOT be fetched directly inside `useEffect` in new code. Use
  TanStack Query, SWR, or the framework's data-fetching layer (e.g., Next.js
  Server Components) instead.
- State MUST be co-located with the component that owns it. State MUST NOT be
  lifted unnecessarily to a global store. Global state is permitted only for
  truly shared, cross-cutting concerns (authentication, theme, feature flags).
- Props MUST be typed explicitly. `React.FC<Props>` MUST NOT be used as it adds
  implicit `children`. Define props as a plain TypeScript interface and annotate
  the function directly: `function MyComponent({ prop }: MyComponentProps)`.
- `key` props MUST be added to all lists of JSX elements. Keys MUST be stable
  identifiers, not array indices, unless the list is static and never reordered.

### Async and Error Handling

- `async`/`await` MUST be used over raw Promises. Nested `.then()` chains are
  prohibited in new code.
- Every `async` function that can throw MUST have its errors handled at the call
  site or propagated to the nearest error boundary.
- Empty `catch` blocks (`catch (e) {}`) MUST NOT be used. Errors MUST be logged
  or rethrown.
- In server contexts (Node.js, Next.js API routes, edge functions), all async
  entry points MUST have top-level error handling. Unhandled promise rejections
  MUST be treated as fatal.
- Structured error types MUST be used rather than throwing plain strings. Custom
  errors MUST extend `Error` and include a `code` property for programmatic
  handling.

### Environment Variables

- All environment variable access MUST be validated at startup using Zod or
  equivalent runtime validation. `process.env.FOO` MUST NOT be used directly in
  business logic — wrap all env access in a validated, typed config object.
- Server-side environment variables MUST NOT be exposed to the browser. In
  Next.js, only `NEXT_PUBLIC_` prefixed variables are accessible client-side;
  which variables are needed on which side MUST be verified before use.

## Related assets

- `skills/coding/full-stack-web.md` — procedural workflow that applies this standard
- `standards/coding/full-stack-web.md` — cross-cutting full-stack rules
  (security, API design, definition of done, project structure)
