#!/usr/bin/env bash
# Installs the kit. It shows the plan by default. Add --apply to copy the files.
# It never replaces a file that you already have. It reports "kept yours" and moves on.
#
#   ./install.sh personal            your rules, skills and agent roles   -> ~/.claude, ~/.agents
#   ./install.sh machine             Claude and Codex settings and guards -> ~/.claude, ~/.codex, ~/.local/bin
#   ./install.sh project <folder>    prompts, templates and task files    -> <folder>
#
# Options:  --apply   copy the files (without it, nothing changes)
#           --home D  use D in place of your home folder (for a test)
set -euo pipefail

KIT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
APPLY=0
TARGET_HOME="$HOME"
ARGS=()
while [ $# -gt 0 ]; do
  case "$1" in
    --apply) APPLY=1 ;;
    --home) TARGET_HOME="$2"; shift ;;
    -h|--help) sed -n '2,12p' "$0" | sed 's/^# \{0,1\}//'; exit 0 ;;
    *) ARGS+=("$1") ;;
  esac
  shift
done
LAYER="${ARGS[0]:-}"
NEW=0; KEPT=0

# put <source file> <target file> [mode]
put() {
  local src="$1" dst="$2" mode="${3:-}"
  if [ -e "$dst" ] || [ -L "$dst" ]; then
    KEPT=$((KEPT + 1)); echo "  kept yours  $dst"; return
  fi
  NEW=$((NEW + 1)); echo "  new         $dst"
  if [ "$APPLY" = 1 ]; then
    mkdir -p "$(dirname "$dst")"
    cp "$src" "$dst"
    if [ -n "$mode" ]; then chmod "$mode" "$dst"; fi
  fi
}

# put_tree <source folder> <target folder>: every file, same relative path
put_tree() {
  local src="$1" dst="$2" f
  while IFS= read -r -d '' f; do
    put "$f" "$dst/${f#"$src"/}"
  done < <(find "$src" -type f -print0 | sort -z)
}

# put_skill <skill folder>: the whole folder, plus a link so Claude Code finds it
put_skill() {
  local src="$1" name dst link
  name="$(basename "$src")"
  dst="$TARGET_HOME/.agents/skills/$name"
  link="$TARGET_HOME/.claude/skills/$name"
  if [ -L "$dst" ] && [ ! -e "$dst" ]; then
    KEPT=$((KEPT + 1)); echo "  dangling link, kept  $dst"
  elif [ -e "$dst" ]; then
    KEPT=$((KEPT + 1)); echo "  kept yours  $dst"
  else
    NEW=$((NEW + 1)); echo "  new         $dst"
    if [ "$APPLY" = 1 ]; then mkdir -p "$(dirname "$dst")"; cp -a "$src" "$dst"; fi
  fi
  if [ ! -e "$link" ] && [ ! -L "$link" ] && [ "$APPLY" = 1 ]; then
    mkdir -p "$(dirname "$link")"; ln -s "$dst" "$link"
  fi
}

case "$LAYER" in
  personal)
    echo "Personal layer -> $TARGET_HOME"
    put "$KIT/personal/CLAUDE.md"  "$TARGET_HOME/.claude/CLAUDE.md"
    put "$KIT/personal/LESSONS.md" "$TARGET_HOME/.claude/LESSONS.md"
    put_tree "$KIT/personal/agents" "$TARGET_HOME/.claude/agents"
    for s in "$KIT"/personal/skills/*/; do put_skill "${s%/}"; done
    ;;
  machine)
    echo "Machine layer -> $TARGET_HOME"
    put "$KIT/machine/claude/settings.template.json" "$TARGET_HOME/.claude/settings.json"
    put "$KIT/machine/claude/statusline-command.sh"  "$TARGET_HOME/.claude/statusline-command.sh" 755
    put "$KIT/machine/codex/AGENTS.md"            "$TARGET_HOME/.codex/AGENTS.md"
    put "$KIT/machine/codex/config.template.toml" "$TARGET_HOME/.codex/config.toml"
    put "$KIT/machine/codex/hooks.json"           "$TARGET_HOME/.codex/hooks.json"
    put "$KIT/machine/codex/guards/guard.rules"   "$TARGET_HOME/.codex/rules/guard.rules"
    for g in git docker make ssh aws; do
      put "$KIT/machine/codex/guards/$g" "$TARGET_HOME/.local/bin/$g" 755
    done
    echo "  Then do the steps in machine/MACHINE.md: tools, MCP servers, plugins, placeholders."
    ;;
  project)
    P="${ARGS[1]:-}"
    if [ -z "$P" ]; then echo "Give the project folder: ./install.sh project <folder>"; exit 2; fi
    echo "Project layer -> $P"
    put_tree "$KIT/project/prompts"       "$P/prompts"
    put_tree "$KIT/project/examples"      "$P/prompts/examples"
    put_tree "$KIT/project/docs_template" "$P/docs_template"
    put_tree "$KIT/project/tasks"         "$P/tasks"
    put_tree "$KIT/project/scripts"       "$P/scripts"
    put "$KIT/project/AGENTS.template.md" "$P/AGENTS.md"
    put "$KIT/project/HOW-IT-WORKS.md"    "$P/prompts/HOW-IT-WORKS.md"
    put "$KIT/project/CLAUDE.template.md" "$P/CLAUDE.md"
    put "$KIT/machine/claude/project-settings.template.json" "$P/.claude/settings.json"
    echo "  Then fill the placeholders: grep -rn '<[A-Z_]*>' \"$P/AGENTS.md\" \"$P/prompts\""
    ;;
  *)
    sed -n '2,12p' "$0" | sed 's/^# \{0,1\}//'; exit 2 ;;
esac

echo
if [ "$APPLY" = 1 ]; then
  echo "Done: $NEW copied, $KEPT kept as they were."
else
  echo "Plan only: $NEW to copy, $KEPT already there. Nothing changed. Add --apply to do it."
fi
