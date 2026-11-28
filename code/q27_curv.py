"""Wavefront-curvature test (referee suggestion (a)).

For a plane at depth Y the bistatic delay is tau_i = sqrt(b_i^2 + 4Y^2)/c, so
  d tau / d b^2 = 1/(4 c Y).
Estimating the residual delay of each channel relative to a reference channel and regressing
it on b_i^2 therefore measures Y directly, independently of any migration: a real plane must
show curvature 1/(4cY); an instrument structure at a fixed lag shows zero curvature.
"""
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
import geo_att3 as G

C0, FS = 3e8, 4e9
bA = np.sqrt((G.LOC_X - G.LOC_X[G.TX_CH]) ** 2 + (G.LOC_Z - G.LOC_Z[G.TX_CH]) ** 2)
REF = 24
BANDS = {'A': (0.36, 0.51), 'B': (1.15, 1.35), 'ctrl': (0.28, 0.32)}
NFFT = 1024


def xdelay(a, b, nfft=NFFT):
    n = len(a)
    w = np.hanning(n)
    A = np.fft.fft((a - a.mean()) * w, nfft)
    B = np.fft.fft((b - b.mean()) * w, nfft)
    r = np.fft.ifft(A * np.conj(B))
    r = np.concatenate([r[-nfft // 2:], r[:nfft // 2]])
    m = np.abs(r)
    i = int(np.argmax(m))
    off = 0.0
    if 0 < i < len(m) - 1:
        y0, y1, y2 = m[i - 1], m[i], m[i + 1]
        den = (y0 - 2 * y1 + y2)
        off = 0.5 * (y0 - y2) / den if den else 0.0
    return (i + off - nfft // 2) / (nfft / n), m[i]


def main():
    Z = np.load('scratch/q25_z33.npy')
    N = Z.shape[0]
    pk = np.abs(Z[np.arange(N)[:, None], np.arange(64)[None, :],
                  np.argmax(np.abs(Z[:, :, :20]), axis=2)])
    Z = Z / np.where(pk > 0, pk, 1)[:, :, None]
    out = {}
    for tag, (lo, hi) in BANDS.items():
        y0 = 0.5 * (lo + hi)
        # COMMON lag window for every channel: no plane model in the picker, so the fitted
        # slope is the curvature itself and the "fixed lag" null is slope = 0.
        L = np.full(64, 2 * y0 / C0 * FS)
        half = 9
        D = np.full((N, 64), np.nan)
        Q = np.zeros((N, 64))
        for j in range(N):
            for k in range(64):
                if not G.KEEP[k] or k == REF:
                    continue
                la, lb = int(round(L[k])), int(round(L[REF]))
                a = Z[j, k, la - half:la + half]
                b = Z[j, REF, lb - half:lb + half]
                if len(a) < 8 or len(b) < 8:
                    continue
                d, q = xdelay(a, b)
                D[j, k] = d; Q[j, k] = q
        med = np.nanmedian(D, axis=0)
        kk = np.where(G.KEEP)[0]
        kk = kk[kk != REF]
        x = bA[kk] ** 2
        y = med[kk]
        ok = np.isfinite(y)
        x, y = x[ok], y[ok]
        w = np.nanmedian(Q[:, kk], axis=0)[ok]
        w = np.where(w > 0, w, np.median(w[w > 0]))
        W = w / w.sum()
        mx, my = (W * x).sum(), (W * y).sum()
        s = (W * (x - mx) * (y - my)).sum() / (W * (x - mx) ** 2).sum()
        yp = my + s * (x - mx)
        rms = float(np.sqrt((W * (y - yp) ** 2).sum()) / FS * 1e9)
        Y0 = y0
        Yfit = 1.0 / (1.0 / Y0 + 4 * C0 * s / FS) if (1.0 / Y0 + 4 * C0 * s / FS) != 0 else np.inf
        # scatter of s from bootstrap over channels
        bs = []
        rng = np.random.default_rng(3)
        for _ in range(300):
            i = rng.integers(0, len(x), len(x))
            xx, yy, ww = x[i], y[i], w[i]
            if xx.std() < 1e-9:
                continue
            WW = ww / ww.sum()
            mxx, myy = (WW * xx).sum(), (WW * yy).sum()
            bs.append((WW * (xx - mxx) * (yy - myy)).sum() / (WW * (xx - mxx) ** 2).sum())
        bs = np.array(bs)
        out[tag] = dict(band=[lo, hi], y_nominal=round(y0, 3),
                        slope_samples_per_m2=round(float(s), 3),
                        slope_ns_per_m2=round(float(s / FS * 1e9), 3),
                        slope_sd_ns_per_m2=round(float(bs.std() / FS * 1e9), 3),
                        residual_ns=round(rms, 3),
                        Y_from_curvature=round(float(Yfit), 3),
                        curvature_expected_1perm2_ns=round(float(1 / (4 * C0 * y0) * 1e9), 3),
                        zero_curvature_slope_ns=round(float(-1 / (4 * C0 * y0) * 1e9), 3),
                        plane_slope_at_y0=round(float(1 / (4 * C0 * y0) * 1e9), 3),
                        plane_slope_at_0p47=round(float(1 / (4 * C0 * 0.47) * 1e9), 3),
                        plane_slope_at_1p38=round(float(1 / (4 * C0 * 1.38) * 1e9), 3))
        print(tag, json.dumps(out[tag]), flush=True)
    json.dump(out, open('notes/q27-curv.json', 'w'), indent=1)


main()
