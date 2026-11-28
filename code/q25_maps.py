"""2-D xOy sections for the wall (33 shots) and metal (27 shots) scenes, ridge fits,
and the metal moving-target test."""
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
import envmig as em, geo_att3 as G

OFF = em.OFFSET
xs = np.arange(-0.20, 1.401, 0.01)
ys = np.arange(0.20, 2.601, 0.01)


def ridge(ys_, img, lo, hi):
    """per-column peak y in [lo,hi] and amplitude."""
    m = (ys_ >= lo) & (ys_ <= hi)
    sub = img[m]
    return ys_[m][np.argmax(sub, axis=0)], sub.max(axis=0)


def fit(x, y, a=None, w=None):
    if w is None:
        w = np.ones_like(x)
    W = w / w.sum()
    mx = (W * x).sum(); my = (W * y).sum()
    sxy = (W * (x - mx) * (y - my)).sum(); sxx = (W * (x - mx) ** 2).sum()
    k = sxy / sxx if sxx > 0 else 0.0
    b = my - k * mx
    return float(k), float(b), float(np.degrees(np.arctan(k)))


def main():
    out = {}
    for scene, nsh in (('wall', 33), ('metal', 27)):
        Z = np.load('scratch/q25_z33.npy' if scene == 'wall' else 'scratch/q25_z27_metal.npy')
        img = em.section(Z, xs, ys, row=4, nshot=nsh, scene=scene)
        np.savez(f'scratch/q25_map_{scene}.npz', xs=xs, ys=ys, img=img)
        print(scene, 'img', img.shape, 'max', img.max(), 'at', np.unravel_index(img.argmax(), img.shape), flush=True)
        d = {}
        # two candidate bands: near field and the room/back-wall band
        for tag, lo, hi in (('near', 0.25, 0.60), ('mid', 0.60, 1.10), ('far', 1.05, 1.60), ('far2', 1.60, 2.40)):
            yy, aa = ridge(ys, img, lo, hi)
            k, b, ang = fit(xs, yy, w=aa)
            d[tag] = dict(y_med=round(float(np.median(yy)), 3), y_std=round(float(np.std(yy)), 3),
                          slope=round(k, 3), icept=round(b, 3), ang_deg=round(ang, 2),
                          amp_med=round(float(np.median(aa)), 3))
            print(' ', tag, d[tag], flush=True)
        out[scene] = d
        # global peak per column
        yy, aa = ridge(ys, img, 0.25, 2.40)
        k, b, ang = fit(xs, yy, w=aa)
        out[scene]['global'] = dict(slope=round(k, 3), icept=round(b, 3), ang_deg=round(ang, 2),
                                    y_med=round(float(np.median(yy)), 3))
        print('  global', out[scene]['global'], flush=True)
    json.dump(out, open('notes/q25-maps.json', 'w'), indent=1)


main()
