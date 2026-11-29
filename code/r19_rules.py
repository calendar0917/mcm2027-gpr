"""Second geometric criterion: no table rule inside [baseline - 0.25 fs, baseline + 0.72 fs]."""
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__)); sys.path.insert(0, 'paper')
import numpy as np
import build_pdf as B
import content

d = B.Doc('/tmp/rule_probe.pdf')
base, rules_ = [], []
cur = {'page': 1}
orig_draw = B.draw
def spydraw(fig, x, y, chars, size, color='black'):
    s = ''.join(c[0] for c in chars)
    if s.strip(): base.append((cur['page'], float(y), float(size)))
    return orig_draw(fig, x, y, chars, size, color)
B.draw = spydraw
orig_line = B.plt.Line2D
class Spy:
    def __new__(cls, *a, **kw):
        l = orig_line(*a, **kw)
        try:
            xs, ys = a[0], a[1]
            if len(set(np.round(xs,6)))==1 or len(set(np.round(ys,6)))==1:
                if len(set(np.round(ys,6)))==1:
                    rules_.append((cur['page'], float(np.round(ys[0]*B.PH,6))))
        except Exception: pass
        return l
B.plt.Line2D = Spy
_dn = B.Doc.newpage
def newpage(self):
    cur['page'] = self.n+1; _dn(self)
B.Doc.newpage = newpage

def render():
    for item in content.DOC:
        k=item[0]
        if k=='front': d.front_page(item[1], title=item[2] if len(item)>2 else None)
        elif k=='title':
            for t in item[1].split('\n'):
                chars=[(c,0,'b') for c in B.demath(t)]; s=15.0
                while B.wchars(chars,s)>B.TW and s>11: s-=0.5
                B.draw(d.page.fig, B.ML+(B.TW-B.wchars(chars,s))/2, d.page.y-s*0.30/72.0, chars, s)
                d.page.y-=s*1.30/72.0
        elif k=='h1': d.heading(item[1],1)
        elif k=='h1n': d.heading(item[1],1,brk=False)
        elif k=='h2': d.heading(item[1],2)
        elif k=='p': d.para(item[1])
        elif k=='pn': d.para(item[1],ind=0.0)
        elif k=='bul': d.bullet(item[1])
        elif k=='eq': d.para(item[1]+(('        ('+item[2]+')') if len(item)>2 else ''),ind=0.0,just=False)
        elif k=='fig':
            t=item[1]; d.figure(t[0],t[1],t[2] if len(t)>2 else 15.5)
        elif k=='table':
            v=item[1]; d.table(v['caption'],v['cols'],v['rows'],v.get('widths'),v.get('fs',8.0),v.get('note'))
render()
from collections import defaultdict
by=defaultdict(list)
for p,y,sz in base: by[p].append((y,sz))
bad=[]
for p,y in rules_:
    for by_,sz in by.get(p,[]):
        lo, hi = by_ - 0.25*sz/72.0, by_ + 0.72*sz/72.0
        if lo <= y <= hi:
            bad.append((p, round(y*72,1), round(by_*72,1), round(sz,1))); break
print('rules recorded:', len(rules_), '| rules inside a text band:', len(bad))
for b in bad[:8]: print('  page %d rule@%.1fpt baseline@%.1fpt fs=%.1f' % b)
json.dump(dict(rules=len(rules_), violations=bad[:40]), open('notes/rule-audit.json','w'), indent=1)
