"""Significance of the wall-scene profile: split-half noise, prominence, width."""
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
import att3_pipe as ap, geo_att3 as G
from gload3 import tags
from gload import load_group, groups
from q1suppress import normalised, empty_baseline

C0, FS = 3e8, 4e9
dxA = G.LOC_X - G.LOC_X[G.TX_CH]; dzA = G.LOC_Z - G.LOC_Z[G.TX_CH]
NG = 10
CACHE = 'scratch/q25_z33.npy'


def plane_profile(q, ys):
    out = np.zeros(len(ys))
    for k, y in enumerate(ys):
        tau = np.sqrt(dxA ** 2 + dzA ** 2 + (2 * y) ** 2) / C0
        idx = tau * FS; i0 = np.floor(idx).astype(int) % 4000; fr = idx - np.floor(idx)
        v = q[np.arange(64), i0] * (1 - fr) + q[np.arange(64), (i0 + 1) % 4000] * fr
        out[k] = np.abs(v[G.KEEP]).sum()
    return out


def dpeak(z):
    return np.argmax(np.abs(z[:, :20]), axis=1)


def norm_gate(z, base=None, gate=True):
    pk = z[np.arange(64), dpeak(z)]; pk = np.where(np.abs(pk) > 0, pk, 1)
    q = z / pk[:, None]
    if base is not None:
        q = q - base
    if gate:
        q = q.copy(); q[:, :NG] = 0
    return q


def load_z():
    if os.path.exists(CACHE):
        return np.load(CACHE)
    Z = []
    for t in tags('wall'):
        z = ap.load_shot_z('wall', t)
        if z is not None:
            Z.append(z)
    Z = np.stack(Z)
    np.save(CACHE, Z)
    return Z


def peaks(y, r, minsep=0.04):
    idx = [i for i in range(2, len(r) - 2) if r[i] >= r[i-1] and r[i] >= r[i+1]]
    out = sorted([[float(y[i]), float(r[i])] for i in idx], key=lambda q: -q[1])
    keep = []
    for q in out:
        if all(abs(q[0] - p[0]) > minsep for p in keep):
            keep.append(q)
    return sorted(keep)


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
    ys = np.arange(0.30, 3.001, 0.01)
    base = empty_baseline()
    Z = load_z()
    print('shots', Z.shape, flush=True)
    P = np.stack([plane_profile(norm_gate(z, base, True), ys) for z in Z])   # (33, ny)
    P = P / P.max(axis=1, keepdims=True)      # per-shot normalisation
    mean = P.mean(axis=0)
    odd, even = P[0::2].mean(axis=0), P[1::2].mean(axis=0)
    sig = (odd - even) / 2.0 * np.sqrt(len(P))       # noise of the 33-shot mean
    r = mean / mean.max()
    out = {'noise_median_rel': round(float(np.median(np.abs(sig)) / mean.max()), 4)}
    print('noise sigma rel to max:', out['noise_median_rel'], flush=True)
    keep = []
    for q in peaks(ys, mean, 0.05):
        y0, a = q
        loc = np.median(r[(ys > y0 - .25) & (ys < y0 + .25)])
        j = int(np.argmin(np.abs(ys - y0)))
        snr = (mean[j] - np.interp(y0, ys, np.median(np.stack([mean]).repeat(1, 0), 0))) / max(1e-12, np.median(np.abs(sig)))
        keep.append(dict(y=round(y0, 2), rel=round(a, 3), w_cm=round(width(ys, mean, y0) * 100),
                         prom_db=round(float(20 * np.log10(a / max(loc, 1e-9))), 1),
                         snr=round(float(snr), 1)))
    out['peaks_33'] = keep
    for k in keep:
        print(k, flush=True)
    # fine profile every 5 cm in 1.2-2.6
    m = (ys >= 1.2) & (ys <= 2.6)
    idx = np.nonzero(m)[0][::5]
    out['fine_12_26'] = [[round(float(ys[i]), 2), round(float(r[i]), 3)] for i in idx]
    print('fine', json.dumps(out['fine_12_26']), flush=True)
    json.dump(out, open('notes/q25-att3-significance.json', 'w'), indent=1)


main()
