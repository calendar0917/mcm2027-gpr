"""Typeset the paper to PDF with a self-contained layout engine (matplotlib + fonttools),
so that pagination and the table of contents are exact and page numbers are printed."""
import sys, os, re, json, math
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.font_manager import FontProperties
from matplotlib.ft2font import FT2Font
from PIL import Image
from demath import demath

FD = '/nix/store/qaa5bllx8d8fp7dgszkbb57r1pvs0y8m-liberation-fonts-2.1.5/share/fonts/truetype/'
FF = {'r': FD + 'LiberationSerif-Regular.ttf', 'b': FD + 'LiberationSerif-Bold.ttf',
      'i': FD + 'LiberationSerif-Italic.ttf', 'bi': FD + 'LiberationSerif-BoldItalic.ttf'}
MONO = '/nix/store/9in52340xwg0r3h0dzm6w925ixl2rq54-dejavu-fonts-2.37/share/fonts/truetype/DejaVuSansMono.ttf'
CM = 1 / 2.54
PW, PH = 21.0 * CM, 29.7 * CM
ML, MR, MT, MB = 2.5 * CM, 2.5 * CM, 2.2 * CM, 2.0 * CM
TW = PW - ML - MR          # text width (in)
TH = PH - MT - MB          # text height (in)
DPI = 72.0
_fc = {}


def font(st, size):
    key = (st, size)
    if key not in _fc:
        f = FT2Font(FF.get(st, FF['r']))
        f.set_size(size, DPI)
        _fc[key] = f
    return _fc[key]


def wdt(s, st, size):
    if not s:
        return 0.0
    f = font(st, size)
    f.set_text(s, 0.0)
    return f.get_width_height()[0] / 64.0 / DPI


def rich_runs(text):
    """-> [(txt, style)] with **bold**, *ital*, `mono`."""
    text = demath(text)
    out = []
    for tok in re.split(r'(\*\*[^*]+\*\*|\*[^*]+\*|`[^`]+`)', text):
        if not tok:
            continue
        if tok.startswith('**') and tok.endswith('**'):
            out.append((tok[2:-2], 'b'))
        elif tok.startswith('`') and tok.endswith('`'):
            out.append((tok[1:-1], 'm'))
        elif tok.startswith('*') and tok.endswith('*') and len(tok) > 2:
            out.append((tok[1:-1], 'i'))
        else:
            out.append((tok, 'r'))
    return out


class Page:
    def __init__(self, pdf):
        self.fig = plt.figure(figsize=(PW, PH), dpi=DPI)
        self.y = PH - MT
        self.pdf = pdf
        self.n = 0

    def cx(self, x):
        return x / PW

    def cy(self, y):
        return y / PH

    def text(self, x_in, y_in, s, st='r', size=10.5, color='black', ha='left'):
        if ha == 'right':
            x_in = x_in - wdt(s, st, size)
        if ha == 'center':
            x_in = x_in - wdt(s, st, size) / 2
        self.fig.text(x_in / PW, y_in / PH, s, fontsize=size, color=color,
                      fontproperties=FontProperties(fname=MONO if st == 'm' else FF.get(st, FF['r'])),
                      ha='left', va='baseline')

    def flush(self, pageno=None, rule=None):
        if pageno is not None:
            self.fig.text(0.5, (MB - 0.9 * CM) / PH, str(pageno), fontsize=9,
                          ha='center', va='baseline', fontproperties=FontProperties(fname=FF['r']))
        if rule:
            self.fig.add_artist(plt.Line2D([ML / PW, (PW - MR) / PW], [rule / PH, rule / PH],
                                           color='0.55', lw=.5))
        self.pdf.savefig(self.fig)
        plt.close(self.fig)


def wrap(runs, width, size):
    """Break runs into lines of (word, style) with measured widths."""
    words = []
    for txt, st in runs:
        parts = re.split(r'(\s+)', txt)
        for p in parts:
            if p == '':
                continue
            words.append((p, st, p.isspace()))
    lines, cur, curw = [], [], 0.0
    for w, st, sp in words:
        ww = wdt(w, st, size)
        if sp:
            if cur:
                cur.append((w, ' '))
                curw += ww
            continue
        spw = wdt(' ', cur[-1][1] if cur else 'r', size) if cur else 0
        if cur and curw + spw + ww > width:
            lines.append((cur, curw))
            cur, curw = [(w, st)], ww
        else:
            if cur:
                cur.append((' ', cur[-1][1]))
                curw += spw
            cur.append((w, st))
            curw += ww
    if cur:
        lines.append((cur, curw))
    return lines


