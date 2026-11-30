#!/usr/bin/env bash
# Cache trim. Removes only rebuildable caches: Go compile cache entries unused for 6 hours,
# and Docker build cache older than 12 hours. Never touches workspaces, images or volumes.
# Cron (every 6 hours):  30 */6 * * * ~/.local/bin/cache-trim.sh >> ~/logs/cache-trim.log 2>&1
set -u
echo "== $(date -u +%FT%TZ) before: $(df -h / | awk 'NR==2{print $5" used, "$4" free"}')"
nice -n 10 find "$HOME/.cache/go-build" -type f -mmin +360 -delete 2>/dev/null
docker builder prune -f --filter until=12h 2>&1 | tail -1
echo "   after: $(df -h / | awk 'NR==2{print $5" used, "$4" free"}')"
