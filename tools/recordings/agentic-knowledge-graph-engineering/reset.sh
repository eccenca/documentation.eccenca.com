#!/usr/bin/env bash
# Removes what the tutorial creates, so that the agent starts from an empty deployment: the project
# Event Calendar and its result graph. Uses cmemc with the connection from the environment (CMEM_BASE_URI,
# OAUTH_*), see ../README.md.
set -euo pipefail

PROJECT=event-calendar
GRAPH=https://example.org/event-calendar/

# --id-only: the table output wraps long IRIs, so a grep on it can miss an entry.
# The lists are read first: with pipefail, "cmemc ... | grep -q" fails when grep stops reading early.
PROJECTS=$(cmemc project list --id-only)
if grep -qx "$PROJECT" <<< "$PROJECTS"; then
  cmemc project delete "$PROJECT" >/dev/null
fi
GRAPHS=$(cmemc graph list --id-only)
if grep -qx "$GRAPH" <<< "$GRAPHS"; then
  cmemc graph delete "$GRAPH" >/dev/null
fi
