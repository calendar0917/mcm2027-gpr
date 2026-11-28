"""W17 item 4 gate: RMSE on the 20 known-distance ranging groups, per chain variant."""
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
import att3_pipe as ap, geo_att3 as G
from gload import load_group, groups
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


def main():
    ys = np.arange(0.20, 1.60, 0.005)
    base = empty_baseline()
    res = {}
    for g, _ in groups('附件2-测距数据/墙体数据'):
        d = float(g.split('-')[-1].replace('cm', '')) / 100
        X, _ = load_group('附件2-测距数据/墙体数据', g)
        z = ap.profiles(X)
        r = dict(V0=plane_profile(z, ys),
                 V1=plane_profile(norm_gate(z, base, False), ys),
                 V2=plane_profile(norm_gate(z, None, True), ys),
                 V3=plane_profile(norm_gate(z, base, True), ys))
        row = dict(true=d)
        for v, p in r.items():
            m = np.abs(ys - d) < 0.20
            j = np.nonzero(m)[0][np.argmax(p[m])]
            row[v] = round(float((ys[j] - d) * 100), 2)
            row[v + '_y'] = round(float(ys[j]), 3)
        res[g] = row
        print(g, row, flush=True)
    summ = {}
    for v in ('V0', 'V1', 'V2', 'V3'):
        e = np.array([row[v] for row in res.values()])
        summ[v] = dict(mean=round(float(e.mean()), 2), std=round(float(e.std()), 2),
                       rmse=round(float(np.sqrt((e ** 2).mean())), 2),
                       maxabs=round(float(np.abs(e).max()), 2),
                       bias_corrected_rmse=round(float(np.sqrt(((e - e.mean()) ** 2).mean())), 2))
        print(v, summ[v], flush=True)
    json.dump(dict(per_group=res, summary=summ), open('notes/q25-rmse.json', 'w'), indent=1)


main()
