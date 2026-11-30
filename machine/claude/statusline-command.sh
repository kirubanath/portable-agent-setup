#!/bin/bash
# Status line: shows [model] ctx N% effort X.
# Also forwards the JSON to Orca's status hook (if installed) so Orca keeps working.
input=$(cat)

orca="$HOME/.orca/agent-hooks/claude-statusline.sh"
if [ -f "$orca" ] && [ -r "$orca" ] && [ -x "$orca" ]; then
  printf '%s' "$input" | /bin/sh "$orca" >/dev/null 2>&1
fi

model=$(printf '%s' "$input" | jq -r '.model.display_name // .model.id // empty')
pct=$(printf '%s' "$input" | jq -r '.context_window.used_percentage // empty')

effort=$(printf '%s' "$input" | jq -r '.effort.level // empty')

out=""
[ -n "$model" ] && out="$(printf '\033[36m[%s]\033[00m' "$model")"
[ -n "$pct" ] && out="$out $(printf '\033[33mctx %.0f%%\033[00m' "$pct")"
[ -n "$effort" ] && out="$out $(printf '\033[35meffort %s\033[00m' "$effort")"
printf '%s' "${out# }"
