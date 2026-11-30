#!/bin/bash
# Status line: shows [model] ctx N% effort X.
# Writes per-process, per-pane, and per-session context JSON under ~/.agents/.runtime/context/
# so concurrent parent, build, and lead sessions read only their own context percentage via `agent-kit context`.
input=$(cat)

orca="$HOME/.orca/agent-hooks/claude-statusline.sh"
if [ -f "$orca" ] && [ -r "$orca" ] && [ -x "$orca" ]; then
  printf '%s' "$input" | /bin/sh "$orca" >/dev/null 2>&1
fi

model=$(printf '%s' "$input" | jq -r '.model.display_name // .model.id // empty')
pct=$(printf '%s' "$input" | jq -r '.context_window.used_percentage // empty')
effort=$(printf '%s' "$input" | jq -r '.effort.level // empty')
sid=$(printf '%s' "$input" | jq -r '.session_id // empty')

if [ -n "$pct" ] && [ -n "${HOME:-}" ]; then
  ctx_dir="$HOME/.agents/.runtime/context"
  mkdir -p "$ctx_dir" 2>/dev/null || true
  ts=$(date -u +"%Y-%m-%dT%H:%M:%SZ" 2>/dev/null || echo "")
  claude_pid="${PPID:-}"
  payload=$(jq -nc \
    --arg sid "$sid" \
    --arg pid "$claude_pid" \
    --arg pane "${ORCA_PANE_KEY:-}" \
    --arg tmux "${TMUX_PANE:-}" \
    --arg model "$model" \
    --arg effort "$effort" \
    --arg ts "$ts" \
    --argjson pct "${pct:-0}" \
    '{session_id:$sid, claude_pid:$pid, orca_pane:$pane, tmux_pane:$tmux, model:$model, effort:$effort, used_percentage:$pct, updated_at:$ts}' 2>/dev/null || true)
  if [ -n "$payload" ]; then
    [ -n "$sid" ] && printf '%s\n' "$payload" > "$ctx_dir/session-$sid.json" 2>/dev/null || true
    [ -n "$claude_pid" ] && printf '%s\n' "$payload" > "$ctx_dir/pid-$claude_pid.json" 2>/dev/null || true
    [ -n "${ORCA_PANE_KEY:-}" ] && printf '%s\n' "$payload" > "$ctx_dir/pane-${ORCA_PANE_KEY}.json" 2>/dev/null || true
    if [ -n "${TMUX_PANE:-}" ]; then
      tp="${TMUX_PANE#%}"
      printf '%s\n' "$payload" > "$ctx_dir/tmux-${tp}.json" 2>/dev/null || true
    fi
  fi
fi

out=""
[ -n "$model" ] && out="$(printf '\033[36m[%s]\033[00m' "$model")"
[ -n "$pct" ] && out="$out $(printf '\033[33mctx %.0f%%\033[00m' "$pct")"
[ -n "$effort" ] && out="$out $(printf '\033[35meffort %s\033[00m' "$effort")"
printf '%s' "${out# }"
