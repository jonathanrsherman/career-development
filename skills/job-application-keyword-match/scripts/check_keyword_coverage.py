#!/usr/bin/env python3
"""Check visible document terminology; this is not an ATS scoring engine."""
import argparse
import json
import re
import sys
import unicodedata
from pathlib import Path
from zipfile import ZipFile
from xml.etree import ElementTree as ET

W = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'

def normalize(value):
    value = unicodedata.normalize('NFKC', value).casefold()
    value = value.translate(str.maketrans({c: '-' for c in '\u2010\u2011\u2012\u2013\u2014\u2212'}))
    return re.sub(r'\s+', ' ', value).strip()

def extract(path):
    if path.suffix.lower() == '.docx':
        with ZipFile(path) as package:
            root = ET.fromstring(package.read('word/document.xml'))
            # Body paragraphs include table cells and visible text boxes. Avoid
            # metadata, deleted text and hidden runs when counting keywords.
            paragraphs = []
            for paragraph in root.iter(W + 'p'):
                fragments = []
                for run in paragraph.findall('.//' + W + 'r'):
                    properties = run.find(W + 'rPr')
                    hidden = [] if properties is None else [properties.find(W + key) for key in ('vanish', 'webHidden')]
                    if any(node is not None and node.get(W + 'val', 'true').lower() not in ('false', '0', 'off') for node in hidden):
                        continue
                    for node in run:
                        if node.tag == W + 't':
                            fragments.append(node.text or '')
                        elif node.tag in (W + 'tab', W + 'br'):
                            fragments.append(' ')
                paragraphs.append(''.join(fragments))
            return '\n'.join(paragraphs)
    if path.suffix.lower() == '.pdf':
        from pypdf import PdfReader
        return '\n'.join(page.extract_text() or '' for page in PdfReader(path).pages)
    if path.suffix.lower() in ('.txt', '.md'):
        return path.read_text(encoding='utf-8')
    raise ValueError('Supported artifacts: .docx, .pdf, .txt, .md')

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--keywords', required=True, type=Path)
    parser.add_argument('--report', type=Path)
    parser.add_argument('artifacts', nargs='+', type=Path)
    args = parser.parse_args()
    try:
        raw = json.loads(args.keywords.read_text(encoding='utf-8'))
        if not isinstance(raw, list) or not raw or any(not isinstance(x, str) or not x.strip() for x in raw):
            raise ValueError('Keywords must be a nonempty JSON array of nonempty strings')
        terms = list(dict.fromkeys(normalize(x) for x in raw))
        results = []
        for path in args.artifacts:
            text = normalize(extract(path))
            missing = [term for term in terms if not re.search(r'(?<!\w)' + re.escape(term) + r'(?!\w)', text)]
            results.append({'artifact': str(path.resolve()), 'keyword_count': len(terms), 'present_count': len(terms) - len(missing), 'coverage_percent': round(100 * (len(terms) - len(missing)) / len(terms), 2), 'missing_keywords': missing})
        report = {'metric': 'Posting-keyword inclusion; not an ATS score', 'artifacts': results}
        if args.report:
            args.report.write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8')
        print(json.dumps(report, indent=2))
        return int(any(item['missing_keywords'] for item in results))
    except Exception as error:
        print(f'Keyword check failed: {error}', file=sys.stderr)
        return 2

if __name__ == '__main__':
    raise SystemExit(main())
