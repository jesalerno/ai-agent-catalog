---
name: std-coding-python-web
version: 1.0.0
status: draft
---

# Python Web Backend Coding Standard

Enforceable rules for Python web backends built with FastAPI and Pydantic v2.
This overlay extends `standards/coding/python.md` — both files apply when
working on a Python web backend. Where this overlay conflicts with the base
Python standard, this overlay takes precedence.

For full-stack web projects, also apply `standards/coding/full-stack-web.md`.
The companion procedural skill is `skills/coding/full-stack-web.md`.

## Requirements

### FastAPI and Pydantic

- All request and response models MUST be Pydantic `BaseModel` subclasses.
  Plain dicts MUST NOT be used for API schemas.
- Path, query, and body parameters MUST be typed explicitly. `Any` MUST NOT be
  used in Pydantic models.
- All Pydantic models MUST use `model_config = ConfigDict(strict=True)` to
  prevent silent coercion of incorrect types.
- Separate input models (for data arriving from callers) and output models (for
  data returned to callers) MUST be defined. Using the same class for both is
  prohibited; it risks over-posting attacks and couples the public API shape to
  the internal data model.
- FastAPI's `Depends()` MUST be used for dependency injection (database
  sessions, authentication, configuration). Globals MUST NOT be accessed for
  these concerns.
- Background tasks MUST use `fastapi.BackgroundTasks` or a proper task queue
  (arq, Celery). `asyncio.create_task` MUST NOT be used inside a request
  handler — tasks created this way are not guaranteed to complete if the process
  exits or the event loop is shut down.

### Async

- All route handlers MUST be `async def`. Synchronous blocking I/O MUST NOT
  appear in async handlers. If a blocking call is unavoidable, it MUST be
  wrapped with `asyncio.to_thread`.
- Database access MUST use `AsyncSession` from SQLAlchemy (if using the ORM) or
  an async driver directly. Synchronous SQLAlchemy sessions MUST NOT be used in
  FastAPI async handlers.
- `httpx.AsyncClient` MUST be used for outgoing HTTP calls from async handlers.
  The `requests` library is prohibited in async contexts.

### Error Handling

- FastAPI exception handlers MUST be registered globally for
  `RequestValidationError` and `HTTPException`. Raw Pydantic 422 validation
  error bodies MUST NOT be returned in production APIs — wrap them in the
  project's error envelope format.
- Bare `Exception` MUST NOT be raised. Raise specific exception types or
  `HTTPException` with the correct status code and a structured `detail`
  payload.

## Related assets

- `standards/coding/python.md` — base Python coding standard; always active
  alongside this overlay
- `skills/coding/full-stack-web.md` — procedural workflow that applies this standard
- `standards/coding/full-stack-web.md` — cross-cutting full-stack rules
  (security, API design, definition of done, project structure)
