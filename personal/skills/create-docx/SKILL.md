---
name: create-docx
description: Converts markdown or pasted text into a formatted .docx file using pandoc. Use when the user asks to create a docx, convert markdown to Word, or turn pasted text into a document file.
---

# Create DOCX

Convert markdown (file or pasted text) into a formatted `.docx` and save it locally.

## When to use

- User asks to "create a docx", "convert to Word", or "make a document file"
- User provides markdown content in chat or points to a `.md` file
- User wants headings, bold text, and bullet lists preserved in a shareable document

## Default behavior

1. Save markdown source alongside the output (same basename, `.md`)
2. Convert to `.docx` with **pandoc**
3. Write outputs to **`$HOME`** unless the user specifies another directory

## Workflow

### 1. Determine input

| Input | Action |
|-------|--------|
| Markdown file path | Use `--file` |
| Pasted text in chat | Pass with `--text` or write to a temp file first |
| Both | Prefer the file |

### 2. Determine output location

- Default: `$HOME`
- User-specified: pass `--output-dir /path/to/dir`
- Derive `--name` from the document title or filename (without extension)

### 3. Run the script

```bash
chmod +x ~/.agents/skills/create-docx/scripts/create_docx.sh

~/.agents/skills/create-docx/scripts/create_docx.sh \
  --file /path/to/input.md \
  --name "Document Title" \
  --output-dir "$HOME"
```

For pasted text:

```bash
~/.agents/skills/create-docx/scripts/create_docx.sh \
  --text "$(cat <<'EOF'
# Title

Body content here.
EOF
)" \
  --name "Document Title" \
  --output-dir "$HOME"
```

The script prints machine-readable paths:

```
MARKDOWN=/Users/you/Document Title.md
DOCX=/Users/you/Document Title.docx
```

Report both paths to the user when done.

## Prerequisites

- **pandoc** must be installed (`brew install pandoc`)

## Agent checklist

```
Task Progress:
- [ ] Identify input (file vs pasted text)
- [ ] Confirm output directory (default: $HOME)
- [ ] Choose document name
- [ ] Run create_docx.sh
- [ ] Report local .md and .docx paths
```

## Do not

- Store skills in `~/.cursor/skills-cursor/` (reserved for Cursor built-ins)

## Examples

**From markdown file, home folder:**

```bash
~/.agents/skills/create-docx/scripts/create_docx.sh \
  --file ~/invoice-email-workflows.md \
  --output-dir "$HOME"
```

**From pasted chat content, custom folder:**

```bash
~/.agents/skills/create-docx/scripts/create_docx.sh \
  --text "$(cat <<'EOF'
# Invoice Email Workflows

## 1. Standard Workflow
...
EOF
)" \
  --name "Invoice Email Workflows" \
  --output-dir ~/Documents
```
