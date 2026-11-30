#!/usr/bin/env bash
# Usage: scripts/owner/<name>.sh <args>
# What it does, in one sentence. The one last good line it prints on success.
# Inputs it needs (all checked by name before the first write): <list files, variables, secrets, branch heads>.
# Final line is one of: OK: <what is true now>, NOT NOW: <reason>, FAILED: <step>.
# The way back is a new change that goes forward through a landing. This script prints no rollback.
set -u
umask 077

fail() { printf 'FAILED: %s\n' "$1"; exit 1; }
notnow() { printf 'NOT NOW: %s\n' "$1"; exit 2; }

# Step 1: preflight. Read every input by name only. Stop at the first missing one. No write yet.
: "${REQUIRED_VAR:?NOT NOW: REQUIRED_VAR is not set}"
[ -f "${INPUT_FILE:-}" ] || notnow "input file is missing: INPUT_FILE"

# Step 2: read-only checks. Print what you found. Stop with NOT NOW if the state is wrong.

# Step 3: the writes. Call every other script as bash "$path", never as a direct path.
# bash "$HERE/other-step.sh" || fail "other-step"

printf 'OK: <what is true now>\n'
