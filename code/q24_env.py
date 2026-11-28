"""Incoherent (envelope) plane migration: sum of |compressed pulse| at each channel's
plane delay.  Phase-insensitive, so immune to the residual-calibration phase errors.
Validated on the ranging data where the true distance is known."""
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
import att3_pipe as ap, geo_att3 as G
from gload import load_group, groups

C0, FS = 3e8, 4e9
P = np.column_stack([G.LOC_X, G.LOC_Z])
T0 = np.array(G.tx_local())
DX, DZ = P[:, 0] - T0[0], P[:, 1] - T0[1]


def env_profile(zs, ys, gate_y=0.0):
    out = np.zeros(len(ys))
    for k, y in enumerate(ys):
        tau = np.sqrt(DX ** 2 + DZ ** 2 + (2 * y) ** 2) / C0
        idx = tau * FS
        i0 = np.floor(idx).astype(int) % 4000
        fr = idx - np.floor(idx)
        acc = 0.0
        for z in zs:
            v = z[np.arange(64), i0] * (1 - fr) + z[np.arange(64), (i0 + 1) % 4000] * fr
            acc = acc + np.abs(v[G.KEEP]).sum()
        out[k] = acc
    return out


def peaks(ys, a, thr=0.6, minsep=0.03):
    r = a / a.max()
    idx = [i for i in range(2, len(r) - 2) if r[i] > r[i - 1] and r[i] > r[i + 1] and r[i] > thr]
    out = sorted([[round(float(ys[i]), 3), round(float(r[i]), 3)] for i in idx], key=lambda q: -q[1])
    keep = []
    for q in out:
        if all(abs(q[0] - p[0]) > minsep for p in keep):
            keep.append(q)
    return sorted(keep)


def main():
    ys = np.arange(0.10, 2.601, 0.01)
    res = {}
    for g, t in groups('附件2-测距数据/墙体数据'):
        d = float(g.split('data')[-1].split('cm')[0].split('-')[-1]) / 100
        X, _ = load_group('附件2-测距数据/墙体数据', g)
        a = env_profile([ap.profiles(X)], ys)
        r = a / a.max()
        m = np.abs(ys - d) < 0.15
        jj = np.nonzero(m)[0][np.argmax(r[m])]
        res[g] = dict(true_cm=round(d * 100, 1), est_cm=round(float(ys[jj] * 100), 1),
                      err_cm=round(float((ys[jj] - d) * 100), 2),
                      top=peaks(ys, a)[:4])
        print(g, res[g], flush=True)
    errs = np.array([v['err_cm'] for v in res.values()])
    res['_summary'] = dict(mean_err_cm=round(float(errs.mean()), 2),
                           std_cm=round(float(errs.std()), 2),
                           rmse_cm=round(float(np.sqrt((errs ** 2).mean())), 2),
                           max_abs_cm=round(float(np.abs(errs).max()), 2), n=len(errs))
    print(res['_summary'])
    json.dump(res, open('notes/q24-env-range.json', 'w'), indent=1)


main()
