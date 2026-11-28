"""Is a REAL wall echo (known distance) a sharp peak, or does the search window just
pick the maximum of the direct-wave tail?  Print the fine profile."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
import att3_pipe as ap, geo_att3 as G
from gload import load_group
from q1suppress import normalised, empty_baseline

C0, FS = 3e8, 4e9
dxA = G.LOC_X - G.LOC_X[G.TX_CH]; dzA = G.LOC_Z - G.LOC_Z[G.TX_CH]
NG = 10


def plane_profile(q, ys):
    out = np.zeros(len(ys))
    for k, y in enumerate(ys):
        tau = np.sqrt(dxA ** 2 + dzA ** 2 + (2 * y) ** 2) / C0
        idx = tau * FS; i0 = np.floor(idx).astype(int) % 4000; fr = idx - np.floor(idx)
        v = q[np.arange(64), i0] * (1 - fr) + q[np.arange(64), (i0 + 1) % 4000] * fr
        out[k] = np.abs(v[G.KEEP]).sum()
    return out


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


base = empty_baseline()
for g in ['data1-42cm', 'data6-121cm', 'data9-91cm']:
    d = float(g.split('-')[-1].replace('cm', '')) / 100
    ys = np.arange(max(0.25, d - 0.55), d + 0.55, 0.01)
    X, _ = load_group('附件2-测距数据/墙体数据', g)
    z = ap.profiles(X)
    p0 = plane_profile(z, ys); p0 = p0 / p0.max()
    p1 = plane_profile(norm_gate(z, base, False), ys); p1 = p1 / p1.max()
    print(f'--- {g}  true={d:.2f} m   (values are the profile, /max over the window)')
    hdr = '   y(m):' + ''.join(f'{y:7.2f}' for y in ys[::5])
    print(hdr)
    print('   V0  :' + ''.join(f'{v:7.2f}' for v in p0[::5]))
    print('   V1  :' + ''.join(f'{v:7.2f}' for v in p1[::5]))
    # prominence of the local max nearest truth
    for tag, p in (('V0', p0), ('V1', p1)):
        j = int(np.argmin(np.abs(ys - d)))
        seg = p[max(0, j - 15):j + 16]
        loc = np.median(np.concatenate([p[:max(1, j - 25)], p[j + 25:]])) if j > 25 else np.median(p[j + 25:])
        print(f'   {tag} peak at {ys[j]:.2f} rel={p[j]:.2f} local_floor={loc:.2f} prom={20*np.log10(p[j]/max(loc,1e-9)):+.1f} dB')
