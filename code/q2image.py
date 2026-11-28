"""Q2.2: 2D section (x-y) from one array row across all 33 shot positions.

Array frame (geometry.py, metres): antenna i at (X_i, Z_i), transmitter at (Xt, Zt).
Shot j puts the transmitter at x_j = -0.20 + 0.05*(j-1), y = 0, so antenna i of shot j
sits at (x_j + X_i - Xt, 0, Z_i).

I(x,y) = sum_j sum_i w_i * g(tau) * env_{j,i}( tau_{j,i}(x,y) )
tau = (|T_j - p| + |P_{j,i} - p|)/c,  p = (x, y, Z_row)
"""
import numpy as np
from gload import FS, NPS
from geometry import antenna_positions, tx_position

C0 = 2.998e8


def channel_table(row, nshots):
    """(nch, 3) antenna positions and (nch, 3) tx positions for the selected row."""
    P2 = antenna_positions(); T2 = tx_position()
    Xt, Zt = T2
    P = []; T = []
    for j in range(nshots):
        xj = -0.20 + 0.05 * j
        for k in range(16):
            i = 8 * row + k
            P.append((xj + P2[i, 0] - Xt, 0.0, P2[i, 1]))
            T.append((xj, 0.0, Zt))
    return np.array(P), np.array(T), P2[8 * row + 0, 1]


def sar_image(env, row, xs, ys, t0=2.0e-9, t1=16e-9, gain=0.0, w=None):
    """env: (nshots, 64, NPS). Returns I[y, x]."""
    nshots = env.shape[0]
    P, T, zr = channel_table(row, nshots)
    nch = len(P)
    img = np.zeros((len(ys), len(xs)))
    XX, YY = np.meshgrid(xs, ys)
    pts = np.stack([XX.ravel(), YY.ravel(), np.full(XX.size, zr)], axis=1)  # (Npix,3)
    for c in range(nch):
        j = c // 16
        i = 8 * row + (c % 16)
        d = (np.linalg.norm(pts - T[c][None, :], axis=1)
             + np.linalg.norm(pts - P[c][None, :], axis=1)) / C0
        e = env[j, i]
        idx = np.clip((d * FS).astype(int), 0, NPS - 2)
        fr = d * FS - idx
        v = e[idx] * (1 - fr) + e[idx + 1] * fr
        if w is not None:
            v = v * w(d)
        if gain:
            v = v * (np.maximum(d, 1e-9) / 4e-9) ** gain
        img += v.reshape(len(ys), len(xs))
    return img / nch


def ramp(t0, t1):
    def w(t):
        r = np.clip((t - t0) / (t1 - t0), 0, 1)
        return r ** 2 * (3 - 2 * r)
    return w


def gain_law(alpha):
    """distance-dependent gain g(tau) = (tau/tau_ref)^alpha"""
    def w(t):
        return (np.maximum(t, 1e-9) / 4e-9) ** alpha
    return w
