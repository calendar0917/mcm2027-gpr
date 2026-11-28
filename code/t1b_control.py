"""Test 1b (W20): positive/negative controls for the stage-x mapping.

Estimator under test
  img_j(X, y) = sum over 63 ch of |z_j[ch]| sampled at tau = (|Tx-P| + |P-Rx|)/c,
  P = (X, y) on an ABSOLUTE grid, Tx and Rx both displaced by the stage x_j.

Positive control: a synthetic point scatterer at absolute (x_t, y_t), added to the
real metal records in the analytic (post-matched-filter) domain, imaged with the same
operator.  Its per-shot peak MUST stay at x_t.
Negative control: the same point scatterer imaged with the stage applied twice to the
receivers (rx = rxl + 2*sx) - the bug this test is designed to catch.  Its peak must
walk away from x_t at -1 cm per cm.
"""
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
import geo_att3 as G
import t1_xmap as T
from gload import ref_lfm, NPS

KEEP = np.nonzero(G.KEEP)[0]
TX = np.array([G.LOC_X[G.TX_CH], G.LOC_Z[G.TX_CH]])


def analytic_pulse():
    s = ref_lfm(NPS)
    p = np.fft.irfft(np.abs(np.fft.rfft(s)) ** 2, NPS)
    from scipy.signal import hilbert
    return hilbert(p)


def add_point(z, sx, x_t, y_t, rel=0.20):
    """Add a point scatterer at absolute (x_t,y_t) to the analytic profiles z (64,NPS).

    Peak of the injected compressed pulse = rel * that channel's direct-wave peak.
    """
    rx = np.column_stack([G.LOC_X + sx, G.LOC_Z])
    tx = TX + np.array([sx, 0.0])
    d_tx = np.sqrt((x_t - tx[0]) ** 2 + y_t ** 2 + tx[1] ** 2)
    d_rx = np.sqrt((x_t - rx[:, 0]) ** 2 + y_t ** 2 + rx[:, 1] ** 2)
    tau = (d_tx + d_rx) / T.C0 * T.FS
    p = analytic_pulse()
    out = z.copy()
    for ch in KEEP:
        pk = np.abs(z[ch, :20]).max()
        idx = np.floor(tau[ch]).astype(int)
        fr = tau[ch] - idx
        # analytic pulse resampled at the fractional delay
        pp = (1 - fr) * p + fr * np.roll(p, -1)
        out[ch] += rel * pk * np.roll(pp, idx)
    return out


def img_shot(z, sx, xs, ys, double_stage=False):
    m = 2.0 if double_stage else 1.0
    rx = np.column_stack([G.LOC_X[KEEP] + m * sx, G.LOC_Z[KEEP]])
    tx = TX + np.array([m * sx, 0.0])
    XX, YY = np.meshgrid(xs, ys)
    dtx = np.sqrt((XX - tx[0]) ** 2 + YY ** 2 + tx[1] ** 2)
    acc = np.zeros(XX.shape)
    for k, ch in enumerate(KEEP):
        drx = np.sqrt((XX - rx[k, 0]) ** 2 + YY ** 2 + rx[k, 1] ** 2)
        idx = (dtx + drx) / T.C0 * T.FS
        i0 = np.floor(idx).astype(int) % NPS
        fr = idx - np.floor(idx)
        v = z[ch][i0] * (1 - fr) + z[ch][(i0 + 1) % NPS] * fr
        acc += np.abs(v)
    return acc


def centroid(img, xs, ys):
    """intensity-weighted centroid inside the (already cropped) window."""
    w = img - img.min()
    if w.sum() <= 0:
        return np.nan, np.nan
    XX, YY = np.meshgrid(xs, ys)
    return float((w * XX).sum() / w.sum()), float((w * YY).sum() / w.sum())


def main():
    Z0 = np.load('scratch/q25_z27_metal.npy')
    n = Z0.shape[0]
    sx = np.array([G.stage_x(j, n, 'metal') for j in range(n)])
    XT, YT = 0.60, 1.00
    wx = np.arange(XT - 0.35, XT + 0.35 + 1e-9, 0.01)
    wy = np.arange(YT - 0.30, YT + 0.30 + 1e-9, 0.02)
    res = {}
    for tag, dbl in (('pos_control', False), ('neg_double_stage', True)):
        rows = []
        for j in range(n):
            z = add_point(Z0[j], sx[j], XT, YT)
            im = img_shot(z, sx[j], wx, wy, double_stage=dbl)
            iy, ix = np.unravel_index(np.argmax(im), im.shape)
            cx, cy = centroid(im, wx, wy)
            rows.append(dict(j=j + 1, x_j=round(sx[j] * 100, 1),
                             x_cm=round(float(wx[ix]) * 100, 1),
                             y_cm=round(float(wy[iy]) * 100, 1),
                             cx_cm=round(cx * 100, 1)))
        xp = np.array([r['x_cm'] for r in rows])
        k, b = np.polyfit(sx, xp / 100, 1)
        res[tag] = dict(rows=rows, slope=round(float(k), 3),
                        icept_cm=round(float(b * 100), 1),
                        mean_x_cm=round(float(xp.mean()), 1),
                        std_x_cm=round(float(xp.std()), 1),
                        corr=round(float(np.corrcoef(sx, xp)[0, 1]), 3))
        print(tag, {q: res[tag][q] for q in ('slope', 'icept_cm', 'mean_x_cm', 'std_x_cm', 'corr')})
        print('   x_cm per shot:', [r['x_cm'] for r in rows])
    json.dump(res, open('notes/t1-control.json', 'w'), indent=1)


if __name__ == '__main__':
    main()
