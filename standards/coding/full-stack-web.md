---
name: std-coding-full-stack-web
version: 1.0.0
status: draft
---

# Full-Stack Web Coding Standard

Cross-cutting enforceable rules for full-stack web projects spanning
TypeScript/JavaScript, Go, and Python backends. This standard applies in
addition to each language-specific standard; it is not a replacement.

Load alongside:
- `standards/coding/typescript-javascript.md` — TypeScript/JavaScript rules
- `standards/coding/go.md` — Go rules
- `standards/coding/python-web.md` + `standards/coding/python.md` — Python web rules

The companion procedural skill is `skills/coding/full-stack-web.md`.

## Requirements

### Version Targeting

- The agent MUST state its assumed runtime versions at the start of every task
  and ask for correction if they differ from the project's configuration.
- Features, APIs, or syntax unavailable in the project's declared runtime
  version MUST NOT be used without explicitly flagging the incompatibility and
  offering a compatible alternative.
- Superseded APIs and patterns MUST be flagged when the project uses the newer
  paradigm (e.g., Pages Router patterns in an App Router project,
  `componentWillMount` in React 18+, CommonJS `require` in an ESM project).
  The replacement MUST be cited and a migration path offered.
- When adding any dependency, the agent MUST verify that the package supports
  the project's declared Node.js or runtime version range.

### Type Safety

- All new TypeScript code MUST compile with zero errors under `strict: true`.
  `// @ts-ignore` MUST NOT be introduced. `// @ts-expect-error` is permitted
  only to suppress a known upstream type-library bug and MUST include an inline
  comment citing the specific issue.
- Zod (or equivalent runtime validation) MUST be used at all trust boundaries:
  API request bodies, environment variable parsing, external API responses, and
  user inputs.

### Security

- OWASP Top 10 mitigations MUST be applied by default. For each vulnerability
  class, the following control is the minimum:

  | Vulnerability | Required control |
  |---|---|
  | Injection (SQL, command, template) | Parameterized queries or prepared statements; string concatenation for queries is prohibited |
  | Broken authentication | Standard session/JWT libraries; custom cryptographic token schemes are prohibited |
  | XSS | React JSX escapes by default; `dangerouslySetInnerHTML` MUST NOT be used without explicit sanitization |
  | CSRF | SameSite cookies + CSRF token for state-mutating form submissions |
  | Sensitive data exposure | Secrets, tokens, passwords, and PII MUST NOT be logged; HTTPS MUST be enforced |
  | Insecure direct object reference | Authorization MUST be validated on every resource access, not just authentication |
  | Security misconfiguration | Secrets and `.env` files MUST NOT be committed to version control |

- Secrets MUST NOT be placed in source code, log output, or error messages.
  Secrets MUST be injected at runtime via environment variables or a secrets
  manager.
- `Content-Security-Policy` (including a `frame-ancestors` directive),
  `Strict-Transport-Security`, `X-Content-Type-Options`, and `X-Frame-Options`
  (for legacy clients) MUST be set on all server responses.
- All user inputs MUST be validated and sanitized on the server side, regardless
  of client-side validation.

### API Design

- New REST APIs MUST follow resource-oriented design (nouns, not verbs) and use
  standard HTTP methods and status codes correctly.
- All public APIs MUST have an OpenAPI 3.x specification. FastAPI generates
  this automatically; Go and Node.js APIs MUST use a code-first or spec-first
  OpenAPI tool.
- Breaking changes to an API contract MUST be versioned (`/v1/`, `/v2/`).
  Breaking changes to an existing versioned route MUST NOT be introduced
  without user approval.
- All API endpoints MUST return consistent error envelopes. Every error
  response MUST include at minimum: `code` (machine-readable string), `message`
  (human-readable string), and `details` (optional structured context).

### Definition of Done — Security

- `npm audit --audit-level=moderate` (or `pnpm audit`) MUST be run and confirm
  zero moderate-or-higher vulnerabilities before completing the task.
- For Go modules, `govulncheck ./...` MUST be run and confirm zero known
  vulnerabilities.
- For Python backends, `pip-audit` MUST be run per the Python standard.
- Development dependencies (e.g., `@types/*`, test frameworks, dev servers)
  MUST NOT be placed in the production dependency list (`dependencies` vs
  `devDependencies` in `package.json`).