class Doc:
    def __init__(self, out):
        self.pdf = PdfPages(out)
        self.page = Page(self.pdf)
        self.n = 1
        self.toc = []
        self.headings = []

    def newpage(self):
        self.page.flush(self.n)
        self.n += 1
        self.page = Page(self.pdf)

    def space(self, h):
        if self.page.y - h < MB:
            self.newpage()
        self.page.y -= h

    def need(self, h):
        if self.page.y - h < MB:
            self.newpage()

    def para(self, text, size=10.5, lead=1.18, ind=0.5 * CM, just=True, after=1.2,
             st=None, collect=None):
        runs = rich_runs(text)
        if st:
            runs = [(t, st) for t, _ in runs]
        lines = wrap(runs, TW - ind, size)
        lh = size * lead / 72.0
        for i, (words, ww) in enumerate(lines):
            self.need(lh)
            y = self.page.y - size * 0.28 / 72.0
            x = ML + (ind if i == 0 else 0)
            extra = TW - ind - ww
            gaps = max(1, sum(1 for w, _ in words if w == ' ') - 0) if just and i < len(lines) - 1 else 1
            ng = sum(1 for w, _ in words if w == ' ')
            gadd = (extra / ng) if (just and ng and i < len(lines) - 1 and extra > 0) else 0.0
            for w, ws in words:
                if w == ' ':
                    x += wdt(' ', ws, size) + gadd
                    continue
                self.page.text(x, y, w, ws, size)
                x += wdt(w, ws, size)
            self.page.y -= lh
        self.page.y -= after / 72.0

    def bullet(self, text, size=10.5):
        self.para('\u2022  ' + text, size=size, ind=0.8 * CM, after=0.8)

    def heading(self, text, level=1, toc=True, brk=True):
        size = 12.5 if level == 1 else 11.0
        h = size * 1.9 / 72.0
        if level == 1 and brk:
            self.newpage()
            self.page.y -= 0.35 * CM
        else:
            self.need(h + 0.5 * CM)
            self.page.y -= 0.12 * CM
        if toc:
            self.headings.append([level, text, self.n])
        self.page.text(ML, self.page.y - size * 0.28 / 72.0, text, 'b', size)
        self.page.y -= h
        if level == 1:
            self.page.y -= 0.15 * CM

    def figure(self, path, cap, w_cm):
        w = w_cm * CM
        im = Image.open(path)
        h = w * im.size[1] / im.size[0]
        self.need(h + 0.9)
        y0 = self.page.y - h
        ax = self.page.fig.add_axes([ML / PW, y0 / PH, w / PW, h / PH])
        ax.imshow(im, aspect='auto'); ax.axis('off')
        self.page.y = y0 - 0.16
        self.caption(cap)
        self.page.y -= 0.06

    def caption(self, cap, size=8.5):
        lines = wrap(rich_runs(cap), TW - 0.4 * CM, size)
        lh = size * 1.16 / 72.0
        for words, ww in lines:
            self.need(lh)
            y = self.page.y - size * 0.28 / 72.0
            x = ML + (TW - 0.4 * CM - ww) / 2
            for w, ws in words:
                self.page.text(x, y, w, ws, size)
                x += wdt(w, ws, size)
            self.page.y -= lh
        self.page.y -= 0.12

    def table(self, cap, cols, rows, widths, fs=8.0, note=None):
        # caption above
        lines = wrap(rich_runs(cap), TW - 0.4 * CM, 8.5)
        lh = 8.5 * 1.16 / 72.0
        self.need(lh * len(lines) + 1.2)
        for words, ww in lines:
            y = self.page.y - 8.5 * 0.28 / 72.0
            x = ML
            for w, ws in words:
                self.page.text(x, y, w, ws, 8.5)
                x += wdt(w, ws, 8.5)
            self.page.y -= lh
        self.page.y -= 0.04
        tot = sum(widths)
        wsum = TW / tot
        cell = [w * wsum for w in widths]
        rh = fs * 1.55 / 72.0
        x0 = ML
        for ri, row in enumerate([cols] + rows):
            self.need(rh)
            xx = x0
            for ci, c in enumerate(row):
                st = 'b' if ri == 0 else 'r'
                s = demath(str(c))
                # shrink to fit
                sz = fs
                while wdt(s, st, sz) > cell[ci] - 0.10 and sz > 5.5:
                    sz -= 0.25
                ww = wdt(s, st, sz)
                if ci == 0 and ri > 0:
                    self.page.text(xx + 0.04, self.page.y - fs * 0.30 / 72.0, s, st, sz)
                else:
                    self.page.text(xx + cell[ci] / 2, self.page.y - fs * 0.30 / 72.0, s, st, sz, ha='center')
                xx += cell[ci]
            self.page.y -= rh
            if ri == 0:
                self.page.fig.add_artist(plt.Line2D([x0 / PW, (x0 + TW) / PW],
                                                    [self.page.y / PH, self.page.y / PH], color='k', lw=.7))
        self.page.fig.add_artist(plt.Line2D([x0 / PW, (x0 + TW) / PW],
                                            [self.page.y / PH, self.page.y / PH], color='k', lw=.7))
        self.page.y -= 0.06
        if note:
            lines = wrap(rich_runs(note), TW - 0.4 * CM, 7.5)
            lh = 7.5 * 1.16 / 72.0
            for words, ww in lines:
                self.need(lh)
                y = self.page.y - 7.5 * 0.28 / 72.0
                x = ML
                for w, ws in words:
                    self.page.text(x, y, w, ws, 7.5)
                    x += wdt(w, ws, 7.5)
                self.page.y -= lh
        self.page.y -= 0.14

    def finish(self):
        self.page.flush(self.n)
        self.pdf.close()
        return self.n


