"""Fine look at the wall scene: profile in 0.25-1.20 m, plus the empty-field difference."""
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
import att3_pipe as ap, geo_att3 as G
from gload import load_group, groups
from q1suppress import normalised, empty_baseline

C0, FS = 3e8, 4e9
dxA = G.LOC_X - G.LOC_X[G.TX_CH]; dzA = G.LOC_Z - G.LOC_Z[G.TX_CH]
NG = 10


def plane_profile(q, ys):
    out = np.zeros(len(ys))
    for k, y in enumerate(ys):
        tau = np.sqrt(dxA ** 2 + dzA ** 2 + (2 * y) ** 2) / C0
        idx = tau * FS; i0 = np.floor(idx).astype(int) % 4000; fr = idx - np.floor(idx)
        v = q[np.arange(64), i0] * (1 - fr) + q[np.arange(64), (i0 + 1) % 4000] * fr
        out[k] = np.abs(v[G.KEEP]).sum()
    return out


Z = np.load('scratch/q25_z33.npy')
ys = np.arange(0.25, 1.201, 0.01)
P = np.stack([plane_profile(z, ys) for z in Z])
mean = P.mean(axis=0); r = mean / mean.max()
print('wall33 fine 0.25-1.20 (y:rel) every 2cm:')
print(' '.join(f'{ys[i]:.2f}:{r[i]:.2f}' for i in range(0, len(ys), 2)))
# empty field, 10 groups averaged
gs = [g for g, _ in groups('附件2-测距数据/空场数据')]
pe = []
for g in gs:
    z = ap.profiles(load_group('附件2-测距数据/空场数据', g)[0])
    pe.append(plane_profile(z, ys))
pe = np.mean(np.stack(pe), axis=0); re = pe / pe.max()
print('empty10 fine:')
print(' '.join(f'{ys[i]:.2f}:{re[i]:.2f}' for i in range(0, len(ys), 2)))
# also metal scene single shot profile for reference
from gload3 import load_shot
Xm = load_shot('metal', __import__('gload3').tags('metal')[0])
zm = ap.profiles(Xm)
rm = plane_profile(zm, ys); rm = rm / rm.max()
print('metal shot1 fine:')
print(' '.join(f'{ys[i]:.2f}:{rm[i]:.2f}' for i in range(0, len(ys), 2)))
json.dump(dict(ys=[round(float(y),2) for y in ys], wall=[[round(float(a),3) for a in r]],
               empty=[[round(float(a),3) for a in re]], metal=[[round(float(a),3) for a in rm]]),
          open('notes/q25-fine.json','w'))
