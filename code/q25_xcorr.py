"""Per-channel ECHO-path delay residual from the 20 known-distance groups, estimated by
frequency-domain cross-correlation against a reference channel inside the echo window,
then used as a tau correction in the plane-migration operator.

Question answered: does the 127-270 cm peak width come from per-channel delay residual?
"""
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
import att3_pipe as ap, geo_att3 as G
from gload import load_group, groups

C0, FS = 3e8, 4e9
bA = np.sqrt((G.LOC_X - G.LOC_X[G.TX_CH]) ** 2 + (G.LOC_Z - G.LOC_Z[G.TX_CH]) ** 2)
ZZ = 'scratch/q25_z20.npy'
GG = 'scratch/q25_z20_groups.json'
UP = 32          # FFT oversampling of the correlation
ZP = 1024


def cache():
    if os.path.exists(ZZ) and os.path.exists(GG):
        return np.load(ZZ), json.load(open(GG))
    Z, gs, ds = [], [], []
    for g, _ in groups('附件2-测距数据/墙体数据'):
        X, _ = load_group('附件2-测距数据/墙体数据', g)
        Z.append(ap.profiles(X)); gs.append(g)
        ds.append(float(g.split('-')[-1].replace('cm', '')) / 100)
        print('cached', g, flush=True)
    Z = np.stack(Z)
    np.save(ZZ, Z); json.dump(dict(groups=gs, d=ds), open(GG, 'w'))
    return Z, dict(groups=gs, d=ds)


def dpeak(z):
    return np.argmax(np.abs(z[:, :20]), axis=1)


def norm(z):
    pk = z[np.arange(64), dpeak(z)]; pk = np.where(np.abs(pk) > 0, pk, 1)
    return z / pk[:, None]


def xdelay(a, b, nfft=ZP):
    """Delay of a relative to b (in samples, +ve = a is LATER), from the peak of |xcorr|
    with FFT oversampling.  a,b: equal-length complex windows."""
    n = len(a)
    w = np.hanning(n)
    A = np.fft.fft(a * w, nfft); B = np.fft.fft(b * w, nfft)
    r = np.fft.ifft(A * np.conj(B))
    r = np.concatenate([r[-nfft // 2:], r[:nfft // 2]])       # lags -nfft/2..nfft/2-1
    m = np.abs(r)
    i = int(np.argmax(m))
    # parabolic refinement on the oversampled grid
    if 0 < i < len(m) - 1:
        y0, y1, y2 = m[i - 1], m[i], m[i + 1]
        den = (y0 - 2 * y1 + y2)
        off = 0.5 * (y0 - y2) / den if den != 0 else 0.0
    else:
        off = 0.0
    lag = (i + off - nfft // 2) / (nfft / n)      # in input samples
    return lag * (nfft / nfft), m[i] / max(1e-12, np.sqrt((np.abs(A) ** 2).sum() * (np.abs(B) ** 2).sum())) * nfft


def est(Z, ds, half=12, ref=24):
    """delta[k]: echo delay of ch k relative to ref, for each group. (ng,64)"""
    ng = Z.shape[0]
    D = np.full((ng, 64), np.nan); R = np.zeros((ng, 64))
    for i in range(ng):
        z = norm(Z[i])
        L = np.sqrt(bA ** 2 + 4 * ds[i] ** 2) / C0 * FS
        for k in range(64):
            if not G.KEEP[k]:
                continue
            if k == ref:
                D[i, k] = 0.0; continue
            la, lb = int(round(L[k])), int(round(L[ref]))
            a = z[k, la - half:la + half]
            b = z[ref, lb - half:lb + half]
            if len(a) != len(b) or len(a) < 8:
                continue
            d, q = xdelay(a, b)
            D[i, k] = d; R[i, k] = q
    return D, R


def prof_corr(z, ys, delta=None):
    out = np.zeros(len(ys))
    q = z if delta is None else None
    for i, y in enumerate(ys):
        tau = np.sqrt(bA ** 2 + 4 * y ** 2) / C0
        if delta is not None:
            tau = tau + delta / FS        # delta in samples
        idx = tau * FS
        i0 = np.floor(idx).astype(int) % 4000; fr = idx - np.floor(idx)
        v = z[np.arange(64), i0] * (1 - fr) + z[np.arange(64), (i0 + 1) % 4000] * fr
        out[i] = np.abs(v[G.KEEP]).sum()
    return out


def width(y, r, y0, frac=0.5):
    i = int(np.argmin(np.abs(y - y0))); h = r[i] * frac
    L = i
    while L > 0 and r[L] > h:
        L -= 1
    R = i
    while R < len(r) - 1 and r[R] > h:
        R += 1
    return float(y[R] - y[L])


def main():
    Z, meta = cache()
    ds = np.array(meta['d']); gs = meta['groups']
    Z = np.stack([norm(z) for z in Z])
    half = 12
    D, R = est(Z, ds, half=half)
    kk = G.KEEP
    med = np.nanmedian(D[:, kk], axis=0)
    std = np.nanstd(D[:, kk], axis=0)
    out = dict(
        common_samples=round(float(np.median(med)), 2),
        common_ns=round(float(np.median(med) / FS * 1e9), 3),
        spread_rms_samples=round(float(np.std(med)), 2),
        spread_rms_ns=round(float(np.std(med) / FS * 1e9), 3),
        spread_mad_ns=round(float(np.median(np.abs(med - np.median(med))) * 1.4826 / FS * 1e9), 3),
        repro_median_std_samples=round(float(np.median(std)), 2),
        repro_median_std_ns=round(float(np.median(std) / FS * 1e9), 3),
        coh_median=round(float(np.median(R[:, kk][R[:, kk] > 0])), 3),
        per_channel_samples=[round(float(v), 2) for v in np.where(np.isnan(med), 0, med)],
    )
    print(json.dumps({k: v for k, v in out.items() if not isinstance(v, list)}, indent=1), flush=True)
    print('median delay residual per channel (samples):', out['per_channel_samples'], flush=True)

    # ---- does the correction sharpen the plane profile?
    yy = {}
    for tag, dl in (('raw', None), ('corr', np.nan_to_num(med))):
        w, e, rms = [], [], []
        for i, d in enumerate(ds):
            ys = np.arange(max(0.20, d - 0.60), d + 0.45, 0.005)
            p = prof_corr(Z[i], ys, None if dl is None else dl)
            p = p / p.max()
            j = int(np.argmin(np.abs(ys - d)))
            w.append(width(ys, p, ys[j]))
            e.append((ys[j] - d) * 100)
            rms.append(e[-1])
        yy[tag] = dict(w_cm_median=round(float(np.median(w)) * 100, 1),
                       w_cm=[round(v * 100) for v in w],
                       err_cm_mean=round(float(np.mean(e)), 2),
                       rmse_cm=round(float(np.sqrt(np.mean(np.square(e)))), 2),
                       err_cm=[round(v, 1) for v in e])
        print(tag, {k: v for k, v in yy[tag].items() if k != 'w_cm'}, flush=True)
        print('  widths:', yy[tag]['w_cm'], flush=True)
    out['width_test'] = yy
    np.save('scratch/q25_xcorr_delta.npy', np.nan_to_num(med))
    np.save('scratch/q25_xcorr_D.npy', D)
    json.dump(out, open('notes/q25-xcorr.json', 'w'), indent=1)
    print('groups order:', gs, flush=True)


main()
