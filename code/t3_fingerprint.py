"""Test 3 (W20): the geometric-delay fingerprint of a candidate plane echo.

GPT's decisive test, adapted to the geometry the data actually supports (array in xOz,
translating along x; a wall parallel to the array plane cannot be reached with a yOz
array, and the 7 ps residual on 20 known standoffs already fixes xOz).

For a plane echo at depth D the operator tau_i(y) = sqrt(4y^2 + r_i^2)/c, r_i^2 = dx_i^2 + dz_i^2.
  * REAL plane: each channel peaks at the same y -> y_i = D            (beta = 0)
  * FIXED-LAG artifact (system ripple, common delay): sampling a fixed lag through the
    operator gives y_i = 0.5*sqrt((cT)^2 - r_i^2) ~ D - r_i^2/(8D)
    -> y_i regresses on r_i^2 with beta = -1/(8D)  (about -0.098 m per m^2 at D = 1.27 m)
So the sign and size of beta separates the two models, and the size of the effect
(1.5 cm across the array) is what decides whether this data can resolve it at all.
"""
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
import geo_att3 as G

C0, FS = 3e8, 4e9
KEEP = np.nonzero(G.KEEP)[0]
DX = G.LOC_X[KEEP] - G.LOC_X[G.TX_CH]
DZ = G.LOC_Z[KEEP] - G.LOC_Z[G.TX_CH]
R2 = DX ** 2 + DZ ** 2


def chan_prof(Z, ys, j=None):
    """(63, ny) mean |z| per channel over shots (or one shot)."""
    S = Z if j is None else Z[j:j + 1]
    out = np.zeros((len(KEEP), len(ys)))
    for k, ch in enumerate(KEEP):
        for n, z in enumerate(S):
            tau = np.sqrt(4 * ys ** 2 + R2[k]) / C0
            idx = tau * FS
            i0 = np.floor(idx).astype(int) % z.shape[-1]
            fr = idx - np.floor(idx)
            out[k] += np.abs(z[ch][i0] * (1 - fr) + z[ch][(i0 + 1) % z.shape[-1]] * fr)
    return out / len(S)


def peak_y(y, p, lo, hi):
    m = (y >= lo) & (y <= hi)
    i = np.nonzero(m)[0][np.argmax(p[m])]
    if i <= 0 or i >= len(p) - 1:
        return float(y[i]), float(p[i])
    a, b, c = p[i - 1], p[i], p[i + 1]
    d = 0.5 * (a - c) / (a - 2 * b + c) if (a - 2 * b + c) != 0 else 0.0
    return float(y[i] + d * (y[1] - y[0])), float(b)


def fit_beta(yi, w=None):
    if w is None:
        w = np.ones_like(yi)
    W = w / w.sum()
    x = R2 - (W * R2).sum()
    yv = yi - (W * yi).sum()
    beta = float((W * x * yv).sum() / (W * x * x).sum())
    c0 = float((W * yi).sum() - beta * (W * R2).sum())
    resid = yi - (c0 + beta * R2)
    return dict(beta=beta, c0_cm=round(c0 * 100, 1),
                spread_cm=round(float(np.std(yi)) * 100, 2),
                resid_cm=round(float(np.sqrt((W * resid ** 2).sum())) * 100, 2),
                pred_ripple_beta=round(-1 / (8 * c0), 3))


def run(tag, Z, ys, lo, hi, out):
    P = chan_prof(Z, ys)
    yi = np.array([peak_y(ys, P[k], lo, hi)[0] for k in range(len(KEEP))])
    amp = np.array([peak_y(ys, P[k], lo, hi)[1] for k in range(len(KEEP))])
    r = fit_beta(yi, amp)
    r['median_y_cm'] = round(float(np.median(yi)) * 100, 1)
    out[tag] = r
    print('%-18s median y = %6.1f cm  spread %5.2f cm  beta = %+.3f  (ripple predicts %+.3f)  resid %.2f cm'
          % (tag, r['median_y_cm'], r['spread_cm'], r['beta'], r['pred_ripple_beta'], r['resid_cm']), flush=True)
    return P, yi, amp


def main():
    ys = np.arange(0.25, 2.501, 0.01)
    out = {}
    W = np.load('scratch/q25_z33.npy')
    M = np.load('scratch/q25_z27_metal.npy')
    E = np.load('scratch/q25_z10_empty.npy')
    print('r_i^2 range: %.4f - %.4f m^2 (max expected shift %.1f cm at D=1.27)'
          % (R2.min(), R2.max(), (R2.max() - R2.min()) / (8 * 1.27) * 100))
    run('wall_B_1.27', W, ys, 1.15, 1.40, out)
    run('wall_A_0.33', W, ys, 0.26, 0.45, out)
    run('metal_1.23', M, ys, 1.12, 1.36, out)
    run('metal_1.87', M, ys, 1.75, 2.05, out)
    run('empty_1.23', E, ys, 1.12, 1.36, out)
    json.dump(out, open('notes/t3-fingerprint.json', 'w'), indent=1)


if __name__ == '__main__':
    main()
