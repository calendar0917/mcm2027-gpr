"""Is the 0.63 m depth comb real?  Use the ranging dataset, where exactly one wall at a
known distance exists.  If its profile shows peaks at d and 2d, the comb is an artefact."""
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
from gload import load_group, groups
import calcomp
import att3_pipe as ap, geo_att3 as G

C0, FS = 3e8, 4e9
P = np.column_stack([G.LOC_X, G.LOC_Z])
T0 = np.array(G.tx_local())
DX, DZ = P[:, 0] - T0[0], P[:, 1] - T0[1]


def profile(zs, ys):
    out = np.zeros(len(ys), complex)
    for k, y in enumerate(ys):
        tau = np.sqrt(DX ** 2 + DZ ** 2 + (2 * y) ** 2) / C0
        idx = tau * FS
        i0 = np.floor(idx).astype(int) % 4000
        fr = idx - np.floor(idx)
        acc = 0.0
        for z in zs:
            v = z[np.arange(64), i0] * (1 - fr) + z[np.arange(64), (i0 + 1) % 4000] * fr
            acc = acc + (v * np.exp(1j * 2 * np.pi * 1e9 * tau))[G.KEEP].sum()
        out[k] = acc
    return np.abs(out)


def main():
    gs = [(g, t) for g, t in groups('附件2-测距数据/墙体数据')]
    ys = np.arange(0.15, 3.0, 0.005)
    out = {}
    for g, t in gs[:5] + gs[-3:]:
        d_cm = float(g.split('data')[-1].split('cm')[0].split('-')[-1])
        X, meta = load_group('附件2-测距数据/墙体数据', g)
        z = ap.profiles(X)
        a = profile([z], ys)
        r = a / a.max()
        idx = [i for i in range(2, len(r) - 2) if r[i] > r[i - 1] and r[i] > r[i + 1] and r[i] > 0.12]
        pk = sorted([[round(float(ys[i]), 3), round(float(r[i]), 3)] for i in idx], key=lambda q: -q[1])[:6]
        jd = int(np.argmin(np.abs(ys - d_cm / 100)))
        j2 = int(np.argmin(np.abs(ys - 2 * d_cm / 100)))
        out[g] = dict(true_m=d_cm / 100, peaks=pk,
                      rel_at_d=round(float(r[jd]), 3), rel_at_2d=round(float(r[j2]), 3),
                      d_over_2d_db=round(float(20 * np.log10(r[jd] / max(r[j2], 1e-9))), 1))
        print(g, d_cm, "d/2d dB", out[g]['d_over_2d_db'], pk[:4])
    json.dump(out, open('notes/q23-comb.json', 'w'), indent=1)


main()
