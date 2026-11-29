"""Typeset the paper to PDF with a self-contained layout engine.

Text is drawn character by character through a per-character font-fallback chain, so a
glyph missing from Liberation Serif is drawn from DejaVu Sans instead of becoming a tofu
box; super/subscripts are layout-level (smaller size, baseline shift) and never use the
Unicode U+2070-U+209F block, which the serif face does not contain.
Fonts are embedded as TrueType (pdf.fonttype = 42), so the PDF stays searchable.
"""
import sys, os, re, json
sys.path.insert(0, os.path.dirname(__file__))
import matplotlib
matplotlib.use('Agg')
matplotlib.rcParams['pdf.fonttype'] = 42
matplotlib.rcParams['ps.fonttype'] = 42
matplotlib.rcParams['pdf.use14corefonts'] = False
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.font_manager import FontProperties
from matplotlib.ft2font import FT2Font
from PIL import Image
from demath import demath, SUB_ON, SUB_OFF, SUP_ON, SUP_OFF

LIB = '/nix/store/qaa5bllx8d8fp7dgszkbb57r1pvs0y8m-liberation-fonts-2.1.5/share/fonts/truetype/'
DEJ = '/nix/store/9in52340xwg0r3h0dzm6w925ixl2rq54-dejavu-fonts-2.37/share/fonts/truetype/'
FF = {'r': LIB + 'LiberationSerif-Regular.ttf', 'b': LIB + 'LiberationSerif-Bold.ttf',
      'i': LIB + 'LiberationSerif-Italic.ttf', 'bi': LIB + 'LiberationSerif-BoldItalic.ttf',
      'm': DEJ + 'DejaVuSansMono.ttf'}
CJK = '/nix/store/a9jx9h2bx20lnl3vrqmkz1q3jgpxqaaw-noto-fonts-cjk-sans-2.004/share/fonts/opentype/noto-cjk/NotoSansCJK-VF.otf.ttc'
FB = DEJ + 'DejaVuSans.ttf'
FBI = DEJ + 'DejaVuSans-Oblique.ttf'
SPACE_CH = '\ue004'
MISSING = []

CM = 1 / 2.54
PW, PH = 21.0 * CM, 29.7 * CM
ML, MR, MT, MB = 2.5 * CM, 2.5 * CM, 2.2 * CM, 2.0 * CM
TW = PW - ML - MR
DPI = 72.0
SSZ = 0.70          # sub/superscript size ratio
SOPEN = {'r': -0.16, 'b': -0.16, 'i': -0.16, 'm': -0.16}   # baseline shift, em
SSHIFT = {1: -0.16, 2: 0.38}

_fonts = {}
_chars = {}
FP = {}


def F(path, size):
    k = (path, size)
    if k not in _fonts:
        f = FT2Font(path)
        f.set_size(size, DPI)
        _fonts[k] = f
    return _fonts[k]


def has_glyph(path, ch):
    k = (path, ch)
    if k not in _chars:
        _chars[k] = F(path, 10.0).get_char_index(ord(ch)) != 0
    return _chars[k]


def pick(ch, st):
    """Font file that actually contains this character."""
    prim = FF.get(st, FF['r'])
    if has_glyph(prim, ch):
        return prim
    if st == 'm':
        return FF['m']
    if ord(ch) in (0xe000, 0xe001, 0xe002, 0xe003, 0xe004):
        return FF['r']
    if (0x2e80 <= ord(ch) <= 0x9fff or 0xff00 <= ord(ch) <= 0xffef) and os.path.exists(CJK):
        return CJK
    for alt in ((FBI if st in ('i', 'bi') else FB), FB):
        if os.path.exists(alt) and has_glyph(alt, ch):
            return alt
    if has_glyph(FB, ch):
        return FB
    MISSING.append((ch, ord(ch), st))
    return FB


def cw(ch, st, size):
    if ch == SPACE_CH:
        ch = ' '
    f = F(pick(ch, st), size)
    f.set_text(ch, 0.0)
    return f.get_width_height()[0] / 64.0 / DPI


