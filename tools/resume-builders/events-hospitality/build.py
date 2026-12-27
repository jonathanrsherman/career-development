import copy, sys, importlib.util
import docx
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

src, out, cpath = sys.argv[1], sys.argv[2], sys.argv[3]
spec = importlib.util.spec_from_file_location("c", cpath); C = importlib.util.module_from_spec(spec); spec.loader.exec_module(C)

d = docx.Document(src)
P = d.paragraphs
proto = {k: copy.deepcopy(P[i]._p) for k, i in dict(top=0, hdr=1, sp_bold=2, summary=3, sp=4, company=7, title=8, bullet=9, blank=12, skill=61).items()}
body = d.element.body
for p in list(body):
    if p.tag != qn('w:sectPr'):
        body.remove(p)
sect = body.find(qn('w:sectPr'))
RIGHT = 12240 - 425 - 425

def run_proto(p):
    return copy.deepcopy(p.find(qn('w:r')).find(qn('w:rPr')))

def new_para(kind, runs, right_tab=False):
    p = copy.deepcopy(proto[kind])
    base_rpr = None
    for r in p.findall(qn('w:r')):
        if base_rpr is None:
            base_rpr = copy.deepcopy(r.find(qn('w:rPr')))
        p.remove(r)
    for h in p.findall(qn('w:hyperlink')):
        p.remove(h)
    if right_tab:
        ppr = p.find(qn('w:pPr'))
        tabs = OxmlElement('w:tabs'); t = OxmlElement('w:tab')
        t.set(qn('w:val'), 'right'); t.set(qn('w:pos'), str(RIGHT)); tabs.append(t)
        ppr.insert(1 if ppr.find(qn('w:pStyle')) is not None else 0, tabs)
    for text, bold, small in runs:
        r = OxmlElement('w:r'); rpr = copy.deepcopy(base_rpr)
        for tag in ('w:b', 'w:bCs', 'w:smallCaps'):
            e = rpr.find(qn(tag))
            if e is not None: rpr.remove(e)
        insert_at = 1
        if bold:
            for tag in ('w:b', 'w:bCs'):
                rpr.insert(insert_at, OxmlElement(tag)); insert_at += 1
        if small:
            rpr.insert(insert_at, OxmlElement('w:smallCaps'))
        r.append(rpr)
        if text == '\t':
            r.append(OxmlElement('w:tab'))
        else:
            t = OxmlElement('w:t'); t.text = text; t.set(qn('xml:space'), 'preserve'); r.append(t)
        p.append(r)
    sect.addprevious(p)

def empty(kind):
    p = copy.deepcopy(proto[kind])
    for r in p.findall(qn('w:r')): p.remove(r)
    sect.addprevious(p)

def header(title):
    new_para('hdr', [(title, True, True)]); empty('sp_bold')

empty('top')
header('Professional Summary:')
new_para('summary', [(C.SUMMARY, False, False)])
empty('sp')
for title, entries in C.SECTIONS:
    header(title)
    for i, (co, loc, role, dates, bullets) in enumerate(entries):
        new_para('company', [(co, True, False), ('\t', True, False), (loc, True, False)], right_tab=True)
        new_para('title', [(role, False, False), ('\t', False, False), (dates, False, False)], right_tab=True)
        for b in bullets:
            new_para('bullet', [(b, False, False)])
        empty('blank') if i < len(entries) - 1 else empty('sp')
header('Education:')
for i, (school, loc, deg, when) in enumerate(C.EDUCATION):
    new_para('company', [(school, True, False), ('\t', True, False), (loc, True, False)], right_tab=True)
    new_para('title', [(deg, False, False), ('\t', False, False), (when, False, False)], right_tab=True)
    empty('blank') if i < len(C.EDUCATION) - 1 else empty('sp')
header('Skills and Memberships:')
for i, (label, text) in enumerate(C.SKILLS):
    new_para('skill', [(label, True, True), (' ' + text, False, False)])
    if i < len(C.SKILLS) - 1: empty('blank')
d.save(out)
