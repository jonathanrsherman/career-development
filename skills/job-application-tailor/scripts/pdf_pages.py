#!/usr/bin/env python3
"""Render every page of a PDF to PNG with Quick Look (qlmanage renders only page 1, so split first).

Usage: pdf_pages.py FILE.pdf OUT_PREFIX   -> OUT_PREFIX-p1.png, OUT_PREFIX-p2.png, ...
"""
import os
import subprocess
import sys
import tempfile
import logging
from pypdf import PdfReader, PdfWriter

logging.getLogger("pypdf").setLevel(logging.ERROR)

pdf, prefix = sys.argv[1], sys.argv[2]
reader = PdfReader(pdf)
with tempfile.TemporaryDirectory() as tmp:
    for i, page in enumerate(reader.pages, 1):
        single = os.path.join(tmp, f'p{i}.pdf')
        w = PdfWriter()
        w.add_page(page)
        with open(single, 'wb') as fh:
            w.write(fh)
        subprocess.run(['qlmanage', '-t', '-s', '1700', '-o', tmp, single],
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
        os.replace(os.path.join(tmp, f'p{i}.pdf.png'), f'{prefix}-p{i}.png')
print(f'pdf={pdf} pages={len(reader.pages)} png={prefix}-p*.png')
