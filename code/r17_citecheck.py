"""Strict citation check: for every figure and table, list every mention OUTSIDE its caption
line, and flag any item whose only mentions are parenthetical ('Figure 2b') or none."""
import re, json, sys
T = open('notes/paper-text.txt').read().split('\n')
caps = {}      # id -> caption line index
for i, l in enumerate(T):
    m = re.match(r'\[FIGURE\] Figure (\d+)\.', l)
    if m: caps['F' + m.group(1)] = i
    m = re.match(r'\[TABLE\] Table (A?\d+)\.', l)
    if m: caps['T' + m.group(1)] = i

# strip caption lines only; keep every other line (including multi-line table bodies)
body_lines = [l for i, l in enumerate(T) if i not in set(caps.values())]
body = '\n'.join(body_lines)

res = {}
for key, idx in sorted(caps.items()):
    kind, num = key[0], key[1:]
    pat = (r'Figures? %s(?![0-9])' % num) if kind == 'F' else (r'Table %s(?![0-9])' % num)
    hits = []
    for m in re.finditer(pat, body):
        ctx = body[max(0, m.start()-70):m.end()+40].replace('\n', ' ')
        # parenthetical = the mention is immediately followed by a panel letter or inside brackets
        after = body[m.end():m.end()+2]
        paren = bool(re.match(r'[abc]\b', after))
        hits.append((ctx, paren))
    real = [h for h in hits if not h[1]]
    res[key] = dict(total=len(hits), non_parenthetical=len(real),
                    ok=len(real) > 0, contexts=[h[0] for h in real][:2])
bad = [k for k, v in res.items() if not v['ok']]
print('items checked:', len(res), '| not naturally cited:', bad)
for k in bad:
    print('  MISSING', k)
for k in sorted(res):
    v = res[k]
    print(f"  {k}: mentions={v['total']} natural={v['non_parenthetical']}")
json.dump(res, open('notes/citecheck.json', 'w'), indent=1)
sys.exit(1 if bad else 0)