def fp(path):
    if path not in FP:
        FP[path] = FontProperties(fname=path)
    return FP[path]


def flat(s, st):
    """string -> [(char, kind, style)] with kind 0 normal, 1 subscript, 2 superscript."""
    out, kind = [], 0
    for ch in s:
        if ch == SUB_ON:
            kind = 1
        elif ch == SUP_ON:
            kind = 2
        elif ch in (SUB_OFF, SUP_OFF):
            kind = 0
        else:
            out.append((SPACE_CH if (kind and ch == ' ') else ch, kind, st))
    return out


def sz(chars, size):
    return size * (SSZ if chars and chars[0][1] else 1.0)


def wchars(chars, size):
    w = 0.0
    for ch, kind, st in chars:
        s = size * (SSZ if kind else 1.0)
        w += cw(ch, st, s)
    return w


def wdt(s, st, size):
    return wchars(flat(s, st), size)


def rich_runs(text):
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


def draw(fig, x, y, chars, size, color='black'):
    """Draw a run of (char, kind, style) at baseline y; return the advanced x (inches)."""
    i = 0
    n = len(chars)
    while i < n:
        kind = chars[i][1]
        path = pick(chars[i][0], chars[i][2])
        s = size * (SSZ if kind else 1.0)
        seg = ''
        j = i
        while j < n and chars[j][1] == kind and pick(chars[j][0], chars[j][2]) == path:
            seg += (' ' if chars[j][0] == SPACE_CH else chars[j][0])
            j += 1
        dy = SSHIFT.get(kind, 0.0) * size / 72.0
        fig.text(x / PW, (y + dy) / PH, seg, fontsize=s, color=color,
                 fontproperties=fp(path), ha='left', va='baseline')
        x += wchars(chars[i:j], size)
        i = j
    return x


class Page:
    def __init__(self, pdf):
        self.fig = plt.figure(figsize=(PW, PH), dpi=DPI)
        self.y = PH - MT
        self.pdf = pdf

    def flush(self, pageno=None):
        if pageno is not None:
            self.fig.text(0.5, (MB - 0.9 * CM) / PH, str(pageno), fontsize=9,
                          ha='center', va='baseline', fontproperties=fp(FF['r']))
        self.pdf.savefig(self.fig)
        plt.close(self.fig)


