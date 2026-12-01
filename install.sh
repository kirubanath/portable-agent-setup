#!/usr/bin/env bash
# Backwards-compatible wrapper around bin/agent-kit (v2.2.0).
#
#   ./install.sh setup   [--apply] [--update] [--home DIR]   (alias for personal + machine)
#   ./install.sh personal [--apply] [--update] [--home DIR]
#   ./install.sh machine  [--apply] [--update] [--home DIR]
#   ./install.sh models   [--apply] [--home DIR]
#   ./install.sh project <folder> [--apply] [--update]
#   ./install.sh doctor   [--home DIR]

set -euo pipefail

KIT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
APPLY=0
UPDATE=0
TARGET_HOME="$HOME"
ARGS=()

while [[ $# -gt 0 ]]; do
  case "$1" in
    --apply) APPLY=1 ;;
    --update) UPDATE=1 ;;
    --home) TARGET_HOME="$2"; shift ;;
    -h|--help) sed -n '2,9p' "$0" | sed 's/^# \{0,1\}//'; exit 0 ;;
    *) ARGS+=("$1") ;;
  esac
  shift
done

LAYER="${ARGS[0]:-}"
FLAGS=()
(( APPLY == 0 )) && FLAGS+=(--dry-run)
(( UPDATE == 1 )) && FLAGS+=(--update)

case "$LAYER" in
  setup|personal|machine)
    exec bash "$KIT/bin/agent-kit" setup "${FLAGS[@]+"${FLAGS[@]}"}" --home "$TARGET_HOME"
    ;;
  models)
    MODEL_FLAGS=()
    (( APPLY == 0 )) && MODEL_FLAGS+=(--dry-run)
    exec bash "$KIT/bin/agent-kit" models "${MODEL_FLAGS[@]+"${MODEL_FLAGS[@]}"}" --home "$TARGET_HOME"
    ;;
  project|init)
    FOLDER="${ARGS[1]:-}"
    if [[ -z "$FOLDER" ]]; then
      echo "Give the project folder: ./install.sh project <folder> [--apply]" >&2
      exit 2
    fi
    exec bash "$KIT/bin/agent-kit" init "$FOLDER" "${FLAGS[@]+"${FLAGS[@]}"}"
    ;;
  doctor)
    exec bash "$KIT/bin/agent-kit" doctor --home "$TARGET_HOME"
    ;;
  *)
    sed -n '2,9p' "$0" | sed 's/^# \{0,1\}//'
    exit 2
    ;;
esac
