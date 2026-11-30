#!/usr/bin/env bash
# Standing clean-up for the dev machine. Usage: cleanup.sh nightly | weekly | weekly-check
# nightly: Docker build cache older than 48h, dangling images. Nothing else.
# weekly: unused images older than 168h (an image a container uses stays), Go build cache.
#   Skips, with a log line, when a go, docker build, buildx, compose or test job runs.
# Never removes volumes, lanes or folders. Log: ~/logs/cleanup.log
# Cron:  10 2 * * * ~/.local/bin/cleanup.sh nightly >/dev/null 2>&1
#        40 2 * * 0 ~/.local/bin/cleanup.sh weekly >/dev/null 2>&1
set -u
export PATH="/usr/local/bin:/usr/bin:/bin:$HOME/.local/bin:$HOME/go/bin:/usr/local/go/bin"
LOG="$HOME/logs/cleanup.log"
mkdir -p "$(dirname "$LOG")"
mode="${1:-}"
free() { df -BM --output=avail / | tail -1 | tr -d ' M'; }
log() { printf '%s %s\n' "$(date -u +%FT%TZ)" "$*" >> "$LOG"; printf '%s\n' "$*"; }
busy() {
  pgrep -af -- 'go (build|test|vet|install|run)|docker[- ]buildx? (build|bake)|docker build|docker[- ]compose.* (up|build)|docker compose.* (up|build)|make (lane-|test)|go-build' \
    | grep -v -E 'pgrep|cleanup\.sh' | head -3
}
case "$mode" in
  nightly)
    b=$(free)
    docker builder prune -f --filter until=48h >/dev/null 2>&1
    docker image prune -f >/dev/null 2>&1
    a=$(free)
    log "nightly: build cache older than 48h and dangling images removed; free ${b}MB -> ${a}MB" ;;
  weekly|weekly-check)
    who=$(busy)
    if [ -n "$who" ]; then log "weekly${mode#weekly}: SKIP, a job runs: $(echo "$who" | head -1 | cut -c1-80)"; exit 0; fi
    if [ "$mode" = weekly-check ]; then
      used=$(docker ps -aq | xargs -r docker inspect --format '{{.Image}}' | sort -u)
      n=$(docker image ls -a --filter until=168h --no-trunc --format '{{.ID}}' | sort -u | grep -v -x -F -f <(echo "$used") | wc -l)
      g=$(du -sm "$HOME/.cache/go-build" 2>/dev/null | cut -f1)
      log "weekly-check: no job runs, would run; about ${n} images older than 168h not used by a container; go cache ${g}MB"
    else
      b=$(free)
      docker image prune -a -f --filter until=168h >/dev/null 2>&1
      go clean -cache >/dev/null 2>&1
      a=$(free)
      log "weekly: unused images older than 168h and Go build cache removed; free ${b}MB -> ${a}MB"
    fi ;;
  *) echo "usage: $0 nightly|weekly|weekly-check"; exit 2 ;;
esac
