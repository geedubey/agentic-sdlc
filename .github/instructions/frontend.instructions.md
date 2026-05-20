---
applyTo: "frontend/**"
---

# Frontend Instructions — TypeScript / Vite

## Stack
- TypeScript (strict mode), Vite, vanilla TS — no React/Vue/Angular
- Package management: `npm` with `package.json`
- Dev: `npm run dev` (Vite proxy to backend at :8000)
- Build: `npm run build` (outputs to `backend/static/`)

## Conventions

### API calls
- Never hardcode `http://localhost:8000` — always use relative paths (e.g. `/notes`)
- Vite dev proxy in `vite.config.ts` handles routing to backend in dev mode
- All fetch calls must handle errors explicitly (no silent failures)

### TypeScript
- Strict mode is enabled — no `any` types
- Define interfaces for all API response shapes (e.g. `Note`, `Tag`)
- Use `async/await`, not `.then()` chains

### DOM & UI
- No `innerHTML` with unsanitised user input — prevent XSS
- Show loading state during API calls
- Show user-friendly error messages on API failure (not raw error objects)
- All user actions must have visual feedback (success/error toast or inline message)

### File structure
- All TypeScript in `frontend/src/`
- Single entry point: `frontend/src/main.ts`
- Styles in `frontend/src/style.css`

### Testing
- E2E tests use Playwright
- Tests live in `frontend/tests/`
- Cover critical user journeys matching Jira AC
