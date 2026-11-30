#!/usr/bin/env bash
set -euo pipefail

usage() {
  cat <<'EOF'
Usage: create_docx.sh [options]

Create a .docx from markdown.

Options:
  --file PATH          Path to an existing markdown file
  --text TEXT          Markdown content as a string (use when no file is provided)
  --name NAME          Output document name without extension (default: input basename or "document")
  --output-dir PATH    Directory for the .docx (default: $HOME)
  -h, --help           Show this help message

Examples:
  create_docx.sh --file notes.md
  create_docx.sh --text "# Title\n\nBody" --name "Meeting Notes"
  create_docx.sh --file spec.md --output-dir ~/Documents
EOF
}

MARKDOWN_FILE=""
MARKDOWN_TEXT=""
OUTPUT_NAME=""
OUTPUT_DIR="${HOME}"

while [[ $# -gt 0 ]]; do
  case "$1" in
    --file)
      MARKDOWN_FILE="${2:-}"
      shift 2
      ;;
    --text)
      MARKDOWN_TEXT="${2:-}"
      shift 2
      ;;
    --name)
      OUTPUT_NAME="${2:-}"
      shift 2
      ;;
    --output-dir)
      OUTPUT_DIR="${2:-}"
      shift 2
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    *)
      echo "Unknown option: $1" >&2
      usage >&2
      exit 1
      ;;
  esac
done

if [[ -z "$MARKDOWN_FILE" && -z "$MARKDOWN_TEXT" ]]; then
  echo "Error: provide --file or --text." >&2
  usage >&2
  exit 1
fi

if [[ -n "$MARKDOWN_FILE" && -n "$MARKDOWN_TEXT" ]]; then
  echo "Warning: both --file and --text provided; using --file." >&2
  MARKDOWN_TEXT=""
fi

if ! command -v pandoc >/dev/null 2>&1; then
  echo "Error: pandoc is required. Install with: brew install pandoc" >&2
  exit 1
fi

if [[ -n "$MARKDOWN_FILE" ]]; then
  if [[ ! -f "$MARKDOWN_FILE" ]]; then
    echo "Error: markdown file not found: $MARKDOWN_FILE" >&2
    exit 1
  fi
  if [[ -z "$OUTPUT_NAME" ]]; then
    OUTPUT_NAME="$(basename "$MARKDOWN_FILE" .md)"
  fi
else
  MARKDOWN_FILE="$(mktemp "${TMPDIR:-/tmp}/create-docx.XXXXXX.md")"
  printf '%s\n' "$MARKDOWN_TEXT" > "$MARKDOWN_FILE"
  if [[ -z "$OUTPUT_NAME" ]]; then
    OUTPUT_NAME="document"
  fi
fi

sanitize_name() {
  local raw="$1"
  raw="${raw%.md}"
  raw="${raw%.markdown}"
  raw="$(printf '%s' "$raw" | tr '/\\:' '-' | tr -s ' ' ' ' | sed 's/^[[:space:]]*//;s/[[:space:]]*$//')"
  if [[ -z "$raw" ]]; then
    raw="document"
  fi
  printf '%s' "$raw"
}

OUTPUT_NAME="$(sanitize_name "$OUTPUT_NAME")"
mkdir -p "$OUTPUT_DIR"

OUTPUT_DOCX="${OUTPUT_DIR%/}/${OUTPUT_NAME}.docx"
MARKDOWN_SOURCE="${OUTPUT_DIR%/}/${OUTPUT_NAME}.md"

if [[ "$MARKDOWN_FILE" != "$MARKDOWN_SOURCE" ]]; then
  cp "$MARKDOWN_FILE" "$MARKDOWN_SOURCE"
fi

pandoc "$MARKDOWN_SOURCE" -o "$OUTPUT_DOCX"

echo "MARKDOWN=${MARKDOWN_SOURCE}"
echo "DOCX=${OUTPUT_DOCX}"
