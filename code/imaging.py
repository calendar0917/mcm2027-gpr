"""Point-target backprojection imaging (Q2/Q3 core).

I(x, y, z) = sum_i w_i * env_i( tau_i(x,y,z) )
    tau_i = ( |T - p| + |P_i - p| ) / c
env_i is the envelope of the pulse-compressed trace of channel i.
Coordinates in metres: x right, y depth from the array plane, z height.
"""
import numpy as np
from gload import FS, NPS
from geometry import antenna_positions, tx_position

C0 = 2.998e8


def envelope(X, nps=NPS):
    from scipy.signal import hilbert
    s = __import__('gload', fromlist=['ref_lfm']).ref_lfm(nps)
    x = X.reshape(X.shape[0], -1, nps).mean(axis=1)
    nfft = 2 * nps
    S = np.fft.rfft(s, nfft)
    Xf = np.fft.rfft(x, nfft, axis=-1)
    p = np.fft.irfft(Xf * np.conj(S)[None, :], nfft, axis=-1)
    e = np.abs(p)
    # delay axis: t = (k - nps)/fs, valid 0..nps
    return e


def backproject(env, xs, ys, z=0.5, keep=None, weights=None):
    """env: (nch, 2*nps) envelope with delay axis t=(k-nps)/fs.
    Returns image (len(ys), len(xs))."""
    P2 = antenna_positions(); T2 = tx_position()
    P = np.column_stack([P2[:, 0], np.zeros(64), P2[:, 1]])   # (x, y=0, z)
    T = np.array([T2[0], 0.0, T2[1]])
    nfft = env.shape[1]; nps = nfft // 2
    if keep is None:
        keep = np.ones(64, bool); keep[3 * 8 + 3] = False
    if weights is None:
        weights = np.ones(64)
    img = np.zeros((len(ys), len(xs)))
    kk = np.arange(env.shape[0])
    for iy, yv in enumerate(ys):
        for ix, xv in enumerate(xs):
            t = np.array([xv, yv, z])
            tau = (np.linalg.norm(T - t) + np.linalg.norm(P - t[None, :], axis=1)) / C0
            idx = tau * FS + nps
            i0 = np.floor(idx).astype(int)
            fr = idx - i0
            ok = (i0 >= 0) & (i0 + 1 < nfft)
            v = np.zeros(64)
            a = np.clip(i0, 0, nfft - 2)
            v[ok] = env[kk[ok], a[ok]] * (1 - fr[ok]) + env[kk[ok], a[ok] + 1] * fr[ok]
            img[iy, ix] = np.sum(v[keep] * weights[keep])
    return img
