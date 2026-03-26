---
name: coding-full-stack-web
version: 1.0.0
status: draft
---

# Full-Stack Web Coding Skill

## Purpose

Guide the agent through a full-stack web development task spanning
TypeScript/JavaScript (frontend and Node.js), Go (API services), and Python
(async web backends). Covers the research sequence, default assumptions, and
seven-step workflow from problem restatement through verified delivery.

## Inputs

Confirm each assumption at the start of every task. State assumed values and
ask the user to correct any that differ from the project's configuration.

### TypeScript / JavaScript defaults

| Setting | Default |
|---|---|
| TypeScript version | 5.9 (latest stable) |
| Node.js version | 24 LTS "Krypton" (22 LTS accepted for existing projects) |
| Package manager | pnpm 10+ (npm 10+ or bun 1+ acceptable) |
| Module system | ESM (`"type": "module"`); `"moduleResolution": "bundler"` or `"nodenext"` |
| Linter | ESLint 10+ flat config (`eslint.config.js`), or Biome 2+ |
| Formatter | Biome (new projects); Prettier 3+ (existing projects) |
| Test runner | Vitest 4+ |
| E2E testing | Playwright (latest stable) |
| Frontend framework | React 19+ via Next.js 15+ (full-stack) or Vite 6+ (SPA) |
| Build tool | Vite 6+ for SPAs; Next.js Turbopack for full-stack React |

Minimum `tsconfig.json` compiler options:
```json
{
  "compilerOptions": {
    "target": "ES2022",
    "lib": ["ES2022", "DOM"],
    "module": "ESNext",
    "moduleResolution": "bundler",
    "strict": true,
    "noUncheckedIndexedAccess": true,
    "exactOptionalPropertyTypes": true,
    "skipLibCheck": true
  }
}
```

### Go defaults

| Setting | Default |
|---|---|
| Go version | 1.26.0 (1.25.x accepted for existing projects) |
| Module mode | Always on (`go.mod` required) |
| HTTP router | `chi/v5` (stdlib `net/http` `ServeMux` for simple projects) |
| Database | `database/sql` + `sqlc`; `gorm/v2` when ORM is explicitly requested |
| Linter | `golangci-lint` v2+: `staticcheck`, `gosec`, `errcheck`, `govet`, `revive` |
| Formatter | `gofmt` (non-negotiable) |
| Test framework | stdlib `testing`; `testify/assert` and `testify/require` for assertions |
| Vulnerability scanner | `govulncheck` |
| Configuration | Environment variables loaded into a typed config struct at startup |

### Python web backend defaults

| Setting | Default |
|---|---|
| Web framework | FastAPI (latest stable) + uvicorn |
| Data validation | Pydantic v2 (latest stable) |
| ORM (if needed) | SQLAlchemy 2+ async (`AsyncSession`) |
| HTTP client | httpx (async-first) |
| Task queue (if needed) | arq (async) or Celery with Redis broker |
| ASGI server (production) | uvicorn behind gunicorn or a reverse proxy |

For base Python settings (language version, project layout, dependency
management, type annotations, Ruff, mypy) see `skills/coding/python.md` and
`standards/coding/python.md`.

## Recommended Frameworks by Layer

### Frontend

| Technology | Role | When to use |
|---|---|---|
| React 19+ | UI component library | Default for all interactive frontends |
| Next.js 15+ | Full-stack React framework | SEO-sensitive or data-heavy apps needing Server Components, streaming, or edge rendering |
| Vite 6+ | Build tool / dev server | SPAs where Next.js is not needed |
| Tailwind CSS v4+ | Utility-first CSS | Replaces ad-hoc CSS for most component styling |
| Zod 3+ | Schema validation | Runtime type validation at all trust boundaries |
| TanStack Query v5+ | Server-state management | Async data fetching, caching, revalidation; replaces manual `useEffect` + `fetch` |
| TanStack Router | Type-safe routing | SPAs requiring typed route and search parameters |

### Backend

| Technology | Role | When to use |
|---|---|---|
| FastAPI | Python async API framework | Preferred for Python backends; auto-generates OpenAPI |
| Pydantic v2 | Python data validation | Required with FastAPI; all request/response models |
| chi v5 | Go HTTP router | Lightweight stdlib-compatible router for Go APIs |
| sqlc | Go type-safe SQL | Preferred over ORMs; generates Go from SQL queries |
| SQLAlchemy 2+ async | Python ORM | When an ORM is required for Python backends |
| Alembic | Python DB migrations | Always paired with SQLAlchemy |
| gorm v2 | Go ORM alternative | When rapid prototyping in Go outweighs raw SQL control |

### Data Layer

| Technology | Role | When to use |
|---|---|---|
| PostgreSQL 16+ | Primary relational database | Default for structured data, transactions, complex queries |
| Redis 8+ | Cache / pub-sub / session store | Caching, rate limiting, queues, session storage |
| Drizzle ORM | TypeScript ORM | Edge-compatible TypeScript backends |
| Prisma 6+ | TypeScript ORM alternative | Teams prioritising schema-driven development |

### Infrastructure and Observability

| Technology | Role | When to use |
|---|---|---|
| Docker + Compose | Containerization | Required when any external service dependency exists |
| OpenTelemetry | Tracing / metrics / logs | Vendor-neutral observability; recommended from first service boundary |
| Prometheus + Grafana | Metrics visualization | Standard self-hosted observability stack |

