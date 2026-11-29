"""Reviewer action 2: orthogonal projections, target-specific candidates, localisation
widths, target/background contrast, and an explicit detection threshold from the SAME
scaling in the control scene."""
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
from scipy import ndimage

OFF = 0.114
out = {}


def contrast(V, xs, ys, zs, center, half):
    """peak in a box vs the surrounding background at the same depth band."""
    cx, cy, cz = center; hx, hy, hz = half
    ix = np.abs(xs - cx) <= hx; iy = np.abs(ys - cy) <= hy; iz = np.abs(zs - cz) <= hz
    sub = V[np.ix_(iz, iy, ix)]
    if sub.size == 0:
        return None
    pk = float(sub.max())
    # background: same z, same depth band, x outside the box
    outer = np.abs(xs - cx) > hx * 2
    bg = V[np.ix_(iz, iy, outer)]
    med = float(np.median(bg)) if bg.size else float(np.median(V))
    return pk, med, 20 * np.log10(pk / max(med, 1e-12))


for scene in ('wall', 'metal'):
    d = np.load(f'scratch/q25_vol_{scene}.npz')
    xs, ys, zs, V = d['xs'], d['ys'], d['zs'], d['V']
    # normalise volume by its own global maximum so both scenes share ONE amplitude scale
    Vn = V / V.max()
    db = 20 * np.log10(np.maximum(Vn, 1e-6))
    out[scene] = dict(max_rel=1.0, xs=[float(xs[0]), float(xs[-1])],
                      ys=[float(ys[0]), float(ys[-1])], zs=[float(zs[0]), float(zs[-1])])
    # three orthogonal projections (max over the third axis)
    np.save(f'scratch/r8_{scene}_xy.npy', db.max(axis=0))
    np.save(f'scratch/r8_{scene}_xz.npy', db.max(axis=1))
    np.save(f'scratch/r8_{scene}_yz.npy', db.max(axis=2))
    # strongest local maximum after excluding the direct-wave band y<0.25
    sub = Vn[:, ys >= 0.25, :]
    iy0 = np.nonzero(ys >= 0.25)[0][0]
    lab, n = ndimage.label(sub > np.percentile(sub, 99))
    best = None
    for k in range(1, n + 1):
        m = lab == k
        if m.sum() < 2:
            continue
        a, b, c = np.nonzero(m)
        val = sub[a, b, c].max()
        if best is None or val > best[0]:
            best = (val, zs[a].mean(), ys[iy0 + b].mean(), xs[c].mean(), m.sum())
    out[scene]['peak'] = None if best is None else dict(rel=round(float(best[0]), 4),
        x_m=round(float(best[3]), 3), y_apparent_m=round(float(best[2]), 3),
        y_corrected_m=round(float(best[2] + OFF), 3), z_m=round(float(best[1]), 3),
        nvox=int(best[4]))
    # detection criterion: a candidate must exceed the control-scene 99.9th percentile
    out[scene]['p999_db'] = round(float(np.percentile(db, 99.9)), 2)
    out[scene]['p99_db'] = round(float(np.percentile(db, 99)), 2)
    # widths of the mammal on the far band (in the metal scene)
    for tag, lo, hi in (('near', 0.25, 0.70), ('far', 1.60, 2.10)):
        m = (ys >= lo) & (ys <= hi)
        sub2 = Vn[:, m, :].max(axis=(0, 1))
        pk = np.argmax(sub2)
        half = sub2[pk] / 2
        L = pk
        while L > 0 and sub2[L] > half: L -= 1
        R = pk
        while R < len(sub2) - 1 and sub2[R] > half: R += 1
        out[scene][tag] = dict(peak_x=round(float(xs[pk]), 3),
                               width_x_cm=round(float((xs[R] - xs[L]) * 100), 1),
                               rel=round(float(sub2[pk]), 4))
    # candidate boxes for metal targets (two separate objects if distinguishable)
    out[scene]['boxes'] = []
    for x0 in (0.40, 0.70, 1.00, 1.25):
        r = contrast(Vn, xs, ys, zs, (x0, 1.80, 0.50), (0.08, 0.15, 0.10))
        if r:
            out[scene]['boxes'].append(dict(x=round(x0, 2), rel=round(r[0], 4),
                                             bg=round(r[1], 6), contrast_db=round(r[2], 2)))

# threshold from the WALL scene as a "no target" control for the metal scene
ctl = np.percentile(20*np.log10(np.maximum(np.load('scratch/q25_vol_wall.npz')['V'] /
    np.load('scratch/q25_vol_wall.npz')['V'].max(),1e-6)),99.9)
out['detection_threshold_db'] = round(float(ctl), 2)
json.dump(out, open('notes/r8-3d.json','w'), indent=1)
for s in ('wall','metal'):
    print(s, 'peak', out[s]['peak'], 'p999', out[s]['p999_db'], 'near/far', out[s]['near'], out[s]['far'])
    print('  boxes', out[s]['boxes'][:2])
print('threshold db', out['detection_threshold_db'])
