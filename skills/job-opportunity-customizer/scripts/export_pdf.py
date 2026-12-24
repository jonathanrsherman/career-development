#!/usr/bin/env python3
"""
export_pdf.py - Lossless DOCX to PDF exporter for macOS using native Microsoft Word.
Falls back to LibreOffice if Word is not installed.
Also audits resulting PDF page count against target page constraints.
"""

from __future__ import annotations

import argparse
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path


def get_pdf_page_count(pdf_path: str | Path) -> int:
    """Accurately count pages in a PDF file."""
    pdf_path = Path(pdf_path)
    if not pdf_path.exists():
        return 0

    # 1. Try macOS mdls metadata
    try:
        res = subprocess.run(
            ["mdls", "-name", "kMDItemNumberOfPages", str(pdf_path)],
            capture_output=True,
            text=True,
            check=False,
        )
        match = re.search(r"kMDItemNumberOfPages\s*=\s*(\d+)", res.stdout)
        if match:
            return int(match.group(1))
    except Exception:
        pass

    # 2. Try pdfinfo if installed
    try:
        res = subprocess.run(
            ["pdfinfo", str(pdf_path)],
            capture_output=True,
            text=True,
            check=False,
        )
        match = re.search(r"Pages:\s*(\d+)", res.stdout)
        if match:
            return int(match.group(1))
    except Exception:
        pass

    # 3. Direct binary inspection for /Type /Page
    try:
        with open(pdf_path, "rb") as f:
            data = f.read()
        pages = len(re.findall(rb"/Type\s*/Page\b", data))
        if pages > 0:
            return pages
    except Exception:
        pass

    return 0


def convert_via_word_applescript(docx_path: Path, pdf_path: Path) -> bool:
    """Use macOS Microsoft Word via osascript for 100% faithful font rendering."""
    abs_docx = docx_path.resolve()
    abs_pdf = pdf_path.resolve()

    apple_script = f'''
tell application "Microsoft Word"
    open "{abs_docx}"
    save as active document file name "{abs_pdf}" file format format PDF
    close active document saving no
end tell
'''
    try:
        res = subprocess.run(
            ["osascript", "-e", apple_script],
            capture_output=True,
            text=True,
            timeout=30,
            check=False,
        )
        if res.returncode == 0 and abs_pdf.exists() and abs_pdf.stat().st_size > 0:
            return True
        else:
            print(f"Word export notice: {res.stderr.strip()}", file=sys.stderr)
            return False
    except Exception as e:
        print(f"Word export error: {e}", file=sys.stderr)
        return False


def convert_via_libreoffice(docx_path: Path, pdf_path: Path) -> bool:
    """Fallback to LibreOffice in headless mode."""
    soffice = shutil.which("soffice") or shutil.which("libreoffice")
    if not soffice:
        return False

    out_dir = pdf_path.parent
    try:
        res = subprocess.run(
            [soffice, "--headless", "--convert-to", "pdf", str(docx_path), "--outdir", str(out_dir)],
            capture_output=True,
            text=True,
            timeout=30,
            check=False,
        )
        default_pdf = out_dir / (docx_path.stem + ".pdf")
        if default_pdf.exists() and default_pdf != pdf_path:
            shutil.move(str(default_pdf), str(pdf_path))
        return pdf_path.exists() and pdf_path.stat().st_size > 0
    except Exception as e:
        print(f"LibreOffice export error: {e}", file=sys.stderr)
        return False


def main() -> None:
    parser = argparse.ArgumentParser(description="Export DOCX to PDF and verify page count.")
    parser.add_argument("docx", help="Path to input .docx file")
    parser.add_argument("-o", "--output", help="Path to output .pdf file (default: same name with .pdf)")
    parser.add_argument(
        "--expected-pages",
        type=int,
        default=None,
        help="Target page count to validate (e.g., 1 for cover letter / 1P resume, 2 for 2P resume)",
    )

    args = parser.parse_args()
    docx_path = Path(args.docx)
    if not docx_path.exists():
        print(f"Error: file not found: {docx_path}", file=sys.stderr)
        sys.exit(1)

    pdf_path = Path(args.output) if args.output else docx_path.with_suffix(".pdf")
    pdf_path.parent.mkdir(parents=True, exist_ok=True)

    print(f"Converting '{docx_path.name}' to '{pdf_path.name}'...")
    success = convert_via_word_applescript(docx_path, pdf_path)
    if not success:
        print("Microsoft Word conversion unavailable or failed. Trying LibreOffice...", file=sys.stderr)
        success = convert_via_libreoffice(docx_path, pdf_path)

    if not success:
        print("Error: Failed to generate PDF with available renderers.", file=sys.stderr)
        sys.exit(1)

    page_count = get_pdf_page_count(pdf_path)
    file_size_kb = pdf_path.stat().st_size / 1024
    print(f"✅ Generated: {pdf_path} ({file_size_kb:.1f} KB, {page_count} page{'s' if page_count != 1 else ''})")

    if args.expected_pages is not None:
        if page_count == args.expected_pages:
            print(f"✅ Page count matches expected target ({args.expected_pages} page{'s' if args.expected_pages != 1 else ''}).")
        else:
            print(
                f"⚠️ WARNING: Page count mismatch! Expected {args.expected_pages} page(s), but generated document has {page_count} page(s).",
                file=sys.stderr,
            )
            print("Please adjust text length or bullet counts to achieve strict pagination.", file=sys.stderr)
            sys.exit(2)


if __name__ == "__main__":
    main()
