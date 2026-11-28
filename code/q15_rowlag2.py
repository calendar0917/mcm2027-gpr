"""Robust check: quadratic-in-dx fit per row with SNR weighting, plus which channels are
off-curve (spur peaks).  Also a fix for the parabolic-interp edge when the peak sits at
the window edge (k=0)."""
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
import att3_pipe as ap, geo_att3 as G
from gload3 import tags

C0, FS = 3e8, 4e9
Y0 = 1.27
LO, HI = 6.5e-9, 10.5e-9


def peak_lag(zc):
    n0, n1 = int(LO * FS), int(HI * FS)
    seg = np.abs(np.roll(zc, -n0))[:n1 - n0 + 2]
    k = int(np.argmax(seg[:n1 - n0]))
    a, b, c = seg[k - 1], seg[k], seg[k + 1]
    den = a - 2 * b + c
    off = 0.5 * (a - c) / den if den < 0 else 0.0
    med = np.median(seg[:n1 - n0])
    return (n0 + k + off) * 1e9 / FS, float(b / max(med, 1e-30))


def main():
    T = tags('wall')
    tx = np.array(G.tx_local())
    rows = []
    first = None
    for i, t in enumerate(T[:12]):
        z = ap.load_shot_z('wall', t)
        for r in range(8):
            lg, snr, dx = [], [], []
            for c in range(8):
                ch = 8 * r + c
                if ch == G.TX_CH:
                    continue
                l, s = peak_lag(z[ch])
                lg.append(l); snr.append(s); dx.append((G.LOC_X[ch] - tx[0]) ** 2)
            lg, snr, dx = np.array(lg), np.array(snr), np.array(dx)
            w = np.clip(np.log10(np.maximum(snr, 1)), 0, None)
            A = np.column_stack([np.ones(len(dx)), dx])
            co = np.linalg.lstsq(A * w[:, None], lg * w, rcond=None)[0]
            resid = lg - A @ co
            rows.append([co[1], np.ptp(lg), resid.std(), (np.abs(resid) > 0.3).sum()])
            if r == 3 and first is None:
                first = dict(chan=[int(8 * r + c) for c in range(8) if 8 * r + c != G.TX_CH],
                             lag_ns=[round(float(v), 3) for v in lg],
                             snr=[round(float(v), 1) for v in snr],
                             fit_slope_ns_per_m2=round(float(co[1]), 3),
                             omega_Hz=round(float(co[1]) * 1e-9 * C0, 4))
    rows = np.array(rows)
    out = dict(
        windows_ns=[LO * 1e9, HI * 1e9],
        row4=first,
        slope_dx2_mean=float(rows[:, 0].mean()), slope_dx2_median=float(np.median(rows[:, 0])),
        slope_dx2_std=float(rows[:, 0].std()),
        theory_xOz=float(1 / (C0 * Y0) * 1e9),
        spread_mean_ns=float(rows[:, 1].mean()), spread_median_ns=float(np.median(rows[:, 1])),
        resid_std_ns=float(rows[:, 2].mean()), n_offcurve_mean=float(rows[:, 3].mean()),
        n_rowshots=len(rows))
    print(json.dumps(out, indent=1))
    json.dump(out, open(os.path.join(os.path.dirname(__file__), '..', 'notes', 'q15-rowlag2.json'), 'w'), indent=1)


main()
