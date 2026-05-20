---
name: gitlab-connector
description: Interact with the NoteKeeper GitLab repository at git.epam.com. Use this skill to create feature branches or Merge Requests using the glab CLI.
allowed-tools: shell
---

# GitLab Connector Skill

Use this skill to interact with the NoteKeeper GitLab repository
at https://git.epam.com/gangadhar_dubey/copilot-capstone-notes-app.

## When to use

Use this skill whenever you need to:
- Create a feature branch for a story
- Create a Merge Request with full description
- Check MR status

## Configuration

Requires:
- `glab` CLI installed and authenticated: `glab auth login --hostname git.epam.com`
- Or `GITLAB_TOKEN` environment variable set in `backend/.env`

## Available Scripts

### Create a feature branch
```bash
git checkout -b feature/NOT-1-tags-and-filtering
git push -u origin feature/NOT-1-tags-and-filtering
```

### Create a Merge Request
```bash
bash .github/skills/gitlab-connector/create_mr.sh "NOT-1: Add Tags & Filtering" "feature/NOT-1-tags-and-filtering" "main" "<description>"
```

### Check MR status
```bash
glab mr list --repo git.epam.com/gangadhar_dubey/copilot-capstone-notes-app
```

## Notes

- GitLab token must never be committed — always read from environment
- For Story 2, this skill is replaced by the GitLab MCP server
