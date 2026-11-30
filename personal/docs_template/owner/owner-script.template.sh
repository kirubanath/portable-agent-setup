#!/usr/bin/env bash
# Usage: bash docs_<name>/owner/<script>.sh [args]
# One-sentence purpose and expected final "OK: ..." line.
# Inputs checked before any write: <list required env vars, files, and branch heads>.
# Final output line is one of: "OK: <state>", "NOT NOW: <reason>", or "FAILED: <step>".
set -u
umask 077

fail() { printf 'FAILED: %s\n' "$1"; exit 1; }
notnow() { printf 'NOT NOW: %s\n' "$1"; exit 2; }

# Step 1: preflight inputs by name only (never print secret values). Zero writes here.
: "${REQUIRED_VAR:?NOT NOW: REQUIRED_VAR is not set}"
[ -f "${INPUT_FILE:-}" ] || notnow "missing input file: INPUT_FILE"

# Step 2: read-only rehearsal checks. Exit with notnow if state does not match expectations.

# Step 3: writes and read-back proof. Invoke helper scripts via bash "$path".

printf 'OK: <what is true now>\n'
