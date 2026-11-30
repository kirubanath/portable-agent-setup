# Add to ~/.zshrc, ~/.profile or ~/.bashrc. Only the lines that serve the agent setup.

# User binaries first, so the Codex guard wrappers in ~/.local/bin win over /usr/bin and Homebrew.
[ -d "$HOME/bin" ] && PATH="$HOME/bin:$PATH"
[ -d "$HOME/.local/bin" ] && PATH="$HOME/.local/bin:$PATH"
export PATH="$PATH:/usr/local/go/bin:$HOME/go/bin"

# Needed for terminal UIs to render cleanly on macOS and Linux.
if [ "$(uname -s)" = "Darwin" ]; then
  export LANG="${LANG:-en_US.UTF-8}"
else
  export LANG="${LANG:-C.UTF-8}"
fi

# Optional: a visible desktop display for headed browser work on a headless Linux machine.
# [ -f ~/.dev-display.sh ] && . ~/.dev-display.sh

# Optional: Asana OAuth client. Put real values in a private file, never in the kit.
# export ASANA_CLIENT_ID=<ASANA_CLIENT_ID>
# export ASANA_CLIENT_SECRET=<ASANA_CLIENT_SECRET>
