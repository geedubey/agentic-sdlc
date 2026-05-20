#!/usr/bin/env python3
"""Transition a Jira issue to a new status."""
import sys
import os
import json
import requests
from requests.auth import HTTPBasicAuth

STATUS_MAP = {
    "To Do": None,
    "In Progress": None,
    "In Review": None,
    "Done": None,
}

def get_transitions(issue_key: str, auth, url: str) -> dict:
    response = requests.get(
        f"{url}/rest/api/3/issue/{issue_key}/transitions",
        auth=auth,
        headers={"Accept": "application/json"},
    )
    response.raise_for_status()
    transitions = response.json()["transitions"]
    return {t["name"]: t["id"] for t in transitions}

def transition_issue(issue_key: str, target_status: str):
    url = os.environ["JIRA_URL"]
    email = os.environ["JIRA_EMAIL"]
    token = os.environ["JIRA_API_TOKEN"]
    auth = HTTPBasicAuth(email, token)

    transitions = get_transitions(issue_key, auth, url)
    if target_status not in transitions:
        print(f"Available transitions: {list(transitions.keys())}")
        raise ValueError(f"Status '{target_status}' not available for {issue_key}")

    body = {"transition": {"id": transitions[target_status]}}
    response = requests.post(
        f"{url}/rest/api/3/issue/{issue_key}/transitions",
        auth=auth,
        headers={"Accept": "application/json", "Content-Type": "application/json"},
        data=json.dumps(body),
    )
    response.raise_for_status()
    print(f"{issue_key} transitioned to '{target_status}'")

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: transition_issue.py <ISSUE-KEY> <status>")
        print("Valid: 'To Do', 'In Progress', 'In Review', 'Done'")
        sys.exit(1)
    transition_issue(sys.argv[1], sys.argv[2])
