---
name: jira-connector
description: Interact with Jira Cloud for the NoteKeeper project. Use this skill to fetch a Jira story, post comments on an issue, or transition an issue to a new status.
allowed-tools: shell
---

# Jira Connector Skill

Use this skill to interact with Jira Cloud for the NoteKeeper project.

## When to use

Use this skill whenever you need to:
- Fetch a Jira story and its acceptance criteria
- Post a progress comment on a Jira issue
- Transition a Jira issue to a different status

## Configuration

Requires these environment variables in `backend/.env`:
```
JIRA_URL=https://aadeeganga.atlassian.net
JIRA_EMAIL=<your-atlassian-email>
JIRA_API_TOKEN=<your-atlassian-api-token>
JIRA_PROJECT=NOT
```

## Available Scripts

### Fetch a story
```bash
uv run python .github/skills/jira-connector/fetch_story.py NOT-1
```
Returns: full issue JSON including summary, description, status, AC fields.

### Post a comment
```bash
uv run python .github/skills/jira-connector/post_comment.py NOT-1 "Your comment here"
```

### Transition issue status
```bash
uv run python .github/skills/jira-connector/transition_issue.py NOT-1 "In Progress"
```
Valid statuses: `To Do`, `In Progress`, `In Review`, `Done`

## Notes

- API token must never be committed — always read from environment
- For Story 2, this skill is replaced by the Atlassian MCP server
