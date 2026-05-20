---
name: playwright-skill
description: Run end-to-end browser tests against the NoteKeeper UI using Playwright. Use this skill during the verify step (Step 7) to execute E2E tests covering acceptance criteria.
allowed-tools: shell
---

# Playwright Skill

Use this skill to run end-to-end browser tests against the NoteKeeper UI.

## When to use

Use this skill in the verify step (Step 7) to run E2E tests covering
critical user journeys defined in the Jira story acceptance criteria.

## Setup (first time only)

```bash
cd frontend
npm install
npx playwright install --with-deps
```

Or using playwright-cli:
```bash
npm install -g @playwright/cli@latest
playwright-cli install --skills
```

## Requirements

- Backend running at `http://localhost:8000`
- Frontend built: `npm run build` in `frontend/`
- Or frontend dev server running: `npm run dev` in `frontend/`

## Run All E2E Tests
```bash
cd frontend && npx playwright test
```

## Run Tests for a Specific Story
```bash
cd frontend && npx playwright test tests/NOT1.spec.ts
```

## Run with UI (headed mode for debugging)
```bash
cd frontend && npx playwright test --headed
```

## Test File Location

- E2E test files go in `frontend/tests/`
- Naming: `NOT[N].spec.ts` for story-specific tests
- Each test should reference the AC it covers in its description

## Minimum Coverage per Story

| Story | AC to cover with E2E |
|-------|---------------------|
| NOT-1 | AC-1 (add tag), AC-3 (filter by tag), AC-4 (clear filter), AC-5 (search includes tags) |
| NOT-2 | AC-1 (pin note), AC-4 (archive note), AC-5 (archive view), AC-6 (unarchive) |

## Capturing Results

Capture full Playwright output and include it in `docs/verify-report.md`.
