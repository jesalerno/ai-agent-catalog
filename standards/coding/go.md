---
name: std-coding-go
version: 1.0.0
status: draft
---

# Go Coding Standard

Enforceable rules for all Go code. For full-stack web projects, also apply
`standards/coding/full-stack-web.md`. The companion procedural skill is
`skills/coding/full-stack-web.md`.

## Requirements

### Naming and Style

- Exported identifiers MUST use `MixedCaps`; unexported identifiers MUST use
  `mixedCaps`. `ALL_CAPS` is not idiomatic Go — use typed constants instead.
- `interface{}` or `any` MUST NOT be used except where required by the standard
  library or a third-party package. Every such use MUST include an inline
  comment justifying why a concrete type or generic is not applicable.
- Interfaces MUST be named for what they do, not what they are: `Reader` not
  `IReader` or `ReaderInterface`. Single-method interfaces MUST use the method
  name plus `-er` suffix where idiomatic.
- Acronyms in identifiers MUST preserve their capitalization: `HTTPServer`,
  `URLParser`, `APIClient` — not `HttpServer`, `UrlParser`, `ApiClient`.
- Error type names MUST end in `Error` or describe the condition:
  `NotFoundError`, `ValidationError`.

### Error Handling

- Every error return value MUST be checked. The blank identifier (`_`) MUST
  NOT be used to discard errors.
- Errors MUST be wrapped with context using `fmt.Errorf("operation failed: %w",
  err)` when propagated across package boundaries. Raw error pass-through
  (`return err`) is acceptable within the same package.
- `panic` MUST NOT be used for recoverable errors. `panic` is reserved for
  unrecoverable invariant violations that indicate a programming bug in the
  caller (e.g., a required argument is nil, an impossible state is reached).
- Sentinel errors MUST use the `var ErrNotFound = errors.New(...)` pattern for
  errors that callers need to inspect with `errors.Is`.
- Custom error types MUST implement the `error` interface and MUST be used with
  `errors.As` for type-based inspection.

### HTTP Handlers

- All HTTP handlers MUST use the standard `(w http.ResponseWriter, r
  *http.Request)` signature and be compatible with `net/http`.
- Context MUST be propagated through all handler call chains: `r.Context()` is
  passed to every database call, external call, and goroutine spawned from the
  handler.
- HTTP handlers MUST recover from panics and return 500.
- Handler functions and handler structs MUST NOT hold or access global mutable
  state. Dependencies (database connections, logger, config) MUST be injected
  via a handler struct or closure, not accessed as package-level globals.
- Request bodies MUST be limited with `http.MaxBytesReader` before decoding.
- Every request field MUST be validated after unmarshalling. Unvalidated struct
  fields MUST NOT be passed to the database or business logic layer.

### Concurrency

- Goroutines spawned inside HTTP handlers MUST NOT outlive the request context.
  `r.Context()` MUST be passed to every goroutine and checked for cancellation.
- Shared mutable state MUST be protected by a `sync.Mutex` or `sync.RWMutex`.
  Shared state MUST NOT be accessed without synchronization.
- `sync.WaitGroup.Add` MUST be called before starting a goroutine, not from
  inside it.
- Channel directions MUST be typed at function boundaries: `chan<- T` for
  send-only, `<-chan T` for receive-only. Bidirectional channels MUST NOT appear
  in function signatures.

### Database Access

- SQL queries MUST use parameterized statements. `fmt.Sprintf` and string
  concatenation MUST NOT be used to build SQL.
- The preferred pattern is `sqlc` (generates type-safe Go from `.sql` files).
  When sqlc is not available, the `database/sql` package with `?` or `$N`
  placeholders MUST be used.
- Database connections MUST be managed via a pool (`*sql.DB`). A new connection
  MUST NOT be opened per request.
- Transactions MUST use `defer tx.Rollback()` immediately after `db.Begin()`,
  followed by an explicit `tx.Commit()` at the end of the happy path.
- `SELECT *` MUST NOT be used. Columns MUST be named explicitly in all queries.

### Configuration and Secrets

- Application configuration MUST be loaded from environment variables into a
  typed config struct populated at startup.
- `os.LookupEnv` MUST be used over `os.Getenv` when the absence of a variable
  should be handled differently from an empty value.
- Secrets MUST NOT appear in source code, log output, or error messages.

### Documentation

- All public Go functions and types MUST have godoc comments. Format: full
  sentence starting with the identifier name.

## Related assets

- `skills/coding/full-stack-web.md` — procedural workflow that applies this standard
- `standards/coding/full-stack-web.md` — cross-cutting full-stack rules
  (security, API design, definition of done, project structure)
