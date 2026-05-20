---
applyTo: "backend/**"
---

# Backend Instructions — FastAPI / Python

## Stack
- Python 3.11+, FastAPI, SQLite (via `sqlite3` stdlib), Pydantic v2
- Dependency management: `uv` with `pyproject.toml`
- Run: `uv run python -m uvicorn app.main:app --reload` from `backend/`

## Conventions

### Project layout
- All app code lives in `backend/app/`
- `main.py` — FastAPI routes only, no business logic
- `database.py` — DB connection and schema init
- `models.py` — Pydantic request/response models

### API design
- Use proper HTTP status codes: 200, 201, 400, 404, 422, 500
- Raise `HTTPException` — never return raw error dicts
- All list endpoints must support pagination (`?page=1&size=20`)
- Route naming: plural nouns, kebab-case (`/notes`, `/notes/{id}/tags`)

### Database
- Use parameterised queries only — never string-concatenated SQL
- All schema changes go through `init_db()` in `database.py`
- DB path must come from environment variable `DATABASE_URL`, not hardcoded

### Validation
- All input validated via Pydantic models
- Tags: non-empty, max 30 chars, stripped of whitespace
- Note title: non-empty, max 200 chars
- Note content: max 10,000 chars

### Error handling
- Every route must handle `404` (not found) and `400` (bad input) explicitly
- Use `try/except` around all DB operations

### Testing
- Tests live in `backend/tests/`
- Use `pytest` + `httpx.AsyncClient` for integration tests
- Minimum coverage: all AC from the active Jira story
