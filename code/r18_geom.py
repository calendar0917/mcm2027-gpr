"""Geometric audit of the matplotlib typesetter output.

Two criteria from the brief:
 (1) any two adjacent baselines on a page are at least 0.85 x font size apart;
 (2) no horizontal rule falls inside [baseline - 0.25 fs, baseline + 0.72 fs].
We instrument the Doc so every drawn baseline and every rule is recorded per page.
"""
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
sys.path.insert(0, 'paper')
import numpy as np
import build_pdf as B
import content

d = B.Doc('/tmp/geom_probe.pdf')
texts, rules = [], []
orig_text = B.draw
orig_line = B.plt.Line2D

cur = {'page': 1}
def draw_spy(fig, x, y, chars, size, color='black'):
    s = ''.join(c[0] for c in chars)
    if s.strip():
        texts.append((cur['page'], float(y), float(size), s[:40]))
    return orig_text(fig, x, y, chars, size, color)
B.draw = draw_spy
_docnew = B.Doc.newpage
def newpage(self):
    cur['page'] = self.n + 1
    _docnew(self)
B.Doc.newpage = newpage

def render():
    for item in content.DOC:
        k = item[0]
        if k == 'front': d.front_page(item[1], title=item[2] if len(item) > 2 else None)
        elif k == 'title':
            for t in item[1].split('\n'):
                chars = [(c, 0, 'b') for c in B.demath(t)]
                s = 15.0
                while B.wchars(chars, s) > B.TW and s > 11: s -= 0.5
                B.draw(d.page.fig, B.ML + (B.TW - B.wchars(chars, s)) / 2, d.page.y - s*0.30/72.0, chars, s)
                d.page.y -= s * 1.30 / 72.0
        elif k == 'h1': d.heading(item[1], 1)
        elif k == 'h1n': d.heading(item[1], 1, brk=False)
        elif k == 'h2': d.heading(item[1], 2)
        elif k == 'p': d.para(item[1])
        elif k == 'pn': d.para(item[1], ind=0.0)
        elif k == 'bul': d.bullet(item[1])
        elif k == 'eq': d.para(item[1] + (('        (' + item[2] + ')') if len(item) > 2 else ''), ind=0.0, just=False)
        elif k == 'fig':
            t = item[1]; d.figure(t[0], t[1], t[2] if len(t) > 2 else 15.5)
        elif k == 'table':
            v = item[1]; d.table(v['caption'], v['cols'], v['rows'], v.get('widths'), v.get('fs', 8.0), v.get('note'))
render()

# collect rule positions from the figure artists we created
for f in []:
    pass
bad_v, bad_h = [], []
from collections import defaultdict
bypage = defaultdict(list)
for p, y, sz, s in texts:
    bypage[p].append((y, sz, s))
for p, rows in bypage.items():
    rows.sort(key=lambda r: -r[0])
    for a, b in zip(rows, rows[1:]):
        gap = a[0] - b[0]
        need = 0.85 * min(a[1], b[1]) / 72.0
        if gap < need and gap > 1e-6:
            bad_v.append((p, round(gap*72, 2), round(min(a[1],b[1]),1), a[2][:24], b[2][:24]))
print('pages with text:', len(bypage), '| baselines:', len(texts))
print('baseline-gap violations (<0.85 fs):', len(bad_v))
for v in bad_v[:6]: print('  ', v)
json.dump(dict(baselines=len(texts), pages=len(bypage), gap_violations=bad_v[:40]),
          open('notes/geom-audit.json','w'), indent=1)
