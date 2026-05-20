# NoteKeeper — GitHub Copilot Instructions

You are an AI pair programmer working on the **NoteKeeper** project —
a note-taking web app used as the subject of a GitHub Copilot Agentic SDLC capstone.

---

## Project Overview

- **App:** NoteKeeper — simple note-taking app with CRUD, search, tags, pin & archive
- **Backend:** Python 3.11+, FastAPI, SQLite, managed with `uv`
- **Frontend:** TypeScript, Vite, no framework (vanilla TS)
- **Repo:** https://git.epam.com/gangadhar_dubey/copilot-capstone-notes-app (GitLab)
- **Jira:** https://aadeeganga.atlassian.net — Project key: `NOT`
- **Active stories:** NOT-1 (Tags & Filtering), NOT-2 (Pin & Archive)

---

## Repository Structure

```
backend/app/        ← FastAPI app (main.py, database.py, models.py)
backend/            ← pyproject.toml, uv.lock
frontend/src/       ← main.ts, style.css
frontend/           ← index.html, package.json, vite.config.ts
.github/agents/     ← custom agents (.agent.md)
.github/skills/     ← agent skills (SKILL.md + scripts)
.github/prompts/    ← human entry-point prompts
.github/hooks/      ← lifecycle hooks (.json)
.github/instructions/ ← path-scoped instructions
docs/
  jira/             # Jira story files
  NOT-1/            # SDLC output docs for Story 1
  NOT-2/            # SDLC output docs for Story 2
← SDLC output documents (generated per story)
jira/               ← story-1.txt, story-2.txt
```

---

## Coding Conventions

- Always run backend with: `uv run python -m uvicorn app.main:app --reload` from `backend/`
- Always build frontend with: `npm run build` from `frontend/` (outputs to `backend/static/`)
- Never hardcode configuration — use environment variables
- Never commit `backend/notes.db`, `backend/.env`, `backend/static/`, `frontend/node_modules/`
- Commit messages must reference the Jira story key: `NOT-1: <description>`

---

## SDLC Pipeline

This repo follows an **Agentic SDLC** driven by GitHub Copilot agents.
Each story goes through 8 phases — see `agentic-sdlc-design.md` for full details.
Every phase produces a document in `docs/` and requires **human approval** before proceeding.

## Human-in-the-Loop Rule

After every agent produces its output, STOP and ask:
> "Please review [output file]. Type APPROVE to continue to the next step, or provide feedback to revise."

Never proceed to the next SDLC step without explicit human approval.
