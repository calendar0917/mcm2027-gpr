"""Envelope migration on (a) the empty field (artifact control) and (b) the 33-shot wall
scene, single shot and coherent-across-shots envelope sum."""
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
import att3_pipe as ap, geo_att3 as G
from gload import load_group, groups
from gload3 import tags, load_shot

C0, FS = 3e8, 4e9
P = np.column_stack([G.LOC_X, G.LOC_Z])
T0 = np.array(G.tx_local())
DX, DZ = P[:, 0] - T0[0], P[:, 1] - T0[1]
OFFSET = 0.112


def env_profile(zs, ys):
    out = np.zeros(len(ys))
    for k, y in enumerate(ys):
        tau = np.sqrt(DX ** 2 + DZ ** 2 + (2 * y) ** 2) / C0
        idx = tau * FS
        i0 = np.floor(idx).astype(int) % 4000
        fr = idx - np.floor(idx)
        acc = 0.0
        for z in zs:
            v = z[np.arange(64), i0] * (1 - fr) + z[np.arange(64), (i0 + 1) % 4000] * fr
            acc = acc + np.abs(v[G.KEEP]).sum()
        out[k] = acc
    return out


def peaks(ys, a, thr=0.5, minsep=0.05):
    r = a / a.max()
    idx = [i for i in range(2, len(r) - 2) if r[i] > r[i - 1] and r[i] > r[i + 1] and r[i] > thr]
    out = sorted([[round(float(ys[i]), 3), round(float(r[i]), 3)] for i in idx], key=lambda q: -q[1])
    keep = []
    for q in out:
        if all(abs(q[0] - p[0]) > minsep for p in keep):
            keep.append(q)
    return sorted(keep)


def width(ys, r, y0):
    i = int(np.argmin(np.abs(ys - y0)))
    h = r[i] / 2
    L = i
    while L > 0 and r[L] > h:
        L -= 1
    R = i
    while R < len(r) - 1 and r[R] > h:
        R += 1
    return round(float(ys[R] - ys[L]), 3)


def main():
    ys = np.arange(0.10, 2.601, 0.01)
    res = {}
    # (a) empty control
    for g, t in groups('附件2-测距数据/空场数据')[:4]:
        X, _ = load_group('附件2-测距数据/空场数据', g)
        a = env_profile([ap.profiles(X)], ys)
        res['empty_' + g] = peaks(ys, a)[:5]
        print('EMPTY', g, res['empty_' + g], flush=True)
    # (b) wall scene
    T = tags('wall')
    per = []
    for i, t in enumerate(T):
        X = load_shot('wall', t)
        per.append(env_profile([ap.profiles(X)], ys))
        print('shot', i, 'peak %.2f' % ys[int(np.argmax(per[-1]))], flush=True)
    per = np.array(per)
    mean = per.mean(0)
    r = mean / mean.max()
    res['wall_single_shot'] = peaks(ys, per[0])
    res['wall_mean33'] = peaks(ys, mean)
    res['wall_mean33_widths'] = {f"{p[0]:.2f}": width(ys, r, p[0]) for p in res['wall_mean33'][:5]}
    res['offset_cm'] = OFFSET * 100
    res['corrected'] = [[round(p[0] + OFFSET, 3), p[1]] for p in res['wall_mean33'][:8]]
    res['dyn_range_dB'] = round(float(20 * np.log10(r.max() / np.median(r[ys > 0.9]))), 2)
    np.save('scratch/q24_env_mean33.npy', mean)
    np.save('scratch/q24_env_ys.npy', ys)
    print(json.dumps(res, indent=1))
    json.dump(res, open('notes/q24-env-wall.json', 'w'), indent=1)


main()
