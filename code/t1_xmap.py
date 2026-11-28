"""Test 1 (W20): is the stage-x mapping right?  Does a point target stay put?

A point target at ABSOLUTE (x_t, y_t) imaged on an absolute grid must give the same
x_peak for every stage position x_j (slope 0).  A double application of the stage
offset (or none in the grid while applied to the channels) makes x_peak move with x_j
(slope -1 in the absolute frame, or +1 in the array-local frame).

  1. real metal scene, 27 shots, 63-channel envelope backprojection per shot
  2. positive control: a synthetic POINT target injected into the same real records
     at known absolute (x_t, y_t) -> what slope does the estimator itself produce?
  3. clean control: the same point target injected into the empty-field records

Reported: per-shot (x_peak, y_peak), least-squares slope/intercept of x_peak vs x_j,
and the x scatter after removing the mean (cm).
"""
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
import geo_att3 as G
import att3_pipe as ap
from gload import load_group, groups, ref_lfm, NPS

C0, FS = 3e8, 4e9
KEEP = np.nonzero(G.KEEP)[0]
TX = np.array([G.LOC_X[G.TX_CH], G.LOC_Z[G.TX_CH]])


def stage(n, scene='metal'):
    return np.array([G.stage_x(j, n, scene) for j in range(n)])


def img_shot(z, sx, xs, ys):
    """63-channel incoherent (envelope) back-projection for one shot at stage x = sx."""
    rx = np.column_stack([G.LOC_X[KEEP] + sx, G.LOC_Z[KEEP]])
    tx = TX + np.array([sx, 0.0])
    XX, YY = np.meshgrid(xs, ys)
    dtx = np.sqrt((XX - tx[0]) ** 2 + YY ** 2 + (tx[1]) ** 2)
    acc = np.zeros(XX.shape)
    for k, ch in enumerate(KEEP):
        drx = np.sqrt((XX - rx[k, 0]) ** 2 + YY ** 2 + (rx[k, 1]) ** 2)
        idx = (dtx + drx) / C0 * FS
        i0 = np.floor(idx).astype(int) % NPS
        fr = idx - np.floor(idx)
        v = z[ch][i0] * (1 - fr) + z[ch][(i0 + 1) % NPS] * fr
        acc += np.abs(v)
    return acc


def peak_in(img, xs, ys, ylo, yhi):
    m = (ys >= ylo) & (ys <= yhi)
    sub = img[m]
    iy, ix = np.unravel_index(np.argmax(sub), sub.shape)
    return float(xs[ix]), float(ys[m][iy]), float(sub[iy, ix])


def fit(x, y):
    x = np.asarray(x); y = np.asarray(y)
    k, b = np.polyfit(x, y, 1)
    r = y - (k * x + b)
    return dict(slope=float(k), icept=float(b), resid_std_m=float(np.std(r)),
                resid_rms_cm=float(np.sqrt(np.mean(r ** 2)) * 100),
                corr=float(np.corrcoef(x, y)[0, 1]))


def point_echo(x_t, y_t, sx, amp=1.0):
    """raw-domain (64, 3*NPS) echo of a point scatterer at absolute (x_t, y_t)."""
    rx = np.column_stack([G.LOC_X + sx, G.LOC_Z])
    tx = TX + np.array([sx, 0.0])
    d_tx = np.sqrt((x_t - tx[0]) ** 2 + y_t ** 2 + tx[1] ** 2)
    d_rx = np.sqrt((x_t - rx[:, 0]) ** 2 + y_t ** 2 + rx[:, 1] ** 2)
    tau_ns = (d_tx + d_rx) / C0 * 1e9
    s = ref_lfm(NPS)
    f = np.fft.rfftfreq(NPS, 1 / FS)
    L = np.zeros((64, NPS))
    for i in range(64):
        L[i] = np.fft.irfft(np.fft.rfft(s) * np.exp(-2j * np.pi * f * tau_ns[i] * 1e-9), NPS)
    return np.tile(L, (1, 3)) * amp


def run(Z, n, scene, xs, ys, tags_):
    out = []
    sx = stage(n, scene)
    for j in range(n):
        img = img_shot(Z[j], sx[j], xs, ys)
        rec = dict(j=j + 1, stage_x_cm=round(sx[j] * 100, 1))
        for tag, lo, hi in tags_:
            xp, yp, a = peak_in(img, xs, ys, lo, hi)
            rec[tag] = dict(x_cm=round(xp * 100, 1), y_cm=round(yp * 100, 1), amp=round(a, 3))
        out.append(rec)
    return out, sx


def main():
    xs = np.arange(-0.25, 1.61, 0.01)
    ys = np.arange(0.20, 2.61, 0.02)
    BANDS = [('near', 0.30, 0.70), ('mid', 0.70, 1.40), ('far2', 1.60, 2.40), ('all', 0.50, 2.40)]
    Z = np.load('scratch/q25_z27_metal.npy')
    n = Z.shape[0]
    res = {}

    rows, sx = run(Z, n, 'metal', xs, ys, BANDS)
    res['metal_real'] = rows
    print('=== real metal, per-shot peaks ===', flush=True)
    for r in rows:
        print('  j=%2d x_j=%6.1f  near(%5.1f,%5.2f) mid(%5.1f,%5.2f) far2(%5.1f,%5.2f)'
              % (r['j'], r['stage_x_cm'], r['near']['x_cm'], r['near']['y_cm'],
                 r['mid']['x_cm'], r['mid']['y_cm'], r['far2']['x_cm'], r['far2']['y_cm']), flush=True)
    fits = {}
    for tag, _, _ in BANDS:
        fits['metal_real_' + tag] = fit(sx, [r[tag]['x_cm'] for r in rows])
        # array-local frame: x_local = x_peak - x_j
        loc = [r[tag]['x_cm'] - r['stage_x_cm'] for r in rows]
        fits['metal_real_' + tag + '_local'] = dict(**fit(sx, loc),
                                                   mean_cm=float(np.mean(loc)),
                                                   std_cm=float(np.std(loc)))
        fits['metal_real_' + tag]['spread_cm'] = float(np.std([r[tag]['x_cm'] for r in rows]))
    res['fits'] = fits
    print(json.dumps(fits, indent=1), flush=True)
    json.dump(res, open('notes/t1-xmap.json', 'w'), indent=1)


if __name__ == '__main__':
    main()