- All environment variables MUST be documented in `.env.example` with
  descriptions and example values. `.env` and `.env.local` MUST be verified to
  be in `.gitignore`.

### Definition of Done — Tests and Coverage

**TypeScript / JavaScript:**
- Unit and component tests MUST use Vitest 4+.
- E2E tests MUST use Playwright.
- React component tests MUST use `@testing-library/react`. Tests MUST query by
  accessible roles and labels; class names and test IDs are a fallback only.
- Coverage MUST exceed 70% for all modified non-test source files, excluding
  generated files (e.g., sqlc output, Prisma client), configuration files, and
  type-declaration-only files.
- If the project has zero test coverage, a test suite MUST be proposed before
  adding new features or significant implementation.
- Tests SHOULD cover the happy path, at least one error path, and boundary
  conditions.

**Go:**
- Tests MUST use the standard library `testing` package. `testify` MAY be used
  for assertions.
- HTTP handlers MUST be tested using `net/http/httptest`.
- Coverage MUST exceed 70% for all modified non-generated source files.

**Python:**
- pytest with 70% minimum coverage per the Python standard.

### Definition of Done — Documentation

- All public API endpoints MUST have an OpenAPI 3.x description including:
  summary, description, request body schema, response schemas for all status
  codes, and authentication requirements.
- All public Go functions and types MUST have godoc comments (full sentence
  starting with the identifier name).
- All public TypeScript functions, classes, and types MUST have JSDoc comments
  with `@param`, `@returns`, and `@throws` annotations where applicable.
- The project `README.md` MUST include local development setup, environment
  variable reference (pointing to `.env.example`), and the full
  test/lint/build command sequence.
- `CHANGELOG.md` MUST be updated (if present) for any user-facing change.

### Definition of Done — Lint and Formatting

**TypeScript / JavaScript:**
- ESLint 10+ (flat config) MUST be run with zero violations:
  `eslint --max-warnings 0 .`
- The project formatter MUST be run and confirm no changes are needed. Prettier
  and Biome MUST NOT be mixed in the same project.

**Go:**
- `gofmt -l .` MUST be run and confirm no files are reformatted.
- `go vet ./...` MUST be run and confirm zero findings.
- `golangci-lint run` (v2+) MUST be run and confirm zero violations.
  Minimum linters: `staticcheck`, `gosec`, `errcheck`, `govet`, `revive`.

**Python:**
- Ruff lint and format, mypy strict, per the Python standard.

### Safety and Correctness

- Plaintext passwords MUST NOT be stored. Use bcrypt, Argon2id, or scrypt via
  a well-audited library.
- Stack traces and internal error details MUST NOT be exposed in API responses
  in production. Error responses MUST be structured and opaque to callers.
- File uploads MUST be validated: check file type by MIME type (not just
  extension), enforce a maximum file size, and store uploaded files outside the
  web root or in object storage — not on the local filesystem.
- `eval()`, `Function()`, or `exec()` MUST NOT be used with user-supplied input
  in any language.
- Rate limiting MUST be applied to all authentication endpoints and to all
  write, action, and resource-intensive endpoints.
- CORS MUST be enabled only for trusted origins. Wildcard `*` CORS is
  prohibited on APIs that handle authenticated sessions.

### Project File Structure — Monorepo Layout

For full-stack projects in a single repository, the following structure MUST
be used:

```
project-root/
├── apps/
│   ├── web/                   # Next.js / React frontend
│   │   ├── src/
│   │   │   ├── app/           # Next.js App Router: pages and layouts
│   │   │   ├── components/    # React components (co-located tests)
│   │   │   ├── hooks/         # Custom React hooks
│   │   │   ├── lib/           # Shared utilities (non-component)
│   │   │   └── types/         # TypeScript type declarations
│   │   ├── public/
│   │   ├── tests/
│   │   │   └── e2e/           # Playwright E2E tests
│   │   ├── .env.example
│   │   ├── next.config.ts
│   │   ├── tsconfig.json
│   │   └── package.json
│   │
│   └── api/                   # Go or Python backend
│       ├── cmd/
│       │   └── server/
│       │       └── main.go    # Entry point (Go)
│       ├── internal/
│       │   ├── handler/       # HTTP handlers
│       │   ├── service/       # Business logic
│       │   ├── repository/    # Data access layer
│       │   └── model/         # Domain types
│       ├── migrations/        # Database migration files
│       ├── .env.example
│       ├── go.mod             # (Go) or pyproject.toml (Python)
│       └── Dockerfile
│
├── packages/
│   └── shared-types/          # Shared TypeScript types (API contracts)
│       ├── src/
│       └── package.json
│
├── docker-compose.yml
├── pnpm-workspace.yaml
├── .github/
│   └── workflows/
│       ├── ci-frontend.yml
│       └── ci-backend.yml
└── README.md
```

