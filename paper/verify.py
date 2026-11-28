"""Acceptance checks requested by the reviewer: no LastResort, no Type3, zero missing glyphs."""
import sys, os, re, json
sys.path.insert(0, os.path.dirname(__file__))
import build_pdf as B
import content
from demath import demath

PDF = sys.argv[1] if len(sys.argv) > 1 else 'paper/MCM2027_A.pdf'
b = open(PDF, 'rb').read()
out = {}
out['lastresort'] = b.count(b'LastResort')
out['type3'] = b.count(b'/Type3') + b.count(b'/Subtype /Type3')
out['fontfile2'] = b.count(b'/FontFile2')
out['fontfile3'] = b.count(b'/FontFile3')
out['pdf_bytes'] = len(b)

# every character that the layout engine actually draws
texts = []
for it in content.DOC:
    k = it[0]
    if k in ('p', 'pn', 'bul', 'h1', 'h2', 'h1n', 'title', 'subtitle'):
        texts.append((it[1], 'r'))
    elif k == 'eq':
        texts.append((it[1], 'r'))
    elif k == 'fig':
        texts.append((it[1][1], 'r'))
    elif k == 'table':
        v = it[1]
        texts.append((v['caption'], 'r'))
        texts += [(str(c), 'r') for c in v['cols']]
        texts += [(str(c), 'r') for r in v['rows'] for c in r]
        if v.get('note'):
            texts.append((v['note'], 'r'))
        for w in v.get('widths') or []:
            pass
    elif k == 'toc':
        texts.append((''.join(t for _, t, _ in json.load(open('paper/toc_list.json'))), 'r'))

seen = {}
nonascii = 0
for t, st in texts:
    d = demath(t)
    for ch in d:
        if ch in (B.SUB_ON if hasattr(B, 'SUB_ON') else '\ue000', '\ue001', '\ue002', '\ue003'):
            continue
        if ord(ch) < 32:
            continue
        if ord(ch) > 127:
            nonascii += 1
        seen.setdefault(ch, 0)
        seen[ch] += 1

primary = fallback = missing = 0
miss_list = []
for ch in seen:
    st = 'r'
    if B.has_glyph(B.FF[st], ch):
        primary += 1
    elif B.has_glyph(B.FB, ch):
        fallback += 1
    else:
        missing += 1
        miss_list.append(ch)
out['distinct_chars'] = len(seen)
out['nonascii_occurrences'] = nonascii
out['glyphs_in_libserif'] = primary
out['glyphs_via_dejavu_fallback'] = fallback
out['fallback_chars'] = ''.join(sorted(k for k in seen if not B.has_glyph(B.FF['r'], k)))
out['missing_glyphs'] = missing
out['missing_list'] = miss_list
print(json.dumps(out, indent=1, ensure_ascii=False))
json.dump(out, open('notes/paper-verify.json', 'w'), indent=1)
assert out['lastresort'] == 0 and out['type3'] == 0 and out['missing_glyphs'] == 0, 'FAIL'
print('ACCEPTANCE OK')
