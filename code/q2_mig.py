"""Q2: calibrated bistatic 2D migration of one 附件2 wall record.

Array frame (m): antenna i at (X_i, Z_i), transmitter at (Xt, Zt) = row 4, 8th
antenna of row 4 (index 27: it is the Tx channel, rms ~ zero in the data).
The section is imaged through ONE receiver row r, so a pixel is
p = (x, y, z_r) with z_r the row height:

    tau_i(p) = ( |T - p| + |P_i - p| ) / c
    I(x,y)   = | sum_i A_i g(tau_i) e^{+j 2 pi fc tau_i} z_i(tau_i) |

g(tau) = (max(tau,tau0)/tau0)^alpha  -- Q2.1 range gain (alpha=0 -> off).
"""
import numpy as np
from gload import FS, NPS
from geometry import antenna_positions, tx_position

C0 = 2.998e8
FC = 1.0e9
TXCH = 27


def row_geometry(row):
    P = antenna_positions(); T = tx_position()
    keep = np.ones(64, bool); keep[TXCH] = False
    zr = P[8 * row, 1]
    return P, T, zr, keep


def pixel_delays(row, xs, ys):
    """(64, ny, nx) round-trip delays, (64,) keep mask."""
    P, T, zr, keep = row_geometry(row)
    XX, YY = np.meshgrid(xs, ys)                 # (ny, nx)
    d = np.zeros((64, len(ys), len(xs)))
    rt = np.sqrt((XX - T[0]) ** 2 + YY ** 2 + (zr - T[1]) ** 2)
    for i in range(64):
        d[i] = (rt + np.sqrt((XX - P[i, 0]) ** 2 + YY ** 2 + (zr - P[i, 1]) ** 2)) / C0
    return d, keep


def sample(z, tau):
    """Linear interpolation of a (64, NPS) complex profile at delays tau (64, ny, nx)."""
    nch, nps = z.shape
    idx = tau * FS
    i0 = np.floor(idx).astype(int)
    fr = idx - i0
    i0 %= nps
    i1 = (i0 + 1) % nps
    ar = np.arange(nch)[:, None, None]
    return z[ar, i0] * (1 - fr) + z[ar, i1] * fr


def migrate(z, row, xs, ys, alpha=0.0, tau0=2e-9, coherent=True, gain_t=None):
    """z: (64, NPS) complex profiles -> I[ny, nx] (magnitude)."""
    tau, keep = pixel_delays(row, xs, ys)
    v = sample(z, tau)
    a = alpha if gain_t is None else 1.0
    if gain_t is None:
        v = v * (np.maximum(tau, tau0) / tau0) ** alpha
    else:
        v = v * gain_t(tau)
    v = v * np.exp(1j * 2 * np.pi * FC * tau)
    v = v[keep]
    return np.abs(v.sum(0)) if coherent else np.abs(v).sum(0)
