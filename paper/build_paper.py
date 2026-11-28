"""Build the English paper as DOCX (and later PDF) from paper/content.py."""
import sys, os, json
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.section import WD_SECTION
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from demath import demath, SUB_ON, SUB_OFF, SUP_ON, SUP_OFF

BODY_PT = 10.5
FIGW = 15.5          # cm usable width


def set_font(run, size=None, bold=None, italic=None, name='Times New Roman'):
    run.font.name = name
    run._element.rPr.rFonts.set(qn('w:eastAsia'), name)
    if size is not None:
        run.font.size = Pt(size)
    if bold is not None:
        run.bold = bold
    if italic is not None:
        run.italic = italic


def body_fmt(p, space=3, first=0.0, align='just'):
    pf = p.paragraph_format
    pf.space_before = Pt(0)
    pf.space_after = Pt(space)
    pf.line_spacing = 1.0
    if first:
        pf.first_line_indent = Cm(first)
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY if align == 'just' else (
        WD_ALIGN_PARAGRAPH.CENTER if align == 'center' else WD_ALIGN_PARAGRAPH.LEFT)


MARK = {SUB_ON: 1, SUP_ON: 2, SUB_OFF: 0, SUP_OFF: 0}


def emit(p, text, size=BODY_PT, bold=None, italic=None, mono=False):
    """Add runs, turning the layout markers into real Word sub/superscript runs."""
    kind = 0
    buf = ''
    def flush():
        nonlocal buf
        if not buf:
            return
        r = p.add_run(buf)
        set_font(r, size - (1.0 if mono else 0), bold=bold, italic=italic,
                 name='Consolas' if mono else 'Times New Roman')
        if kind == 1:
            r.font.subscript = True
        elif kind == 2:
            r.font.superscript = True
        buf = ''
    for ch in text:
        if ch in MARK:
            flush()
            kind = MARK[ch]
        else:
            buf += ch
    flush()


def rich(p, text, size=BODY_PT):
    """**bold**, *italic*, `mono` inline markup, plus layout sub/superscripts."""
    import re
    text = demath(text)
    for t in re.split(r'(\*\*[^*]+\*\*|\*[^*]+\*|`[^`]+`)', text):
        if not t:
            continue
        if t.startswith('**') and t.endswith('**'):
            emit(p, t[2:-2], size, bold=True)
        elif t.startswith('`') and t.endswith('`'):
            emit(p, t[1:-1], size, mono=True)
        elif t.startswith('*') and t.endswith('*') and len(t) > 2:
            emit(p, t[1:-1], size, italic=True)
        else:
            emit(p, t, size)


def add_page_number(section, fmt='%d'):
    p = section.footer.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run()
    set_font(r, 8.5)
    for tag, txt in (('begin', None), (None, 'PAGE'), ('end', None)):
        if tag:
            f = OxmlElement('w:fldChar'); f.set(qn('w:fldCharType'), tag)
            r._r.append(f)
        else:
            i = OxmlElement('w:instrText'); i.set(qn('xml:space'), 'preserve'); i.text = txt
            r._r.append(i)


def make_table(doc, cap, cols, rows, widths=None, fs=8.0, note=None):
    p = doc.add_paragraph()
    body_fmt(p, space=2, align='left')
    rich(p, cap, 8.5)
    for r_ in p.runs:
        r_.bold = False
    t = doc.add_table(rows=1, cols=len(cols))
    t.style = 'Table Grid'
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    hdr = t.rows[0].cells
    for i, c in enumerate(cols):
        hdr[i].text = ''
        pp = hdr[i].paragraphs[0]
        body_fmt(pp, space=1, align='center')
        emit(pp, demath(c), fs, bold=True)
    for row in rows:
        cells = t.add_row().cells
        for i, v in enumerate(row):
            cells[i].text = ''
            pp = cells[i].paragraphs[0]
            body_fmt(pp, space=1, align='center' if i else 'left')
            emit(pp, demath(str(v)), fs)
    if widths:
        for i, w in enumerate(widths):
            for row in t.rows:
                row.cells[i].width = Cm(w)
    if note:
        q = doc.add_paragraph()
        body_fmt(q, space=6, align='left')
        rich(q, note, 7.5)
    else:
        doc.add_paragraph().paragraph_format.space_after = Pt(2)


