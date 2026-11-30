#!/usr/bin/env bash
# A direct-command guard, not a complete shell sandbox.
set -euo pipefail
block() { printf 'BLOCKED: %s\n' "$1" >&2; exit 2; }
command -v jq >/dev/null 2>&1 || block "jq is required; repair the hook installation."
command -v python3 >/dev/null 2>&1 || block "Python 3 is required; repair the hook installation."
INPUT=$(cat)
COMMAND=$(printf '%s' "$INPUT" | jq -er '.tool_input.command | select(type == "string")') || block "Expected valid JSON with a string tool_input.command."
export GUARDRAIL_COMMAND="$COMMAND"
python3 - <<'PYCODE'
import os, shlex, sys
try:
    lexer = shlex.shlex(os.environ['GUARDRAIL_COMMAND'], posix=True, punctuation_chars=';&|()<>\n')
    lexer.whitespace = ' \t\r'
    lexer.whitespace_split = True
    lexer.commenters = '#'
    tokens = list(lexer)
except ValueError:
    print('BLOCKED: Cannot parse shell command.', file=sys.stderr)
    sys.exit(2)
segments, segment = [], []
for token in tokens:
    if token and all(c in ';&|()<> \n' for c in token):
        segments.append(segment); segment = []
    else:
        segment.append(token)
segments.append(segment)
for words in segments:
    # Ordinary direct commands and common command wrappers only.
    while words and ('=' in words[0] and words[0].split('=', 1)[0].isidentifier()):
        words = words[1:]
    if words and words[0] in ('command', 'exec'):
        words = words[1:]
    if not words or os.path.basename(words[0]) != 'git':
        continue
    i = 1
    while i < len(words) and words[i].startswith('-'):
        opt = words[i]
        i += 1
        if opt in ('-C', '-c', '--git-dir', '--work-tree', '--namespace', '--config-env'):
            i += 1
    if i >= len(words):
        continue
    sub, args = words[i], words[i+1:]
    force = any(a == '--force' or (a.startswith('-') and not a.startswith('--') and 'f' in a[1:]) for a in args)
    dangerous = (sub == 'push' or
                 sub == 'reset' and '--hard' in args or
                 sub == 'clean' and force or
                 sub == 'branch' and ('-D' in args or force and ('--delete' in args or any(a.startswith('-') and not a.startswith('--') and 'd' in a[1:] for a in args))) or
                 sub in ('checkout', 'restore') and '.' in args)
    if dangerous:
        print('BLOCKED: Direct Git operation is outside the configured authority.', file=sys.stderr)
        sys.exit(2)
sys.exit(0)
PYCODE
