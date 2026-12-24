#!/bin/bash
# Export a DOCX to PDF through Microsoft Word, then render one PNG per page for visual QA.
# Usage: render.sh path/to/file.docx QA_DIR
#   -> writes file.pdf next to the DOCX and QA_DIR/<name>-p<N>.png for every page.
# Word's sandbox only lets it save directly into ~/Downloads, so the export is staged there.
set -euo pipefail
SRC="$(cd "$(dirname "$1")" && pwd)/$(basename "$1")"
QA="$2"; mkdir -p "$QA"
STAGE="$HOME/Downloads/_jat_render_$$.docx"; SPDF="${STAGE%.docx}.pdf"
cp "$SRC" "$STAGE"; rm -f "$SPDF"
osascript <<APPLESCRIPT
with timeout of 120 seconds
tell application "Microsoft Word"
  open (POSIX file "$STAGE")
  set d to active document
  save as d file name "$SPDF" file format format PDF
  close d saving no
end tell
end timeout
APPLESCRIPT
PDF="${SRC%.docx}.pdf"; mv "$SPDF" "$PDF"; rm -f "$STAGE"
VENV_PY="$(dirname "$0")/../.venv/bin/python"
"$VENV_PY" "$(dirname "$0")/pdf_pages.py" "$PDF" "$QA/$(basename "${SRC%.docx}")"
