#!/bin/bash
# Create the skill's Python environment (lxml, pypdf, python-docx). Safe to re-run.
set -euo pipefail
cd "$(dirname "$0")"
python3 -m venv .venv
.venv/bin/pip install -q --upgrade pip
.venv/bin/pip install -q lxml pypdf python-docx
echo "Ready: $(pwd)/.venv"
