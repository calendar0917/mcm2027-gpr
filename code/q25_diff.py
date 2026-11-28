"""Scene differential in the channel-lag domain: what does the wall ADD, given that the
metal scene shares the same room, array and session?

Also the empty-field baseline, matched by lag (the 10 empty groups are just repeats).
"""
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
import att3_pipe as ap, geo_att3 as G
from gload3 import tags, load_shot
from gload import load_group, groups

MH = 'scratch/q25_z27_metal.npy'
C0, FS = 3e8, 4e9


def dpeak(z):
    return np.argmax(np.abs(z[:, :20]), axis=1)


def norm(z):
    pk = z[np.arange(64), dpeak(z)]; pk = np.where(np.abs(pk) > 0, pk, 1)
    return z / pk[:, None]


def metal_cache():
    if os.path.exists(MH):
        return np.load(MH)
    Z = []
    for t in tags('metal'):
        z = load_shot('metal', t)
        if z is not None:
            Z.append(ap.profiles(z))
    Z = np.stack(Z)
    np.save(MH, Z)
    return Z


def mean_lag(Z, ngate=4):
    """mean |z| over kept channels and shots, in dB re the direct peak (0 dB)."""
    Z = np.stack([norm(z) for z in Z])
    A = np.abs(Z[:, G.KEEP, :]).mean(axis=(0, 1))
    return 20 * np.log10(np.maximum(A, 1e-9))


W = np.load('scratch/q25_z33.npy')
M = metal_cache()
print('wall', W.shape, 'metal', M.shape, flush=True)
E = []
for g, _ in groups('附件2-测距数据/空场数据'):
    E.append(ap.profiles(load_group('附件2-测距数据/空场数据', g)[0]))
E = np.stack(E)
print('empty', E.shape, flush=True)
lw, lm, le = mean_lag(W), mean_lag(M), mean_lag(E)
np.save('scratch/q25_lagprof.npy', np.stack([lw, lm, le]))
print('lag  wall   metal  empty   wall-metal')
for n in range(0, 130, 2):
    print(f'{n:4d} {lw[n]:6.1f} {lm[n]:6.1f} {le[n]:6.1f} {lw[n]-lm[n]:+7.1f}')
json.dump(dict(wall=[round(float(v),2) for v in lw[:130]],
               metal=[round(float(v),2) for v in lm[:130]],
               empty=[round(float(v),2) for v in le[:130]]),
          open('notes/q25-diff.json','w'), indent=1)
