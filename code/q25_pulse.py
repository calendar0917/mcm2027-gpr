"""Look at the compressed profile vs lag directly: is a known wall a real pulse?"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
import att3_pipe as ap, geo_att3 as G
from gload import load_group
from q1suppress import normalised, empty_baseline

C0, FS = 3e8, 4e9
NG = 10


def dpeak(z):
    return np.argmax(np.abs(z[:, :20]), axis=1)


def norm_gate(z, base=None, gate=True):
    pk = z[np.arange(64), dpeak(z)]; pk = np.where(np.abs(pk) > 0, pk, 1)
    q = z / pk[:, None]
    if base is not None:
        q = q - base
    if gate:
        q = q.copy(); q[:, :NG] = 0
    return q


def db(x):
    return 20 * np.log10(np.maximum(x, 1e-9))


base = empty_baseline()
for g in ['data6-121cm', 'data9-91cm', 'data1-42cm']:
    d = float(g.split('-')[-1].replace('cm', '')) / 100
    X, _ = load_group('附件2-测距数据/墙体数据', g)
    z = ap.profiles(X)
    q = norm_gate(z, None, False)
    m = np.abs(q[G.KEEP]).mean(axis=0)          # mean |z| over 63 channels, direct=1
    tgt = int(round(2 * d / 3e8 * FS))
    print(f'--- {g} true {d:.2f} m -> expected lag {tgt} samples')
    print('lag :', ' '.join(f'{n:4d}' for n in range(4, 64, 2)))
    print('dB  :', ' '.join(f'{v:4.0f}' for v in db(m[4:64:2])))
    print('     (peak at lag', int(np.argmax(m[4:]) + 4), '=', round(db(m[4:].max()),1), 'dB)')
    # per channel of row 4 around the target lag
    print('row4 |z| dB around lag', tgt, ':')
    for c in range(24, 32):
        seg = db(np.abs(q[c, max(0,tgt-4):tgt+5]))
        print('  ch', c, ' '.join(f'{v:4.0f}' for v in seg))
