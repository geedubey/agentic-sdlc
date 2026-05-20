#!/usr/bin/env python3
"""Fetch a Jira issue and print its details."""
import sys
import os
import requests
from requests.auth import HTTPBasicAuth

def extract_text(node) -> str:
    """Recursively extract plain text from Atlassian Document Format (ADF)."""
    if isinstance(node, str):
        return node
    if isinstance(node, dict):
        node_type = node.get("type", "")
        if node_type == "text":
            return node.get("text", "")
        if node_type == "hardBreak":
            return "\n"
        if node_type == "bulletList":
            items = node.get("content", [])
            return "\n".join(f"  - {extract_text(i)}" for i in items)
        if node_type == "listItem":
            return extract_text({"type": "doc", "content": node.get("content", [])})
        return "".join(extract_text(c) for c in node.get("content", []))
    if isinstance(node, list):
        return "".join(extract_text(n) for n in node)
    return ""

def fetch_story(issue_key: str):
    url = os.environ["JIRA_URL"]
    email = os.environ["JIRA_EMAIL"]
    token = os.environ["JIRA_API_TOKEN"]

    response = requests.get(
        f"{url}/rest/api/3/issue/{issue_key}",
        auth=HTTPBasicAuth(email, token),
        headers={"Accept": "application/json"},
    )
    response.raise_for_status()
    data = response.json()

    fields = data["fields"]
    description = extract_text(fields.get("description") or {})

    print(f"Key:     {data['key']}")
    print(f"Summary: {fields['summary']}")
    print(f"Status:  {fields['status']['name']}")
    print(f"Points:  {fields.get('story_points', 'N/A')}")
    print(f"\nDescription:\n{description}")
    return data

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: fetch_story.py <ISSUE-KEY>")
        sys.exit(1)
    fetch_story(sys.argv[1])
