#!/usr/bin/env python3
"""Package-preserving text patch for Jonathan's cover-letter / 1-page / 2-page resume templates.

Usage:
  patch_docx.py --dump TEMPLATE.docx
  patch_docx.py TEMPLATE.docx PLAN.json OUT.docx

PLAN.json: {"paragraphs": [{"from": 3, "text": "..."}, {"from": 9}, ...]}
  - Paragraphs are emitted in plan order; repeating an index clones it, omitting one deletes it.
  - "text" omitted: paragraph copied unchanged.
  - "text" string: placed in the first text run (cleared from the others). A "\t" splits the
    left/right halves across the paragraph's source tab.
  - "text" list: one string per text-bearing run, in order (keeps bold/italic run formatting).
  - "lr": ["Left text", "Right text"] rebuilds a two-sided line (employer/location, title/dates,
    school/location) as left run + one right-aligned tab stop at the text width + right run.
    Use it whenever such a line's text changes: the templates align those lines with padding
    spaces and default tabs, which break as soon as the text length changes.
Only word/document.xml changes; all other parts are copied byte-for-byte.
"""
import copy
import json
import sys
import zipfile
from lxml import etree as ET

NS = {'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
W = '{%s}' % NS['w']
XML_SPACE = '{http://www.w3.org/XML/1998/namespace}space'


def run_text(r):
    return ''.join(r.xpath('./w:t/text()', namespaces=NS))


def set_run(r, value):
    ts = r.findall('w:t', NS)
    if not ts:
        return
    ts[0].text = value
    ts[0].set(XML_SPACE, 'preserve')
    for t in ts[1:]:
        r.remove(t)


def fill(runs, value):
    if not runs:
        if value:
            raise ValueError('no text run available for %r' % value)
        return
    set_run(runs[0], value)
    for r in runs[1:]:
        set_run(r, '')


def apply_text(p, text):
    runs = [r for r in p.findall('w:r', NS) if r.find('w:t', NS) is not None]
    if isinstance(text, list):
        if len(text) != len(runs):
            raise ValueError('expected %d run strings, got %d' % (len(runs), len(text)))
        for r, v in zip(runs, text):
            set_run(r, v)
        return
    if '\t' in text:
        left, right = text.split('\t', 1)
        seq = [e for e in p.iter(W + 't', W + 'tab') if e.getparent().tag == W + 'r']
        cut = next(i for i, e in enumerate(seq) if e.tag == W + 'tab')
        for group, value in ((seq[:cut], left), (seq[cut + 1:], right)):
            ts = [e for e in group if e.tag == W + 't']
            if not ts:
                raise ValueError('no text element for %r' % value)
            ts[0].text = value
            ts[0].set(XML_SPACE, 'preserve')
            for t in ts[1:]:
                t.text = ''
    else:
        fill(runs, text)


AFTER_TABS = {'suppressAutoHyphens', 'kinsoku', 'wordWrap', 'overflowPunct', 'topLinePunct',
              'autoSpaceDE', 'autoSpaceDN', 'bidi', 'adjustRightInd', 'snapToGrid', 'spacing',
              'ind', 'contextualSpacing', 'mirrorIndents', 'suppressOverlap', 'jc',
              'textDirection', 'textAlignment', 'textboxTightWrap', 'outlineLvl', 'divId',
              'cnfStyle', 'rPr', 'sectPr', 'pPrChange'}


def text_width(root):
    sect = root.find('.//w:sectPr', NS)
    page = int(sect.find('w:pgSz', NS).get(W + 'w'))
    mar = sect.find('w:pgMar', NS)
    return page - int(mar.get(W + 'left')) - int(mar.get(W + 'right'))


def make_run(rpr, child):
    r = ET.Element(W + 'r')
    if rpr is not None:
        r.append(copy.deepcopy(rpr))
    r.append(child)
    return r


def apply_lr(p, left, right, width):
    runs = [r for r in p.findall('w:r', NS) if run_text(r).strip()]
    if not runs:
        raise ValueError('no text runs to take formatting from')
    lrpr, rrpr = runs[0].find('w:rPr', NS), runs[-1].find('w:rPr', NS)
    for r in p.findall('w:r', NS):
        p.remove(r)
    ppr = p.find('w:pPr', NS)
    if ppr is None:
        ppr = ET.SubElement(p, W + 'pPr')
        p.remove(ppr)
        p.insert(0, ppr)
    old = ppr.find('w:tabs', NS)
    if old is not None:
        ppr.remove(old)
    tabs = ET.Element(W + 'tabs')
    ET.SubElement(tabs, W + 'tab', {W + 'val': 'right', W + 'pos': str(width)})
    after = next((c for c in ppr if ET.QName(c).localname in AFTER_TABS), None)
    if after is None:
        ppr.append(tabs)
    else:
        after.addprevious(tabs)
    for rpr, child in ((lrpr, ET.Element(W + 't')), (rrpr, ET.Element(W + 'tab')),
                       (rrpr, ET.Element(W + 't'))):
        p.append(make_run(rpr, child))
    ts = p.findall('w:r/w:t', NS)
    for t, value in zip(ts, (left, right)):
        t.text = value
        t.set(XML_SPACE, 'preserve')


def body_paragraphs(root):
    return root.find('w:body', NS).findall('w:p', NS)


def dump(path):
    root = ET.fromstring(zipfile.ZipFile(path).read('word/document.xml'))
    for i, p in enumerate(body_paragraphs(root)):
        runs = [run_text(r) for r in p.findall('w:r', NS) if r.find('w:t', NS) is not None]
        tab = ' [tab]' if p.find('.//w:tab', NS) is not None else ''
        print(i, tab, json.dumps(runs, ensure_ascii=False)[:220])


def patch(template, plan_path, out):
    plan = json.load(open(plan_path))
    src = zipfile.ZipFile(template)
    root = ET.fromstring(src.read('word/document.xml'))
    body = root.find('w:body', NS)
    originals = body_paragraphs(root)
    width = text_width(root)
    new, seen = [], set()
    for item in plan['paragraphs']:
        p = copy.deepcopy(originals[item['from']])
        if item['from'] in seen:  # clones must not share Word's paragraph ids
            for attr in [a for a in p.attrib if a.endswith('}paraId') or a.endswith('}textId')]:
                del p.attrib[attr]
        seen.add(item['from'])
        if 'lr' in item:
            apply_lr(p, item['lr'][0], item['lr'][1], width)
        elif 'text' in item:
            apply_text(p, item['text'])
        new.append(p)
    anchor = originals[0].getprevious()
    for p in originals:
        body.remove(p)
    insert_at = 0 if anchor is None else list(body).index(anchor) + 1
    for offset, p in enumerate(new):
        body.insert(insert_at + offset, p)
    xml = ET.tostring(root, xml_declaration=True, encoding='UTF-8', standalone=True)
    with zipfile.ZipFile(out, 'w') as dst:
        for info in src.infolist():
            data = xml if info.filename == 'word/document.xml' else src.read(info.filename)
            dst.writestr(info, data)


if __name__ == '__main__':
    if sys.argv[1] == '--dump':
        dump(sys.argv[2])
    else:
        patch(sys.argv[1], sys.argv[2], sys.argv[3])
