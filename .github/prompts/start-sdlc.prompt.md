# Start Agentic SDLC Pipeline

Use this prompt to trigger the full 8-step Agentic SDLC pipeline
for a NoteKeeper Jira story.

---

## Instructions

Invoke the `orchestrator` agent and run the complete SDLC pipeline
for the following Jira story:

**Story:** ${input:storyKey:Enter Jira story key (e.g. NOT-1)}

The orchestrator will:
1. Fetch the story from Jira using the `jira-connector` skill
2. Run all 8 SDLC phase agents in sequence
3. Pause for your approval between every step
4. Create a GitLab MR at the end

**Before starting, confirm:**
- The story key exists in Jira project NOT
- You are on a clean `main` branch
- Backend `.env` has `JIRA_URL`, `JIRA_EMAIL`, `JIRA_API_TOKEN` set
- `glab` is authenticated to `git.epam.com`
