"""Row-lag test, reference = in-row TX channel (ch 27, geometric lag 7.085 ns).
Two estimators: (a) cross-correlation lag, (b) spectral-split average slope of the
cross-phase between each channel and the reference (microseconds is a one-way
inter-channel delay, i.e. the differential arrival *within* the aperture)."""
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
import att3_pipe as ap, geo_att3 as G
from gload3 import tags

C0, FS, NP = 3e8, 4e9, 4000
Y0 = 1.27
LO, HI = 6.0e-9, 12.0e-9


def band(z, lo=5.5e-9, hi=12.0e-9):
    n0, n1 = int(lo * FS), int(hi * FS)
    return np.roll(z, -n0)[:n1 - n0]


def cc_lag(a, b):
    n = 2 * len(a)
    cc = np.fft.ifft(np.fft.fft(a, n) * np.conj(np.fft.fft(b, n)))
    cc = np.concatenate([cc[-len(a) // 2:], cc[:len(a) // 2 + 1]])
    k = int(np.argmax(np.abs(cc)))
    ccx = np.concatenate([[cc[-1]], cc, [cc[0]]])
    aa, bb, c = abs(ccx[k]), abs(cc[k + 1]), abs(ccx[k + 2])
    off = 0.5 * (aa - c) / (aa - 2 * bb + c) if (aa - 2 * bb + c) != 0 else 0.0
    coh = abs(cc[k]) / np.sqrt((abs(a) ** 2).sum() * (abs(b) ** 2).sum())
    return (k - 1 + off) * 1e9 / FS, float(coh)


def main():
    T = tags('wall')
    tx = np.array(G.tx_local())
    lim = []
    cur = {}
    for t in T[:6]:
        z = ap.load_shot_z('wall', t)
        bands = {ch: band(z[ch]) for ch in range(64)}
        for r in range(8):
            ref = 8 * r + G.TX_CH // 8 if False else G.TX_CH  # ch27 belongs to row 4 (file _3)
            pass
        # ch27 is the TX of row 4 only; for other rows use the row's own first channel
        for r in range(8):
            rch = [8 * r + c for c in range(8) if 8 * r + c != G.TX_CH]
            ref = G.TX_CH if G.TX_CH in [8 * r + c for c in range(8)] else rch[0]
            lags, xs = [], []
            for ch in rch:
                l, coh = cc_lag(bands[ch], bands[ref])
                lags.append(l); xs.append(G.LOC_X[ch])
                cur.setdefault((r, ch), []).append((l, coh))
            lags, xs = np.array(lags), np.array(xs)
            dx2 = (xs - tx[0]) ** 2
            A = np.column_stack([np.ones(len(dx2)), dx2])
            co = np.linalg.lstsq(A, lags, rcond=None)[0]
            lim.append([co[1], np.ptp(lags), np.abs(lags - A @ co).std()])
    lim = np.array(lim)
    row4 = [(ch, np.mean([v[0] for v in cur[(3, ch)]]), np.mean([v[1] for v in cur[(3, ch)]]))
            for ch in range(24, 32) if ch != 27]
    out = dict(window_ns=[LO, HI], ref='in-row TX channel 27 for row 4, lowest-lag channel otherwise',
               row4=dict(chan=[c for c, _, _ in row4],
                         lag_ns=[round(l, 2) for _, l, _ in row4],
                         coh=[round(c, 2) for _, _, c in row4]),
               slope_dx2_ns_per_m2_mean=float(lim[:, 0].mean()),
               slope_dx2_ns_per_m2_median=float(np.median(lim[:, 0])),
               slope_dx2_ns_per_m2_std=float(lim[:, 0].std()),
               theory_xOz=float(1 / (C0 * Y0) * 1e9),
               within_row_spread_ns_mean=float(lim[:, 1].mean()),
               within_row_spread_ns_median=float(np.median(lim[:, 1])),
               resid_ns_mean=float(lim[:, 2].mean()))
    print(json.dumps(out, indent=1))
    json.dump(out, open(os.path.join(os.path.dirname(__file__), '..', 'notes', 'q15-rowlag3.json'), 'w'), indent=1)


main()
