"""Q2.2 / Q3.1 profiles + scene differential, in ABSOLUTE units (direct wave = 1)."""
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
import att3_pipe as ap, geo_att3 as G
from gload import load_group, groups

C0, FS = 3e8, 4e9
bA = np.sqrt((G.LOC_X - G.LOC_X[G.TX_CH]) ** 2 + (G.LOC_Z - G.LOC_Z[G.TX_CH]) ** 2)
EH = 'scratch/q25_z10_empty.npy'


def dpeak(z):
    return np.argmax(np.abs(z[:, :20]), axis=1)


def norm(z):
    pk = z[np.arange(64), dpeak(z)]; pk = np.where(np.abs(pk) > 0, pk, 1)
    return z / pk[:, None]


def prof(z, ys):
    q = norm(z)
    out = np.zeros(len(ys))
    for i, y in enumerate(ys):
        tau = np.sqrt(bA ** 2 + 4 * y ** 2) / C0
        idx = tau * FS
        i0 = np.floor(idx).astype(int) % 4000; fr = idx - np.floor(idx)
        v = q[np.arange(64), i0] * (1 - fr) + q[np.arange(64), (i0 + 1) % 4000] * fr
        out[i] = np.abs(v[G.KEEP]).sum()
    return out


def loadE():
    if os.path.exists(EH):
        return np.load(EH)
    Z = []
    for g, _ in groups('附件2-测距数据/空场数据'):
        Z.append(ap.profiles(load_group('附件2-测距数据/空场数据', g)[0]))
        print('empty cached', g, flush=True)
    Z = np.stack(Z); np.save(EH, Z)
    return Z


def peaks(y, r, minsep=0.05, n=8):
    idx = [i for i in range(2, len(r) - 2) if r[i] >= r[i-1] and r[i] >= r[i+1]]
    out = sorted([[float(y[i]), float(r[i])] for i in idx], key=lambda q: -q[1])
    keep = []
    for q in out:
        if all(abs(q[0] - p[0]) > minsep for p in keep):
            keep.append(q)
        if len(keep) == n:
            break
    return sorted(keep)


def prom(y, r, y0, w=0.30):
    i = int(np.argmin(np.abs(y - y0)))
    m = (np.abs(y - y0) > w) & (np.abs(y - y0) < 3 * w)
    fl = np.median(r[m]) if m.any() else r.min()
    return float(20 * np.log10(max(r[i], 1e-12) / max(fl, 1e-12)))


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
    W = np.load('scratch/q25_z33.npy')
    M = np.load('scratch/q25_z27_metal.npy')
    E = loadE()
    ys = np.arange(0.25, 2.501, 0.01)
    out = {}
    P = {}
    for tag, Z in (('wall', W), ('metal', M), ('empty', E)):
        A = np.stack([prof(z, ys) for z in Z])            # absolute, direct wave = 1
        P[tag] = A
        m = A.mean(axis=0)
        s = m / m.max()
        out[tag] = dict(
            abs_peaks=[dict(y=round(a, 2), val=round(b, 4), prom_db=round(prom(ys, m, a), 1),
                            w_cm=round(width(ys, m, a) * 100)) for a, b in peaks(ys, m)],
            prof=[round(float(v), 4) for v in m])
        print(f'--- {tag} (absolute, direct=1), max {m.max():.3f} at {ys[int(np.argmax(m))]:.2f}', flush=True)
        for q in out[tag]['abs_peaks']:
            print('   ', q, flush=True)
    d = P['wall'].mean(axis=0) - P['metal'].mean(axis=0)
    out['diff_wall_metal'] = [[round(float(ys[i]), 2), round(float(d[i]), 4)] for i in range(0, len(ys), 2)]
    j = int(np.argmax(d))
    out['diff_max'] = dict(y=round(float(ys[j]), 2), val=round(float(d[j]), 4))
    idx = [i for i in range(2, len(d) - 2) if d[i] >= d[i-1] and d[i] >= d[i+1]]
    out['diff_peaks'] = sorted([[round(float(ys[i]), 2), round(float(d[i]), 4),
                                 round(width(ys, np.maximum(d, 0), ys[i]) * 100)] for i in idx],
                               key=lambda q: -q[1])[:6]
    print('\nDifferential wall-metal (absolute units):', flush=True)
    for i in range(0, len(ys), 5):
        print(f'  {ys[i]:.2f} {d[i]:+.4f}', flush=True)
    print('  diff max', out['diff_max'], 'peaks', out['diff_peaks'], flush=True)
    np.savez('scratch/q25_profs.npz', ys=ys, wall=P['wall'], metal=P['metal'], empty=P['empty'])
    json.dump(out, open('notes/q25-scene.json', 'w'), indent=1)


main()