class Doc:
    def __init__(self, out):
        self.pdf = PdfPages(out)
        self.page = Page(self.pdf)
        self.n = 1
        self.headings = []

    def newpage(self):
        self.page.flush(self.n)
        self.n += 1
        self.page = Page(self.pdf)

    def need(self, h):
        if self.page.y - h < MB:
            self.newpage()

    def para(self, text, size=10.5, lead=1.18, ind=0.5 * CM, just=True, after=1.2, st=None):
        runs = rich_runs(text)
        if st:
            runs = [(t, st) for t, _ in runs]
        chars = []
        for t, s in runs:
            chars += flat(t, s)
        # tokenise into words on real spaces
        words, cur = [], []
        for c in chars:
            if c[0] == SPACE_CH or (c[0] == ' ' and c[1] == 0):
                if cur:
                    words.append(cur)
                    cur = []
            else:
                cur.append(c)
        if cur:
            words.append(cur)
        width = TW - ind
        lines, line, lw = [], [], 0.0
        spw = cw(' ', 'r', size)
        for w in words:
            ww = wchars(w, size)
            if line and lw + spw + ww > width:
                lines.append((line, lw))
                line, lw = [w], ww
            else:
                if line:
                    lw += spw
                line.append(w)
                lw += ww
        if line:
            lines.append((line, lw))
        lh = size * lead / 72.0
        for li, (line, lw) in enumerate(lines):
            self.need(lh)
            y = self.page.y - size * 0.28 / 72.0
            x = ML + (ind if li == 0 else 0)
            ng = len(line) - 1
            extra = width - lw
            gadd = (extra / ng) if (just and ng > 0 and li < len(lines) - 1 and extra > 0) else 0.0
            for wi, w in enumerate(line):
                x = draw(self.page.fig, x, y, w, size)
                if wi < ng:
                    x += spw + gadd
            self.page.y -= lh
        self.page.y -= after / 72.0

    def bullet(self, text, size=10.5):
        self.para('\u2022  ' + text, size=size, ind=0.8 * CM, after=0.8)

    def heading(self, text, level=1, brk=True):
        size = 12.5 if level == 1 else 11.0
        h = size * 1.9 / 72.0
        if level == 1 and brk:
            self.newpage()
            self.page.y -= 0.35 * CM
        else:
            self.need(h + 0.5 * CM)
            self.page.y -= 0.12 * CM
        self.headings.append([level, text, self.n])
        draw(self.page.fig, ML, self.page.y - size * 0.28 / 72.0,
             [(c, 0, 'b') for c in demath(text)], size)
        self.page.y -= h
        if level == 1:
            self.page.y -= 0.15 * CM

    def caption(self, cap, size=8.5):
        chars = []
        for t, s in rich_runs(cap):
            chars += flat(t, s)
        words, cur = [], []
        for c in chars:
            if c[0] in (SPACE_CH, ' ') and c[1] == 0:
                if cur:
                    words.append(cur); cur = []
            else:
                cur.append(c)
        if cur:
            words.append(cur)
        spw = cw(' ', 'r', size)
        width = TW - 0.4 * CM
        lines, line, lw = [], [], 0.0
        for w in words:
            ww = wchars(w, size)
            if line and lw + spw + ww > width:
                lines.append((line, lw)); line, lw = [w], ww
            else:
                if line:
                    lw += spw
                line.append(w); lw += ww
        if line:
            lines.append((line, lw))
        lh = size * 1.16 / 72.0
        for line, lw in lines:
            self.need(lh)
            y = self.page.y - size * 0.28 / 72.0
            x = ML + (width - lw) / 2
            for wi, w in enumerate(line):
                x = draw(self.page.fig, x, y, w, size)
                if wi < len(line) - 1:
                    x += spw
            self.page.y -= lh
        self.page.y -= 0.12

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

    def table(self, cap, cols, rows, widths, fs=8.0, note=None):
        self.caption(cap)
        self.page.y += 0.10
        tot = sum(widths)
        cell = [w * TW / tot for w in widths]
        rh = fs * 1.55 / 72.0
        for ri, row in enumerate([cols] + rows):
            self.need(rh)
            xx = ML
            for ci, c in enumerate(row):
                st = 'b' if ri == 0 else 'r'
                chars = flat(demath(str(c)), st)
                s = fs
                while wchars(chars, s) > cell[ci] - 0.10 and s > 5.2:
                    s -= 0.2
                ww = wchars(chars, s)
                x = xx + (cell[ci] - ww) / 2 if (ci or ri == 0) else xx + 0.04
                # baseline at 0.62 of the row height below the row top: the glyph body
                # (cap height ~0.70 em) then sits centred inside the row
                draw(self.page.fig, x, self.page.y - rh * 0.62, chars, s)
                xx += cell[ci]
            self.page.y -= rh
            if ri == 0:
                self.page.fig.add_artist(plt.Line2D([ML / PW, (ML + TW) / PW],
                                                    [self.page.y / PH] * 2, color='k', lw=.7))
        self.page.fig.add_artist(plt.Line2D([ML / PW, (ML + TW) / PW], [self.page.y / PH] * 2,
                                            color='k', lw=.7))
        self.page.y -= 0.06
        if note:
            self.caption(note, 7.5)
            self.page.y += 0.02
        self.page.y -= 0.10

    def toc_entry(self, lvl, txt, pg):
        s = 10.0 if lvl == 1 else 9.5
        st = 'b' if lvl == 1 else 'r'
        self.need(s * 1.5 / 72.0)
        x = ML + (0.0 if lvl == 1 else 0.9 * CM)
        chars = flat(demath(txt), st)
        draw(self.page.fig, x, self.page.y - s * 0.28 / 72.0, chars, s)
        x1 = x + wchars(chars, s) + 0.10
        if pg != '':
            pgc = flat(str(pg), st)
            self.page.text_right(PW - MR, self.page.y - s * 0.28 / 72.0, pgc, s)
            x2 = PW - MR - wchars(pgc, s) - 0.10
        else:
            x2 = PW - MR
        if x2 > x1 + 0.2:
            self.page.fig.add_artist(plt.Line2D([x1 / PW, x2 / PW],
                                                [(self.page.y - s * 0.06 / 72.0) / PH] * 2,
                                                color='0.45', lw=.4, ls=(0, (1, 2))))
        self.page.y -= s * 1.45 / 72.0

    def front_page(self, lines, size=10.5, title=None, gap=1.5):
        """One template page drawn top-to-bottom, with a centred title if given."""
        self.newpage() if self.n > 1 or self.page.y < PH - MT - 0.1 else None
        if title:
            chars = [(c, 0, 'b') for c in demath(title)]
            sz = 15.0
            while wchars(chars, sz) > TW and sz > 10:
                sz -= 0.5
            draw(self.page.fig, ML + (TW - wchars(chars, sz)) / 2,
                 self.page.y - sz * 1.6 / 72.0, chars, sz)
            self.page.y -= sz * 2.4 / 72.0
        for ln, style, sz in lines:
            t = demath(ln).replace('\ue000', '').replace('\ue001', '').replace('\ue002', '').replace('\ue003', '')
            chars = [(c, 0, style) for c in t]
            self.need(sz * 1.6 / 72.0)
            draw(self.page.fig, ML, self.page.y - sz * 0.3 / 72.0, chars, sz)
            self.page.y -= sz * gap / 72.0

    def finish(self):
        self.page.flush(self.n)
        self.pdf.close()
        return self.n


