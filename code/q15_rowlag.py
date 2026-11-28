"""Q1.5 geometric falsification: lag of the y=1.27 m return across the 8 channels of each
receiver row (single wall shots, no migration).

xOz model (the row is spread along x, aperture normal = y, array slides along x):
   tau = 2*sqrt(dx^2+y^2)/c  ->  tau ~ 2y/c + dx^2/(c y);  within a row dy=0, so the
   lag spread along the row is ~ dx^2/(c y) = 0.245 ns << 1 sample and is ZERO along z.
yOz model (row spread along y, normal = x):  within-row spread along x is ~0 and along z
   is dz^2/(2 c y) ~ 0.13 ns; a row would straddle the aperture -> not testable this way.
So the test is: is the lag variation quadratic in dx (xOz) or in dz (yOz)?
"""
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
import att3_pipe as ap, geo_att3 as G
from gload3 import tags

C0, FS = 3e8, 4e9
Y0 = 1.27
LO, HI = 7.0e-9, 10.0e-9


def peak_lag(zc):
    """Parabolic-interpolated lag of the |profile| peak inside [LO,HI], on unwrapped index."""
    n0, n1 = int(LO * FS), int(HI * FS)
    seg = np.abs(np.roll(zc, -n0))[:n1 - n0 + 2]  # extra point keeps k+1 in range
    k = int(np.argmax(seg[:n1 - n0]))
    a, b, c = seg[k - 1], seg[k], seg[k + 1]
    den = a - 2 * b + c
    off = 0.5 * (a - c) / den if den < 0 else 0.0
    return (n0 + k + off) / FS, float(b)


def main():
    T = tags('wall')
    row4_lag, row4_amp = [], []
    tx = np.array(G.tx_local())
    rows, row4 = [], None
    for t in T[:8]:
        z = ap.load_shot_z('wall', t)
        for r in range(8):
            pts = []
            for c in range(8):
                ch = 8 * r + c
                if ch == G.TX_CH:
                    continue
                lg, amp = peak_lag(z[ch])
                pts.append((lg, G.LOC_X[ch], G.LOC_Z[ch]))
                if r == 3:
                    row4_amp.append(amp)
                    row4_lag.append(lg)
            p = np.array(pts)
            t0 = 2 * Y0 / C0
            A = np.column_stack([np.ones(len(p)), (p[:, 1] - tx[0]) ** 2, (p[:, 2] - tx[1]) ** 2])
            co = np.linalg.lstsq(A, (p[:, 0] - t0) * 1e9, rcond=None)[0]
            rows.append([np.ptp(p[:, 0]) * 1e9, co[1], co[2]])
            if r == 3:
                rr = np.array(row4_lag); aa = np.array(row4_amp)
                if row4 is None:
                    row4 = {"lags_ns": [round(float(v * 1e9), 3) for v in rr],
                            "amp_dB_rel": [round(float(20 * np.log10(v / aa.max())), 2) for v in aa],
                            "spread_ns": round(float(np.ptp(rr) * 1e9), 3)}
    rows = np.array(rows)
    out = {
        "row4_single_shot": row4,
        "row4_lag_at_tx": round(float(peak_lag(ap.load_shot_z('wall', T[0])[G.TX_CH])[0] * 1e9), 3),
        "within_row_lag_spread_ns_mean": float(rows[:, 0].mean()),
        "within_row_lag_spread_ns_max": float(rows[:, 0].max()),
        "within_row_lag_spread_samples_mean": float(rows[:, 0].mean() * 4),
        "slope_dx2_ns_per_m2_mean": float(rows[:, 1].mean()),
        "slope_dx2_ns_per_m2_std": float(rows[:, 1].std()),
        "slope_dz2_ns_per_m2_mean": float(rows[:, 2].mean()),
        "slope_dz2_ns_per_m2_std": float(rows[:, 2].std()),
        "theory_xOz_slope_ns_per_m2": float(1 / (C0 * Y0) * 1e9),
        "theory_yOz_slope_ns_per_m2": float(1 / (2 * C0 * Y0) * 1e9),
        "pred_spread_xOz_ns_for_full_row": float((0.49 - 0.0) ** 2 / (C0 * Y0) * 1e9),
    }
    print(json.dumps(out, indent=1))
    return out


if __name__ == "__main__":
    o = main()
    json.dump(o, open(os.path.join(os.path.dirname(__file__), '..', 'notes', 'q15-rowlag.json'), 'w'), indent=1)