### Project File Structure — Standalone Frontend Layout

For a Vite SPA or Next.js project without a monorepo, the following structure
MUST be used:

```
project-root/
├── src/
│   ├── app/                   # Next.js App Router, or top-level routes
│   ├── components/            # UI components (PascalCase.tsx)
│   │   └── __tests__/         # Vitest unit/component tests
│   ├── hooks/                 # Custom React hooks (use-*.ts)
│   ├── lib/                   # Pure utility functions (no React)
│   ├── services/              # API client functions (camelCase.ts)
│   ├── store/                 # Global state (Zustand / Jotai)
│   ├── types/                 # Shared TypeScript interfaces and types
│   └── main.tsx               # Application entry point
├── tests/
│   └── e2e/                   # Playwright E2E tests
├── public/
├── .env.example
├── eslint.config.js           # ESLint flat config (or biome.json)
├── vitest.config.ts
├── playwright.config.ts
├── tsconfig.json
├── vite.config.ts             # (or next.config.ts)
└── package.json
```

### Project File Structure — Standalone Go API Layout

For a standalone Go API project, the following structure MUST be used:

```
project-root/
├── cmd/
│   └── server/
│       └── main.go            # Entry point only; no business logic
├── internal/
│   ├── config/                # Config struct and environment loading
│   ├── handler/               # HTTP handlers (one file per resource group)
│   ├── middleware/            # HTTP middleware (auth, logging, recovery)
│   ├── service/               # Business logic interfaces and implementations
│   ├── repository/            # Database access (sqlc-generated or manual)
│   └── model/                 # Domain types (not tied to HTTP or DB layer)
├── migrations/                # SQL migration files (numbered: 001_create_users.sql)
├── queries/                   # sqlc .sql query files (if using sqlc)
├── sqlc.yaml                  # sqlc configuration (if using sqlc)
├── .env.example
├── .golangci.yml
├── Dockerfile
├── go.mod
├── go.sum
└── README.md
```

### Project File Structure — Mandatory Root-Level Files

The following files MUST exist and be non-empty before completing any new
project setup:

| File | Required content |
|---|---|
| `README.md` | Project name, one-paragraph description, prerequisites, local setup instructions, and the full test/lint/build command sequence |
| `.env.example` | All required environment variables with descriptions and non-secret example values |
| `.gitignore` | MUST include: `.env`, `.env.local`, `node_modules/`, `dist/`, `build/`, `.next/`, `*.log`, coverage output directories |
| `LICENSE` | MUST be present for any publicly distributed project |
| `docker-compose.yml` | MUST be present for any project with external service dependencies (database, cache, queue) |

### Project File Structure — Prohibited Files in New Projects

The following files MUST NOT exist in new projects:

| File | Reason | Replacement |
|---|---|---|
| `.eslintrc.*` / `.eslintrc.js` | Removed in ESLint v10 | `eslint.config.js` (flat config) |
| `webpack.config.js` | Superseded for most use cases | `vite.config.ts` or Next.js Turbopack |
| `babel.config.js` | Superseded for TypeScript | TypeScript compiler + Vite/esbuild |
| `.env` committed to git | Security violation | `.env.example` (committed) + `.env` (gitignored) |
| `any` in TypeScript interfaces | Disables type safety | Specific types, `unknown`, or generic parameters |
| `interface{}` / `any` in Go | Reduces type safety | Specific types or generics |

**Exception:** Legacy config files MUST NOT be removed from existing projects
unless the user explicitly requests migration. Their presence MUST be flagged
and consolidation offered.

## Related assets

- `skills/coding/full-stack-web.md` — procedural workflow that applies this standard
- `standards/coding/typescript-javascript.md` — TypeScript/JavaScript coding rules
- `standards/coding/go.md` — Go coding rules
- `standards/coding/python-web.md` — Python web backend rules
- `standards/coding/python.md` — base Python coding rules