def _text_right(self, xr, y, chars, s):
    draw(self.page.fig if False else self.fig, xr - wchars(chars, s), y, chars, s)


Page.text_right = _text_right


def render(content, out, toc_pages=None):
    d = Doc(out)
    for item in content:
        k = item[0]
        if k == 'front':
            d.front_page(item[1], title=item[2] if len(item) > 2 else None,
                         gap=(item[3] if len(item) > 3 else 1.5))
        elif k == 'title':
            d.page.y -= 0.1 * CM
            for t in item[1].split('\n'):
                chars = [(c, 0, 'b') for c in demath(t)]
                s = 15.0
                while wchars(chars, s) > TW and s > 11:
                    s -= 0.5
                draw(d.page.fig, ML + (TW - wchars(chars, s)) / 2,
                     d.page.y - s * 0.30 / 72.0, chars, s)
                d.page.y -= s * 1.30 / 72.0
            d.page.y -= 0.1 * CM
        elif k == 'subtitle':
            chars = [(c, 0, 'i') for c in demath(item[1])]
            draw(d.page.fig, ML + (TW - wchars(chars, 10.5)) / 2, d.page.y - 10.5 * 0.30 / 72.0,
                 chars, 10.5)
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
                   ind=0.0, just=False)
        elif k == 'fig':
            t = item[1]
            d.figure(t[0], t[1], t[2] if len(t) > 2 else 15.5)
        elif k == 'table':
            v = item[1]
            d.table(v['caption'], v['cols'], v['rows'], v.get('widths'), v.get('fs', 8.0), v.get('note'))
        elif k == 'toc':
            for lvl, txt, pg in (toc_pages or []):
                d.toc_entry(lvl, txt, pg)
    return d.finish(), d.headings


if __name__ == '__main__':
    import content
    out = sys.argv[1] if len(sys.argv) > 1 else 'paper/MCM2027_A.pdf'
    n, heads = render(content.DOC, out)
    print('pages', n, 'missing glyphs', len(MISSING), sorted(set(m[0] for m in MISSING)))
