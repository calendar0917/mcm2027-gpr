"""Export the current paper to plain text for the independent read, and list the heading tree."""
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
sys.path.insert(0, 'paper')
import content
from demath import demath, SUB_ON, SUB_OFF, SUP_ON, SUP_OFF


def plain(t):
    """Render markers as readable inline notation for a plain-text export."""
    d = demath(t)
    d = d.replace(SUB_ON, '_').replace(SUB_OFF, '')
    d = d.replace(SUP_ON, '^').replace(SUP_OFF, '')
    return d

out, heads = [], []
for it in content.DOC:
    k = it[0]
    if k == 'front':
        for ln, st, sz in it[1]:
            if ln.strip():
                out.append(plain(ln))
    elif k == 'title':
        out.append(plain(it[1]).replace('\n', ' '))
    elif k == 'h1':
        heads.append(('H1', it[1])); out.append('\n# ' + it[1])
    elif k == 'h1n':
        heads.append(('H1', it[1])); out.append('\n# ' + it[1])
    elif k == 'h2':
        heads.append(('H2', it[1])); out.append('\n## ' + it[1])
    elif k in ('p', 'pn', 'eq'):
        out.append(plain(it[1]))
    elif k == 'bul':
        out.append('  - ' + plain(it[1]))
    elif k == 'fig':
        out.append('[FIGURE] ' + plain(it[1][1]))
    elif k == 'table':
        v = it[1]
        out.append('[TABLE] ' + plain(v['caption']))
        out.append('  | ' + ' | '.join(plain(str(c)) for c in v['cols']))
        for r in v['rows']:
            out.append('  | ' + ' | '.join(plain(str(c)) for c in r))
        if v.get('note'):
            out.append('  note: ' + plain(v['note']))
txt = '\n'.join(out)
open('notes/paper-text.txt', 'w').write(txt)
print('chars', len(txt), 'headings', len(heads))
for lvl, t in heads:
    print(('  ' if lvl == 'H2' else '') + t)
