---
name: code-analysis
description: Run static analysis and security checks on NoteKeeper code using ruff, mypy, bandit (backend) and tsc (frontend). Use this skill during the code review step (Step 6).
allowed-tools: shell
---

# Code Analysis Skill

Use this skill to run static analysis and security checks on NoteKeeper code.

## When to use

Use this skill in the code review step (Step 6) and optionally during
implementation to catch issues early.

## Backend Checks

### Lint with ruff
```bash
cd backend && uv run ruff check app/
```

### Type check with mypy
```bash
cd backend && uv run mypy app/
```

### Security scan with bandit
```bash
cd backend && uv run bandit -r app/ -ll
```

Install these tools if not present:
```bash
cd backend && uv add --dev ruff mypy bandit
```

## Frontend Checks

### TypeScript type check
```bash
cd frontend && npx tsc --noEmit
```

### Lint with ESLint (if configured)
```bash
cd frontend && npx eslint src/
```

## What to Look For

| Check | Tool | Flag if... |
|-------|------|-----------|
| SQL injection | bandit (B608) | Any string-concatenated SQL found |
| Hardcoded secrets | bandit (B105/B106) | Any hardcoded password/token |
| Type errors | mypy / tsc | Any type mismatch |
| Unused imports | ruff | Any unused imports |
| XSS risk | manual + tsc | Any `innerHTML` with user data |

## Capturing Results

Include a summary of analysis results in `docs/code-review.md`.
Any BLOCKER findings (SQL injection, hardcoded secrets) must be fixed
before the code review step is marked complete.
