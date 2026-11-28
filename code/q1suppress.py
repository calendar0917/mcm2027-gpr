"""Q1.2 direct-wave suppression and Q1.3 depth estimate.

Baseline route: the empty-field acquisitions provide the scene-free response of
every channel (direct wave + fixed room echoes).  Two records are normalised per
channel by their direct-wave peak (complex), which removes gain/phase drift
between sessions, and subtracted.  The residual keeps the target echo.
"""
import numpy as np
import os, glob
from gload import load_group, groups, ROOT
from ranging import compressed, depth_profile, peak

C0 = 2.998e8


def direct_peak(p, win=(-1.5e-9, 2.0e-9), fs=4e9):
    """Complex peak of the direct wave in each channel's compressed profile."""
    n = p.shape[1]
    t = np.arange(n) / fs
    m = (t >= win[0]) & (t <= win[1])
    mi = np.nonzero(m)[0]
    idx = np.argmax(np.abs(p[:, m]), axis=1)
    return p[np.arange(p.shape[0]), mi[idx]]


def normalised(X):
    p, _ = compressed(X)
    d = direct_peak(p)
    d = np.where(np.abs(d) > 0, d, 1)
    return p / d[:, None]


def empty_baseline(top='附件2-测距数据/空场数据', nch=64):
    ps = []
    for g, _ in groups(top):
        X, _ = load_group(top, g)
        ps.append(normalised(X))
    return np.median(np.stack(ps), axis=0)


def residual_depth(X, base, ys=None):
    if ys is None:
        ys = np.arange(0.15, 1.40, 0.005)
    r = normalised(X) - base
    s = depth_profile(r, ys, coherent=False)
    return ys, s, r
