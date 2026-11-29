"""Minimal PDF text extractor for XeLaTeX output: parses ToUnicode CMaps so text is real
Unicode, then reports per-page text. No third-party PDF library."""
import re, zlib, sys, json

data = open(sys.argv[1], 'rb').read()
objs = {}
for m in re.finditer(rb'(\d+)\s+0\s+obj(.*?)endobj', data, re.S):
    objs[int(m.group(1))] = m.group(2)

def stream_of(num):
    b = objs.get(num, b'')
    m = re.search(rb'stream\r?\n(.*?)\r?\nendstream', b, re.S)
    if not m: return b''
    raw = m.group(1)
    try: return zlib.decompress(raw)
    except Exception: return raw

def tounicode(num):
    """parse /ToUnicode N 0 R of a font object -> {code:int -> str}"""
    b = objs.get(num, b'')
    m = re.search(rb'/ToUnicode\s+(\d+)\s+0\s+R', b)
    if not m: return {}
    st = stream_of(int(m.group(1)))
    cmap = {}
    for blk in re.findall(rb'beginbfchar(.*?)endbfchar', st, re.S):
        for a, c in re.findall(rb'<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>', blk):
            try: cmap[int(a, 16)] = bytes.fromhex(c.decode()).decode('utf-16-be', 'ignore')
            except Exception: pass
    for blk in re.findall(rb'beginbfrange(.*?)endbfrange', st, re.S):
        for a, b2, c in re.findall(rb'<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>', blk):
            lo, hi = int(a, 16), int(b2, 16)
            base = int(c, 16)
            for k in range(min(hi-lo+1, 512)):
                try: cmap[lo+k] = chr(base+k)
                except Exception: pass
    return cmap

pages = sorted(n for n, b in objs.items() if re.search(rb'/Type\s*/Page[^s]', b))
print('pages:', len(pages), file=sys.stderr)
out = []
for pi, num in enumerate(pages, 1):
    b = objs[num]
    res = b
    m = re.search(rb'/Resources\s+(\d+)\s+0\s+R', b)
    if m: res = objs.get(int(m.group(1)), b'')
    fonts = {}
    if b'/Resources' not in res and b'/Font' in b:
        res = b
    for name, onum in re.findall(rb'/(F\d+)\s+(\d+)\s+0\s+R', res):
        fonts[name.decode()] = tounicode(int(onum))
    m = re.search(rb'/Contents\s*\[?\s*(\d+)\s+0\s+R', b)
    if not m: out.append(''); continue
    st = stream_of(int(m.group(1)))
    txt = []
    cur = None
    for tok in re.finditer(rb'/(F\d+)\s+[\d.]+\s+Tf|\((?:[^()\\]|\\.)*\)\s*Tj|<[0-9A-Fa-f\s]+>\s*Tj|\[(?:[^\[\]]*)\]\s*TJ', st):
        s = tok.group(0)
        if s.endswith(b'Tf'):
            cur = tok.group(1).decode(); continue
        cm = fonts.get(cur, {})
        if s.startswith(b'<'):
            hx = re.sub(rb'[^0-9A-Fa-f]', b'', s[1:s.index(b'>')])
            for k in range(0, len(hx), 4):
                code = int(hx[k:k+4], 16)
                txt.append(cm.get(code, ''))
        elif s.startswith(b'['):
            for h in re.findall(rb'<([0-9A-Fa-f]+)>', s):
                for k in range(0, len(h), 4):
                    txt.append(cm.get(int(h[k:k+4], 16), ''))
            for lit in re.findall(rb'\((?:[^()\\]|\\.)*\)', s):
                for code in lit[1:-1]:
                    txt.append(cm.get(code, chr(code) if 32 <= code < 127 else ''))
        else:
            lit = re.search(rb'\((.*)\)\s*Tj', s, re.S)
            if lit:
                body = lit.group(1)
                for code in body:
                    txt.append(cm.get(code, chr(code) if 32 <= code < 127 else ''))
    out.append(''.join(txt))
json.dump(out, open('notes/latexpdf-pages.json', 'w'))
for i, t in enumerate(out[:6], 1):
    print(f'--- p{i} ({len(t)} chars): {t[:160]!r}')
print('...')
for i in (29, 30, 31, 33):
    if i <= len(out): print(f'--- p{i}: {out[i-1][:120]!r}')
