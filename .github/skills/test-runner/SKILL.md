---
name: test-runner
description: Run backend unit and integration tests for NoteKeeper using pytest. Use this skill during the verify step (Step 7) to execute and report test results.
allowed-tools: shell
---

# Test Runner Skill

Use this skill to run backend unit and integration tests for NoteKeeper.

## When to use

Use this skill in the verify step (Step 7) to run pytest and capture results.

## Requirements

- `uv` installed and `backend/.venv` set up (`uv sync` in `backend/`)
- Tests exist in `backend/tests/`

## Run All Tests
```bash
cd backend && uv run pytest tests/ -v --tb=short
```

## Run Tests for a Specific Story
```bash
cd backend && uv run pytest tests/test_NOT1.py -v --tb=short
```

## Run with Coverage Report
```bash
cd backend && uv run pytest tests/ -v --tb=short --cov=app --cov-report=term-missing
```

## Interpreting Results

- All tests must pass before the verify step is marked complete
- Coverage must cover every AC from `docs/requirements.md`
- Capture the full output and include it in `docs/verify-report.md`

## Adding Tests

- Test files go in `backend/tests/`
- Naming: `test_NOT[N].py` for story-specific tests
- Use `pytest` + `httpx.AsyncClient` for API integration tests
- Each test function name should reference the AC it covers (e.g. `test_ac3_filter_by_tag`)
