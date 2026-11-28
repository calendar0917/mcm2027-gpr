"""Wall strike: per-column peak depth from the xOy sections, linear ridge fit for the
1.27 m main face and the 0.63 m secondary face, plus a per-shot independent regression."""
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
import att3_pipe as ap, geo_att3 as G
from gload3 import tags

XS = np.arange(-20, 141, 1)      # cm
YS = np.arange(20, 251, 1)       # cm


def ridge(img, lo, hi):
    """peak depth (cm) per column inside [lo,hi] cm."""
    m = (YS >= lo) & (YS <= hi)
    sub = img[m]
    idx = np.argmax(sub, axis=0)
    return YS[m][idx], sub.max(axis=0)


def fit(x, y, w=None):
    A = np.vstack([x, np.ones_like(x)]).T
    if w is not None:
        A2, y2 = A * w[:, None], y * w
    else:
        A2, y2 = A, y
    co = np.linalg.lstsq(A2, y2, rcond=None)[0]
    r = y - A @ co
    return float(co[0]), float(co[1]), float(r.std())


def main():
    out = {}
    for row, f in ((4, 'scratch/q22_row4.npy'), (3, 'scratch/q22_row3.npy')):
        img = np.abs(np.load(f))
        img = img / img.max()
        for name, lo, hi in (('face_A_1p27', 110, 145), ('face_S_0p63', 50, 75)):
            yy, aa = ridge(img, lo, hi)
            good = aa > 0.5 * aa.max()
            s, b, sd = fit(XS[good], yy[good])
            out[f"row{row}_{name}"] = dict(
                slope=round(s, 5), intercept_cm=round(b, 2), resid_cm=round(sd, 2),
                strike_deg=round(float(np.degrees(np.arctan(s))), 2),
                n_cols=int(good.sum()),
                depth_at_x0_cm=round(b, 2),
                depth_range_cm=[round(float(yy.min()), 1), round(float(yy.max()), 1)])
    print(json.dumps(out, indent=1))
    json.dump(out, open(os.path.join(os.path.dirname(__file__), '..', 'notes', 'q22-ridge.json'), 'w'), indent=1)


main()
