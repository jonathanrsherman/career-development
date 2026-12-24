#!/usr/bin/env python3
"""Structural QA for tailored documents built from the bundled templates.

Usage:
  verify.py --kind cover-letter|resume-1page|resume-2page OUT.docx OUT.pdf [--kind ... DOCX PDF]

Checks, per document:
  - PDF page count matches the template (cover letter 1, 1-page resume 1, 2-page resume 2)
  - no package part added/removed; only word/document.xml changed
  - section geometry (page size, margins, header reference) unchanged
  - every text run uses a (font, size) pair that already exists in the template
  - no template placeholder text left behind (cover letter)
It is not a fact check and does not replace looking at the rendered pages.
"""
import argparse
import logging
import sys
from pathlib import Path
from zipfile import ZipFile
from lxml import etree as ET
from pypdf import PdfReader

logging.getLogger('pypdf').setLevel(logging.ERROR)
NS = {'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
W = '{' + NS['w'] + '}'
ASSETS = Path(__file__).resolve().parents[1] / 'assets'
KINDS = {
    'cover-letter': ('cover-letter-template.docx', 1),
    'resume-1page': ('resume-1page-template.docx', 1),
    'resume-2page': ('resume-2page-template.docx', 2),
}
PLACEHOLDERS = ['your open', 'at your company', 'your company', 'To Whom It May Concern',
                '20 September 2026']


def run_styles(root):
    styles = set()
    for r in root.iter(W + 'r'):
        if not ''.join(r.xpath('./w:t/text()', namespaces=NS)).strip():
            continue
        font = r.find('w:rPr/w:rFonts', NS)
        size = r.find('w:rPr/w:sz', NS)
        styles.add((None if font is None else font.get(W + 'ascii'),
                    None if size is None else size.get(W + 'val')))
    return styles


def audit(kind, docx, pdf):
    template, pages_expected = KINDS[kind]
    errors, warnings = [], []
    with ZipFile(docx) as z, ZipFile(ASSETS / template) as ref:
        if set(z.namelist()) != set(ref.namelist()):
            errors.append('package parts added/removed vs. template')
        changed = [n for n in set(z.namelist()) & set(ref.namelist())
                   if z.read(n) != ref.read(n) and n != 'word/document.xml']
        if changed:
            errors.append('preserve-only parts changed: ' + ', '.join(sorted(changed)))
        root = ET.fromstring(z.read('word/document.xml'))
        refroot = ET.fromstring(ref.read('word/document.xml'))
    a, b = root.findall('.//w:sectPr', NS), refroot.findall('.//w:sectPr', NS)
    if len(a) != len(b) or any(ET.tostring(x) != ET.tostring(y) for x, y in zip(a, b)):
        errors.append('section geometry changed (page size/margins/header)')
    extra = run_styles(root) - run_styles(refroot)
    if extra:
        errors.append(f'new font/size combinations not in template: {sorted(extra, key=str)}')
    body = ' '.join(root.xpath('//w:body//w:t/text()', namespaces=NS))
    if kind == 'cover-letter':
        for ph in PLACEHOLDERS:
            if ph.lower() in body.lower():
                warnings.append(f'template text still present: "{ph}"')
    pages = len(PdfReader(pdf).pages)
    if pages != pages_expected:
        errors.append(f'PDF has {pages} page(s); expected exactly {pages_expected}')
    return pages, errors, warnings


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--kind', action='append', nargs=3, metavar=('KIND', 'DOCX', 'PDF'), required=True)
    failed = False
    for kind, docx, pdf in ap.parse_args().kind:
        if kind not in KINDS:
            sys.exit(f'unknown kind {kind}; use one of {", ".join(KINDS)}')
        pages, errors, warnings = audit(kind, Path(docx), Path(pdf))
        status = 'FAIL' if errors else 'PASS'
        failed |= bool(errors)
        print(f'[{status}] {kind}: {Path(docx).name} ({pages} page{"s" if pages != 1 else ""})')
        for e in errors:
            print('   error:', e)
        for w in warnings:
            print('   warning:', w)
    sys.exit(1 if failed else 0)


if __name__ == '__main__':
    main()
