"""Full 0.35-2.5 m peak table for the 33-shot coherent depth profile, no-gain vs gain,
plus the noise floor of the 1.8-2.5 m stretch and the single-shot vs 33-shot floor."""
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
import att3_pipe as ap, geo_att3 as G
from gload3 import tags

C0, FS = 3e8, 4e9
ALPHA, TAU0 = 0.79, 2e-9
KEEP = G.KEEP
P = np.column_stack([G.LOC_X, G.LOC_Z])
T0 = np.array(G.tx_local())
DX, DZ = P[:, 0] - T0[0], P[:, 1] - T0[1]


def profile(zs, ys, alpha=0.0):
    out = np.zeros(len(ys), complex)
    for k, y in enumerate(ys):
        tau = np.sqrt(DX ** 2 + DZ ** 2 + (2 * y) ** 2) / C0
        idx = tau * FS
        i0 = np.floor(idx).astype(int) % 4000
        fr = idx - np.floor(idx)
        g = (np.maximum(tau, TAU0) / TAU0) ** alpha if alpha else np.ones(64)
        acc = 0.0
        for z in zs:
            v = z[np.arange(64), i0] * (1 - fr) + z[np.arange(64), (i0 + 1) % 4000] * fr
            acc = acc + (v * np.exp(1j * 2 * np.pi * 1e9 * tau) * g)[KEEP].sum()
        out[k] = acc
    return np.abs(out)


def peaks(y, a, thr=0.03, minsep=0.05):
    rel = a / a.max()
    out = []
    for i in range(2, len(rel) - 2):
        if rel[i] < thr:
            continue
        if not (rel[i] >= rel[i - 1] and rel[i] >= rel[i + 1]):
            continue
        seg = rel[i - 3:i + 4]
        sd = np.std(np.diff(rel[max(0, i - 20):i + 20])) + 1e-12
        out.append([round(float(y[i]), 3), round(float(rel[i]), 3),
                    round(float((rel[i] - np.median(rel)) / sd), 2)])
    out.sort(key=lambda r: -r[1])
    keep = []
    for r in out:
        if all(abs(r[0] - q[0]) > minsep for q in keep):
            keep.append(r)
    return sorted(keep)


def width(y, rel, y0):
    i = int(np.argmin(np.abs(y - y0)))
    h = rel[i] / 2
    L = i
    while L > 0 and rel[L] > h:
        L -= 1
    R = i
    while R < len(rel) - 1 and rel[R] > h:
        R += 1
    return float(y[R] - y[L])


def main():
    T = tags('wall')
    zs = [ap.load_shot_z('wall', t) for t in T]
    ys = np.arange(0.35, 2.501, 0.005)
    a0 = profile(zs[:1], ys, 0.0)
    a33 = profile(zs, ys, 0.0)
    a33g = profile(zs, ys, ALPHA)
    p0, p33, p33g = peaks(ys, a0), peaks(ys, a33), peaks(ys, a33g)
    for p, arr in ((p0, a0), (p33, a33), (p33g, a33g)):
        for r in p:
            r.append(round(width(ys, arr / arr.max(), r[0]), 3))
    far = (ys >= 1.8) & (ys <= 2.5)
    far2 = (ys >= 2.2) & (ys <= 2.5)
    mid = (ys >= 0.35) & (ys <= 0.35)
    out = dict(
        grid_step_m=0.005,
        single_shot_peaks_y_amp_signif_width=p0,
        coherent33_peaks_y_amp_signif_width=p33,
        coherent33_gain_peaks_y_amp_signif_width=p33g,
        noise_floor=dict(
            single_shot_1p8_2p5_rel=float((a0[far] / a0.max()).mean()),
            coherent33_1p8_2p5_rel=float((a33[far] / a33.max()).mean()),
            coherent33_1p8_2p5_median_rel=float(np.median(a33[far] / a33.max())),
            coherent33_gain_1p8_2p5_rel=float((a33g[far] / a33g.max()).mean()),
            coherent33_1p8_2p5_min_rel=float((a33[far] / a33.max()).min()),
            coherent33_1p8_2p5_max_rel=float((a33[far] / a33.max()).max()),
            coherent33_2p2_2p5_median_rel=float(np.median(a33[far2] / a33.max())),
            dyn_range_dB=float(20 * np.log10((a33 / a33.max()).max() / np.median(a33[far]) * a33.max() / a33.max())),
        ),
        dyn_range_dB=float(20 * np.log10(1 / np.median(a33[far] / a33.max()))),
        dyn_range_single_dB=float(20 * np.log10(1 / np.median(a0[far] / a0.max()))),
    )
    seg = ys[far]
    out["far_segment_profile"] = [[round(float(yy), 2), round(float(v), 3)]
                                  for yy, v in zip(seg[::10], (a33[far] / a33.max())[::10])]
    print(json.dumps(out, indent=1)[:4000])
    json.dump(out, open(os.path.join(os.path.dirname(__file__), '..', 'notes', 'q23-peaks.json'), 'w'), indent=1)


main()
