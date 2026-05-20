# Run / Undo a Single SDLC Step

Use this prompt to run a single SDLC step in isolation, re-run a failed step,
or roll back an approved step.

---

## Story
**Story key:** ${input:storyKey:Enter Jira story key (e.g. NOT-1)}

## Action
**What do you want to do?** ${input:action:run / rerun / undo}

## Step
**Step name:** ${input:step:requirements / architecture / design-review / impl-plan / implementation / code-review / verify / pr}

---

## Behaviour by Action

### `run` or `rerun`
- Read `docs/{storyKey}/sdlc-state.json` to confirm the step is `pending` or `needs_revision`
- Invoke the phase agent for the step
- On APPROVE: commit output + update state

### `undo`
- Read `docs/{storyKey}/sdlc-state.json` to find the commit hash for the step
- Run: `git revert {commit-hash} --no-edit`
- Reset that step and all subsequent steps to `pending` in `sdlc-state.json`
- Commit the state reset
- Confirm: "Step {step} has been rolled back. You can now rerun it."

---

**Note:** Running a step via this prompt updates `sdlc-state.json` the same way
the orchestrator does — the main pipeline stays in sync.
