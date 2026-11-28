"""Envelope-domain background subtraction: empty-field baseline vs each ranging group.
Tests whether 'wall = scene profile minus empty baseline' recovers the known distance."""
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
import att3_pipe as ap, geo_att3 as G
from gload import load_group, groups

C0, FS = 3e8, 4e9
P = np.column_stack([G.LOC_X, G.LOC_Z])
T0 = np.array(G.tx_local())
DX, DZ = P[:, 0] - T0[0], P[:, 1] - T0[1]
YS = np.arange(0.10, 2.601, 0.01)


def env_profile(zs, ys=YS):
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


def main():
    base = []
    for g, t in groups('附件2-测距数据/空场数据'):
        X, _ = load_group('附件2-测距数据/空场数据', g)
        base.append(env_profile([ap.profiles(X)]))
        if len(base) >= 4:
            break
    B = np.mean(base, 0)
    res = {}
    errs = []
    for g, t in groups('附件2-测距数据/墙体数据'):
        d = float(g.split('data')[-1].split('cm')[0].split('-')[-1]) / 100
        X, _ = load_group('附件2-测距数据/墙体数据', g)
        a = env_profile([ap.profiles(X)])
        m = np.abs(YS - d) < 0.25
        jj = np.nonzero(m)[0][np.argmax((a - B)[m])]
        e = float((YS[jj] - d) * 100)
        errs.append(e)
        res[g] = dict(true_cm=round(d * 100, 1), est_cm=round(float(YS[jj] * 100), 1), err_cm=round(e, 2))
        print(g, res[g], flush=True)
    e = np.array(errs)
    res['_summary'] = dict(mean_cm=round(float(e.mean()), 2), std_cm=round(float(e.std()), 2),
                           rmse_cm=round(float(np.sqrt((e ** 2).mean())), 2),
                           max_abs_cm=round(float(np.abs(e).max()), 2), n=len(e))
    print(res['_summary'])
    json.dump(res, open('notes/q24-bgsub.json', 'w'), indent=1)


main()
