import json, sys
from docx import Document
from docx.shared import Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

FONT = "Garamond"
SIZE = Pt(10.5)
RIGHT = Inches(7.5)


def set_font(run, size=SIZE, bold=False, small_caps=False, italic=False):
    run.font.name = FONT
    run.font.size = size
    run.bold = bold
    run.italic = italic
    run.font.small_caps = small_caps
    rpr = run._element.get_or_add_rPr()
    rfonts = rpr.find(qn("w:rFonts"))
    if rfonts is None:
        rfonts = OxmlElement("w:rFonts")
        rpr.insert(0, rfonts)
    for a in ("w:ascii", "w:hAnsi", "w:eastAsia"):
        rfonts.set(qn(a), FONT)
    rfonts.set(qn("w:cs"), "Times New Roman")


def fmt(p, align=None):
    pf = p.paragraph_format
    pf.space_after = Pt(0)
    pf.space_before = Pt(0)
    pf.line_spacing = 1.08
    if align is not None:
        p.alignment = align


def bottom_border(p):
    ppr = p._p.get_or_add_pPr()
    bdr = OxmlElement("w:pBdr")
    b = OxmlElement("w:bottom")
    b.set(qn("w:val"), "single")
    b.set(qn("w:sz"), "12")
    b.set(qn("w:space"), "1")
    b.set(qn("w:color"), "auto")
    bdr.append(b)
    ppr.append(bdr)


def header(doc, text):
    p = doc.add_paragraph()
    fmt(p)
    p.paragraph_format.space_before = Pt(4)
    set_font(p.add_run(text), bold=True, small_caps=True)
    bottom_border(p)


def two_col(doc, left, right, bold=True, italic_left=False):
    p = doc.add_paragraph()
    fmt(p)
    p.paragraph_format.tab_stops.add_tab_stop(RIGHT, WD_TAB_ALIGNMENT.RIGHT)
    set_font(p.add_run(left), bold=bold, italic=italic_left)
    set_font(p.add_run("\t" + right), bold=bold)


def bullet(doc, text):
    p = doc.add_paragraph(style="List Bullet")
    fmt(p)
    pf = p.paragraph_format
    pf.left_indent = Inches(0.15)
    pf.first_line_indent = Inches(-0.15)
    set_font(p.add_run(text))


def para(doc, text, align=WD_ALIGN_PARAGRAPH.JUSTIFY, label=None):
    p = doc.add_paragraph()
    fmt(p, align)
    if label:
        set_font(p.add_run(label), bold=True)
    set_font(p.add_run(text))


def build(spec, out):
    doc = Document()
    s = doc.sections[0]
    s.page_width, s.page_height = Inches(8.5), Inches(11)
    for m in ("top_margin", "bottom_margin", "left_margin", "right_margin"):
        setattr(s, m, Inches(0.5))
    st = doc.styles["Normal"]
    st.font.name = FONT
    st.font.size = SIZE

    p = doc.add_paragraph()
    fmt(p, WD_ALIGN_PARAGRAPH.CENTER)
    set_font(p.add_run("Jonathan Russell Sherman"), size=Pt(24), bold=True)
    p = doc.add_paragraph()
    fmt(p, WD_ALIGN_PARAGRAPH.CENTER)
    set_font(p.add_run(spec["contact"]))

    header(doc, "Professional Summary:")
    para(doc, spec["summary"])

    header(doc, "Work Experience:")
    for job in spec["jobs"]:
        two_col(doc, job["company"], job["location"])
        two_col(doc, job["title"], job["dates"], bold=False, italic_left=True)
        for b in job["bullets"]:
            bullet(doc, b)

    p = doc.add_paragraph()
    fmt(p, WD_ALIGN_PARAGRAPH.JUSTIFY)
    set_font(p.add_run("Consulting Assignments: "), bold=True)
    set_font(p.add_run(spec["consulting"]))

    header(doc, "Education:")
    for e in spec["education"]:
        two_col(doc, e[0], e[1])
        two_col(doc, e[2], e[3], bold=False, italic_left=True)

    header(doc, "Skills and Certifications:")
    para(doc, spec["certs"], label="Certifications: ")
    para(doc, spec["memberships"], label="Memberships: ")
    para(doc, spec["skills"], label="Skills: ")
    doc.save(out)


if __name__ == "__main__":
    spec = json.load(open(sys.argv[1]))
    build(spec, sys.argv[2])