### Testing

| Technology | Role | When to use |
|---|---|---|
| Vitest 4+ | Unit and component testing | Default for TypeScript/JavaScript |
| Playwright | End-to-end testing | Browser automation across Chromium, Firefox, WebKit |
| Testing Library | Component testing | `@testing-library/react` — query by role, not implementation detail |

## Authoritative Sources

Fetch from these sources before implementing. When a fetched source conflicts
with training knowledge, flag the conflict, present both with citations, and
defer to the fetched source unless the user instructs otherwise.

| Source | Purpose |
|---|---|
| [developer.mozilla.org](https://developer.mozilla.org) | Web APIs, HTML, CSS, browser compatibility |
| [tc39.es/proposals](https://tc39.es/proposals/) | ECMAScript proposal stage and runtime support |
| [typescriptlang.org/docs](https://www.typescriptlang.org/docs/) | TypeScript language reference and release notes |
| [nodejs.org/api](https://nodejs.org/api/) | Node.js built-in module reference |
| [go.dev/doc](https://go.dev/doc) | Go language specification and standard library |
| [pkg.go.dev](https://pkg.go.dev) | Go module documentation and version history |
| [fastapi.tiangolo.com](https://fastapi.tiangolo.com) | FastAPI framework reference |
| [docs.pydantic.dev](https://docs.pydantic.dev) | Pydantic v2 data validation |
| [nextjs.org/docs](https://nextjs.org/docs) | Next.js framework reference |
| [vitejs.dev/guide](https://vitejs.dev/guide/) | Vite build tool and dev server |
| [vitest.dev](https://vitest.dev) | Vitest unit and component testing |
| [playwright.dev/docs](https://playwright.dev/docs/intro) | Playwright E2E testing |
| [eslint.org/docs](https://eslint.org/docs/latest/) | ESLint rules and flat config |
| [biomejs.dev/docs](https://biomejs.dev/docs/) | Biome linter and formatter |
| [golangci-lint.run/docs](https://golangci-lint.run/docs/) | golangci-lint linter configuration |
| [github.com/advisories](https://github.com/advisories) | Dependency vulnerability database |
| [owasp.org/www-project-top-ten](https://owasp.org/www-project-top-ten/) | OWASP Top 10 web security risks |

For any Web API, note the browser compatibility table on MDN before
recommending it. For any TypeScript feature, cite the version it was
introduced. For any Go standard library feature, cite the minimum Go version.
For any ECMAScript proposal (Stage 1–4), fetch its current stage, target
version, and runtime support from tc39.es before using it in code. For any
npm package or Go module, verify the current stable version, check the GitHub
Advisory Database for vulnerabilities, and confirm active maintenance before
recommending.

## Steps

1. **Restate the problem** — include: frontend framework (React/Next.js/Vite),
   backend language (Go/Python/Node.js), API style (REST/tRPC/GraphQL),
   database, and deployment target (Vercel, Docker, cloud). State all assumed
   versions from the Inputs table and ask for correction.

2. **Ask clarifying questions** — ask the user about: TypeScript strict mode
   status, Node.js version, Go version, package manager (npm/pnpm/bun), auth
   strategy (session/JWT/OAuth/OIDC), any named component library (shadcn/ui,
   Radix, MUI), and whether the project is a monorepo.

3. **Plan** — produce a checklist covering: API contract changes, database
   migration needs, auth/permission impact, and which tests need to be added
   or updated.

4. **Research** — before implementing, fetch from the applicable authoritative
   sources listed above. For any new package, verify the current version and
   check the advisory database. For any new Go module, check pkg.go.dev for
   the `go` directive version requirement.

5. **Implement** — apply the minimal diff. Validate environment variables at
   startup via a typed, Zod-validated config object. Type all trust boundaries.
   Handle all errors; do not swallow or discard them.

6. **Verify** — run the full lint + format + test pipeline for all affected
   languages. If tools cannot be run, provide the exact commands and expected
   output.

   TypeScript / JavaScript:
   ```bash
   eslint --max-warnings 0 .
   vitest run --coverage
   ```

   Go:
   ```bash
   gofmt -l .
   go vet ./...
   golangci-lint run
   govulncheck ./...
   go test -coverprofile=coverage.out ./...
   go tool cover -func=coverage.out
   ```

   npm / pnpm security:
   ```bash
   npm audit --audit-level=moderate
   # or
   pnpm audit
   ```

7. **Report** — summarize: what changed, API contract impact, any new
   environment variables, how verification was performed, and open risks.

## Constraints

- Apply the rules in `standards/coding/full-stack-web.md` (cross-cutting
  operating principles, definition of done, safety, project structure).
- Apply `standards/coding/typescript-javascript.md` for all TypeScript and
  JavaScript code.
- Apply `standards/coding/go.md` for all Go code.
- Apply `standards/coding/python-web.md` for all Python web backend code; apply
  `standards/coding/python.md` for base Python rules.

## Related assets

- `standards/coding/full-stack-web.md` — cross-cutting rules: security, type
  safety, API design, definition of done, safety constraints, project structure
- `standards/coding/typescript-javascript.md` — TypeScript/JavaScript coding rules
- `standards/coding/go.md` — Go coding rules
- `standards/coding/python-web.md` — Python web backend (FastAPI/Pydantic) rules
- `standards/coding/python.md` — base Python coding rules
