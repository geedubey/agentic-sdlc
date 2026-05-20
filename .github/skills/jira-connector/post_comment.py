#!/usr/bin/env python3
"""Post a comment on a Jira issue."""
import sys
import os
import json
import requests
from requests.auth import HTTPBasicAuth

def post_comment(issue_key: str, comment: str):
    url = os.environ["JIRA_URL"]
    email = os.environ["JIRA_EMAIL"]
    token = os.environ["JIRA_API_TOKEN"]

    body = {
        "body": {
            "type": "doc",
            "version": 1,
            "content": [{"type": "paragraph", "content": [{"type": "text", "text": comment}]}],
        }
    }
    response = requests.post(
        f"{url}/rest/api/3/issue/{issue_key}/comment",
        auth=HTTPBasicAuth(email, token),
        headers={"Accept": "application/json", "Content-Type": "application/json"},
        data=json.dumps(body),
    )
    response.raise_for_status()
    print(f"Comment posted to {issue_key}")

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: post_comment.py <ISSUE-KEY> <comment>")
        sys.exit(1)
    post_comment(sys.argv[1], sys.argv[2])