def build(content, out='paper/MCM2027_A_draft.docx', toc_pages=None):
    doc = Document()
    st = doc.styles['Normal']
    st.font.name = 'Times New Roman'
    st.font.size = Pt(BODY_PT)
    st.element.rPr.rFonts.set(qn('w:eastAsia'), 'Times New Roman')
    sec = doc.sections[0]
    sec.page_height, sec.page_width = Cm(29.7), Cm(21.0)
    sec.top_margin = Cm(2.2); sec.bottom_margin = Cm(2.0)
    sec.left_margin = Cm(2.5); sec.right_margin = Cm(2.5)
    add_page_number(sec)

    for item in content:
        kind = item[0]
        if kind == 'title':
            p = doc.add_paragraph(); body_fmt(p, space=4, align='center')
            parts = item[1].split('\n')
            for i, t in enumerate(parts):
                if i:
                    p.add_run().add_break()
                set_font(p.add_run(t), 15, bold=True)
        elif kind == 'subtitle':
            p = doc.add_paragraph(); body_fmt(p, space=10, align='center')
            set_font(p.add_run(item[1]), 10.5, italic=True)
        elif kind == 'h1n':
            p = doc.add_paragraph(); body_fmt(p, space=4, align='left')
            p.paragraph_format.space_before = Pt(2)
            p.paragraph_format.keep_with_next = True
            set_font(p.add_run(item[1]), 12.5, bold=True)
        elif kind == 'h1':
            first = item[1] in ('1. Introduction',)
            if not first:
                q = doc.add_paragraph(); body_fmt(q, space=0)
                q.add_run().add_break(WD_BREAK.PAGE)
            p = doc.add_paragraph(); body_fmt(p, space=4, align='left')
            p.paragraph_format.space_before = Pt(9)
            p.paragraph_format.keep_with_next = True
            set_font(p.add_run(item[1]), 12.5, bold=True)
        elif kind == 'h2':
            p = doc.add_paragraph(); body_fmt(p, space=3, align='left')
            p.paragraph_format.space_before = Pt(6)
            p.paragraph_format.keep_with_next = True
            set_font(p.add_run(item[1]), 11, bold=True)
        elif kind == 'p':
            p = doc.add_paragraph(); body_fmt(p, space=3, first=0.5)
            rich(p, item[1])
        elif kind == 'pn':          # paragraph without indent
            p = doc.add_paragraph(); body_fmt(p, space=3)
            rich(p, item[1])
        elif kind == 'bul':
            p = doc.add_paragraph(); body_fmt(p, space=2)
            p.paragraph_format.left_indent = Cm(0.8)
            p.paragraph_format.first_line_indent = Cm(-0.45)
            rich(p, '\u2022  ' + item[1])
        elif kind == 'eq':
            p = doc.add_paragraph(); body_fmt(p, space=4, align='center')
            set_font(p.add_run(item[1]), BODY_PT, italic=False)
            if len(item) > 2:
                set_font(p.add_run('        (' + item[2] + ')'), BODY_PT)
        elif kind == 'fig':
            t = item[1]
            path, cap = t[0], t[1]
            w = t[2] if len(t) > 2 else FIGW
            p = doc.add_paragraph(); body_fmt(p, space=2, align='center')
            p.paragraph_format.keep_with_next = True
            p.add_run().add_picture(path, width=Cm(w))
            q = doc.add_paragraph(); body_fmt(q, space=7, align='center')
            rich(q, cap, 8.5)
        elif kind == 'table':
            d = item[1]
            make_table(doc, d['caption'], d['cols'], d['rows'],
                       d.get('widths'), d.get('fs', 8.0), d.get('note'))
        elif kind == 'pagebreak':
            doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
        elif kind == 'toc':
            for lvl, txt, pg in (toc_pages or []):
                p = doc.add_paragraph(); body_fmt(p, space=1, align='left')
                p.paragraph_format.left_indent = Cm(0.0 if lvl == 1 else 0.9)
                tab = p.paragraph_format.tab_stops.add_tab_stop(Cm(FIGW - 0.2))
                set_font(p.add_run(txt), 10 if lvl == 1 else 9.5, bold=(lvl == 1))
                set_font(p.add_run('\t' + str(pg)), 10 if lvl == 1 else 9.5, bold=(lvl == 1))
    doc.save(out)
    return out


def auto_toc(content, pages=None):
    out = []
    for it in content:
        if it[0] in ('h1', 'h2'):
            t = it[1]
            if t in ('Summary', 'Contents'):
                continue
            out.append([1 if it[0] == 'h1' else 2, t,
                        (pages or {}).get(t, '')])
    return out


if __name__ == '__main__':
    sys.path.insert(0, 'paper')
    import content
    pages = None
    if len(sys.argv) > 1 and os.path.exists(sys.argv[1]):
        pages = json.load(open(sys.argv[1]))
    tp = auto_toc(content.DOC, pages)
    out = sys.argv[2] if len(sys.argv) > 2 else 'paper/MCM2027_A_draft.docx'
    print(build(content.DOC, out, tp))
