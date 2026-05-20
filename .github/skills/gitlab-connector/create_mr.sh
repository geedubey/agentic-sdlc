#!/usr/bin/env bash
# create_mr.sh — Create a GitLab Merge Request using glab CLI
# Usage: bash create_mr.sh "<title>" "<source-branch>" "<target-branch>" "<description>"

set -e

TITLE="$1"
SOURCE="$2"
TARGET="${3:-main}"
DESCRIPTION="$4"

if [ -z "$TITLE" ] || [ -z "$SOURCE" ]; then
  echo "Usage: create_mr.sh <title> <source-branch> [target-branch] [description]"
  exit 1
fi

echo "Creating MR: '$TITLE' ($SOURCE -> $TARGET)"

glab mr create \
  --title "$TITLE" \
  --source-branch "$SOURCE" \
  --target-branch "$TARGET" \
  --description "$DESCRIPTION" \
  --yes

echo "MR created successfully."