def render(content, out, toc_pages=None, toc_only=False):
    d = Doc(out)
    for item in content:
        k = item[0]
        if k == 'title':
            parts = item[1].split('\n')
            d.page.y -= 0.1 * CM
            for t in parts:
                sz = 15.0
                while wdt(t, 'b', sz) > TW and sz > 11:
                    sz -= 0.5
                d.page.text(ML + TW / 2, d.page.y - sz * 0.30 / 72.0, t, 'b', sz, ha='center')
                d.page.y -= sz * 1.30 / 72.0
            d.page.y -= 0.1 * CM
        elif k == 'subtitle':
            d.page.text(ML + TW / 2, d.page.y - 10.5 * 0.30 / 72.0, item[1], 'i', 10.5, ha='center')
            d.page.y -= 0.35 * CM
        elif k == 'h1':
            d.heading(item[1], 1)
        elif k == 'h1n':
            d.heading(item[1], 1, brk=False)
        elif k == 'h2':
            d.heading(item[1], 2)
        elif k == 'p':
            d.para(item[1])
        elif k == 'pn':
            d.para(item[1], ind=0.0)
        elif k == 'bul':
            d.bullet(item[1])
        elif k == 'eq':
            d.para(item[1] + (('        (' + item[2] + ')') if len(item) > 2 else ''),
                   ind=0.0, just=False, size=10.5)
        elif k == 'fig':
            t = item[1]
            d.figure(t[0], t[1], t[2] if len(t) > 2 else 15.5)
        elif k == 'table':
            v = item[1]
            d.table(v['caption'], v['cols'], v['rows'], v.get('widths'), v.get('fs', 8.0), v.get('note'))
        elif k == 'toc':
            for lvl, txt, pg in (toc_pages or []):
                sz = 10.0 if lvl == 1 else 9.5
                st = 'b' if lvl == 1 else 'r'
                d.need(sz * 1.5 / 72.0)
                x = ML + (0.0 if lvl == 1 else 0.9 * CM)
                d.page.text(x, d.page.y - sz * 0.28 / 72.0, txt, st, sz)
                if pg != '':
                    d.page.text(PW - MR, d.page.y - sz * 0.28 / 72.0, str(pg), st, sz, ha='right')
                # dot leader
                x1 = x + wdt(txt, st, sz) + 0.12
                x2 = PW - MR - wdt(str(pg), st, sz) - 0.12 if pg != '' else PW - MR
                if x2 > x1 + 0.2:
                    d.page.fig.add_artist(plt.Line2D([x1 / PW, x2 / PW],
                                                     [(d.page.y - sz * 0.06 / 72.0) / PH] * 2,
                                                     color='0.45', lw=.4, ls=(0, (1, 2))))
                d.page.y -= sz * 1.45 / 72.0
        elif k == 'pagebreak':
            d.newpage()
    return d.finish(), d.headings


if __name__ == '__main__':
    import content
    out = sys.argv[1] if len(sys.argv) > 1 else 'paper/MCM2027_A.pdf'
    n, heads = render(content.DOC, out)
    print('pages', n)
    print(json.dumps(heads, ensure_ascii=False))
