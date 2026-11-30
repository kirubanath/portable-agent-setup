#!/usr/bin/env bash
# Installs the kit. It shows the plan by default. Add --apply to copy the files.
# By default it never replaces a file that you already have. Add --update to overwrite kit-owned files and skills.
#
#   ./install.sh personal            your rules, skills and agent roles   -> ~/.claude, ~/.agents
#   ./install.sh machine             Claude, Codex, Cursor and guards     -> ~/.claude, ~/.codex, ~/.cursor, ~/.local/bin
#   ./install.sh project <folder>    prompts, templates and task files    -> <folder>
#
# Options:  --apply   copy the files (without it, nothing changes)
#           --update  replace existing files and skills from the kit
#           --home D  use D in place of your home folder (for a test)
set -euo pipefail

KIT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
APPLY=0
UPDATE=0
TARGET_HOME="$HOME"
ARGS=()
while [ $# -gt 0 ]; do
  case "$1" in
    --apply) APPLY=1 ;;
    --update) UPDATE=1 ;;
    --home) TARGET_HOME="$2"; shift ;;
    -h|--help) sed -n '2,12p' "$0" | sed 's/^# \{0,1\}//'; exit 0 ;;
    *) ARGS+=("$1") ;;
  esac
  shift
done
LAYER="${ARGS[0]:-}"
NEW=0; UPDATED=0; KEPT=0

# put <source file> <target file> [mode]
put() {
  local src="$1" dst="$2" mode="${3:-}"
  if [ -e "$dst" ] || [ -L "$dst" ]; then
    if [ "$UPDATE" = 0 ]; then
      KEPT=$((KEPT + 1)); echo "  kept yours  $dst"; return
    fi
    UPDATED=$((UPDATED + 1)); echo "  updated     $dst"
  else
    NEW=$((NEW + 1)); echo "  new         $dst"
  fi
  if [ "$APPLY" = 1 ]; then
    mkdir -p "$(dirname "$dst")"
    rm -f "$dst"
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
  if [ -e "$dst" ] || [ -L "$dst" ]; then
    if [ "$UPDATE" = 0 ]; then
      KEPT=$((KEPT + 1)); echo "  kept yours  $dst"
    else
      UPDATED=$((UPDATED + 1)); echo "  updated     $dst"
      if [ "$APPLY" = 1 ]; then
        rm -rf "$dst"
        mkdir -p "$(dirname "$dst")"
        cp -a "$src" "$dst"
      fi
    fi
  else
    NEW=$((NEW + 1)); echo "  new         $dst"
    if [ "$APPLY" = 1 ]; then mkdir -p "$(dirname "$dst")"; cp -a "$src" "$dst"; fi
  fi
  if [ "$APPLY" = 1 ]; then
    mkdir -p "$(dirname "$link")"
    if [ -L "$link" ] || [ "$UPDATE" = 1 ]; then
      rm -rf "$link"
    fi
    if [ ! -e "$link" ] && [ ! -L "$link" ]; then
      ln -s "$dst" "$link"
    fi
  fi
}

# link_orca_profiles: wire LESSONS.md and agents into active macOS Orca Claude profiles
link_orca_profiles() {
  local orca_base="$TARGET_HOME/Library/Application Support/orca/claude-profiles"
  [ -d "$orca_base" ] || return 0
  local prof
  for prof in "$orca_base"/*; do
    [ -d "$prof" ] && [ -f "$prof/profile.json" ] && [ -d "$prof/home" ] || continue
    echo "  orca link   $prof/home/{LESSONS.md,agents,skills}"
    if [ "$APPLY" = 1 ]; then
      ln -sfn "$TARGET_HOME/.claude/LESSONS.md" "$prof/home/LESSONS.md"
      rm -rf "$prof/home/agents"
      ln -s "$TARGET_HOME/.claude/agents" "$prof/home/agents"
      ln -sfn "$TARGET_HOME/.claude/skills" "$prof/home/skills"
    fi
  done
}

# sync_orca_machine: copy statusline and settings into active macOS Orca Claude profiles
sync_orca_machine() {
  local orca_base="$TARGET_HOME/Library/Application Support/orca/claude-profiles"
  [ -d "$orca_base" ] || return 0
  local prof
  for prof in "$orca_base"/*; do
    [ -d "$prof" ] && [ -f "$prof/profile.json" ] && [ -d "$prof/home" ] || continue
    echo "  orca sync   $prof/home/{settings.json,statusline-command.sh}"
    if [ "$APPLY" = 1 ]; then
      [ -f "$TARGET_HOME/.claude/settings.json" ] && cp "$TARGET_HOME/.claude/settings.json" "$prof/home/settings.json"
      if [ -f "$TARGET_HOME/.claude/statusline-command.sh" ]; then
        cp "$TARGET_HOME/.claude/statusline-command.sh" "$prof/home/statusline-command.sh"
        chmod 755 "$prof/home/statusline-command.sh"
      fi
    fi
  done
}

# put_cursor_rule: install Cursor global rule with TARGET_HOME substituted
put_cursor_rule() {
  local dst="$TARGET_HOME/.cursor/rules/working-style.mdc"
  if [ -e "$dst" ] || [ -L "$dst" ]; then
    if [ "$UPDATE" = 0 ]; then
      KEPT=$((KEPT + 1)); echo "  kept yours  $dst"; return
    fi
    UPDATED=$((UPDATED + 1)); echo "  updated     $dst"
  else
    NEW=$((NEW + 1)); echo "  new         $dst"
  fi
  if [ "$APPLY" = 1 ]; then
    mkdir -p "$(dirname "$dst")"
    sed "s|<HOME>|$TARGET_HOME|g" "$KIT/machine/cursor/working-style.mdc" > "$dst"
  fi
}

case "$LAYER" in
  personal)
    echo "Personal layer -> $TARGET_HOME"
    put "$KIT/personal/CLAUDE.md"  "$TARGET_HOME/.claude/CLAUDE.md"
    put "$KIT/personal/LESSONS.md" "$TARGET_HOME/.claude/LESSONS.md"
    put_tree "$KIT/personal/agents" "$TARGET_HOME/.claude/agents"
    for s in "$KIT"/personal/skills/*/; do put_skill "${s%/}"; done
    link_orca_profiles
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
    put_cursor_rule
    sync_orca_machine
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
  echo "Done: $NEW new, $UPDATED updated, $KEPT kept as they were."
else
  echo "Plan only: $NEW new, $UPDATED to update, $KEPT kept. Nothing changed. Add --apply to do it."
fi
