#!/usr/bin/env bash
# Install what md-to-pdf needs, into a virtualenv inside the skill folder.
# Self-contained on purpose: nothing is installed into system Python, so this
# works on Homebrew/Debian pythons that refuse system-wide installs (PEP 668).
# Safe to re-run.
set -euo pipefail

SKILL_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
VENV="$SKILL_DIR/.venv"
BASE_PY="${PYTHON:-python3}"

if ! command -v "$BASE_PY" >/dev/null 2>&1; then
  echo "error: python3 not found. Install Python 3.10+ and re-run." >&2
  exit 1
fi

echo "==> Creating virtualenv at $VENV"
"$BASE_PY" -m venv "$VENV" || {
  echo "error: cannot create isolated virtualenv at $VENV. Repair Python venv support or choose PYTHON=/path/to/python, then retry. No packages were installed." >&2
  exit 1
}
PY="$VENV/bin/python3"
[ -x "$PY" ] || { echo "error: virtualenv interpreter missing: $PY" >&2; exit 1; }
echo "==> Python packages"
"$PY" -m pip install --quiet --upgrade pip
"$PY" -m pip install --quiet markdown pymdown-extensions pygments pyyaml playwright pypdf

echo "==> Chromium for Playwright (~150 MB, cached and shared between projects)"
"$PY" -m playwright install chromium || \
  echo "    WARNING: Chromium download failed — re-run 'scripts/setup.sh' when online"

echo "==> Vendoring mermaid (so diagrams render without network access)"
VENDOR="$SKILL_DIR/assets/vendor"
mkdir -p "$VENDOR"
if [ -f "$VENDOR/mermaid.min.js" ]; then
  echo "    already vendored"
elif command -v npm >/dev/null 2>&1; then
  TMP="$(mktemp -d)"
  ( cd "$TMP" && npm install --silent --no-audit --no-fund mermaid@11 >/dev/null 2>&1 ) || true
  if [ -f "$TMP/node_modules/mermaid/dist/mermaid.min.js" ]; then
    cp "$TMP/node_modules/mermaid/dist/mermaid.min.js" "$VENDOR/mermaid.min.js"
    echo "    vendored ($(du -h "$VENDOR/mermaid.min.js" | cut -f1))"
  else
    echo "    npm install failed — the jsDelivr CDN fallback will be used instead"
  fi
  rm -rf "$TMP"
else
  echo "    npm not found — the jsDelivr CDN fallback will be used (needs network)"
fi

echo "==> Optional: KaTeX, for \$math\$ in documents"
if [ ! -f "$VENDOR/katex/katex.min.js" ] && command -v npm >/dev/null 2>&1; then
  TMP="$(mktemp -d)"
  ( cd "$TMP" && npm install --silent --no-audit --no-fund katex >/dev/null 2>&1 ) || true
  if [ -d "$TMP/node_modules/katex/dist" ]; then
    cp -R "$TMP/node_modules/katex/dist" "$VENDOR/katex"
    echo "    vendored KaTeX"
  else
    echo "    skipped — math will be left as plain text"
  fi
  rm -rf "$TMP"
fi

echo
exec "$SKILL_DIR/scripts/md2pdf" --check
