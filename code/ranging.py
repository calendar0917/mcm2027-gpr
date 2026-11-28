"""Q1.3 ranging by geometry-consistent integration over the 63 receive channels.

For a planar reflector at depth y (array plane z = const, normal along y) the
round-trip delay of channel i is

    tau_i(y) = sqrt(dx_i^2 + dz_i^2 + (2y)^2) / c

with (dx_i, dz_i) the Tx-Rx offset.  Summing the compressed profiles at those
delays over all channels yields a depth profile S(y) whose peak is the estimate.
"""
import numpy as np
from gload import load_group, ref_lfm, FS, NPS
from geometry import antenna_positions, tx_position

C0 = 2.998e8
FC = 1.0e9       # band centre


def compressed(X, nps=NPS):
    """Complex pulse-compressed profiles, (nch, nps) complex, delay axis 0..nps-1
    samples. Uses the period-averaged trace."""
    s = ref_lfm(nps)
    x = X.reshape(X.shape[0], -1, nps).mean(axis=1)
    n = nps
    S = np.fft.rfft(s, n)
    Xf = np.fft.rfft(x, n, axis=-1)
    p = np.fft.irfft(Xf * np.conj(S)[None, :], n, axis=-1)
    # analytic extension for envelope
    z = p + 1j * np.imag(__import__('scipy.signal', fromlist=['hilbert']).hilbert(p, axis=-1))
    return p, z


def plane_delays(y, skip_tx=True):
    P = antenna_positions(); T = tx_position()
    dx = P[:, 0] - T[0]; dz = P[:, 1] - T[1]
    tau = np.sqrt(dx ** 2 + dz ** 2 + (2 * y) ** 2) / C0
    keep = np.ones(64, bool)
    if skip_tx:
        keep[3 * 8 + 3] = False          # transmitter channel
    return tau, keep


def depth_profile(p, ys, coherent=True, keep=None):
    """p: (nch, nps) profiles on the sample grid. Returns |S(y)|."""
    nps = p.shape[1]
    if keep is None:
        keep = np.ones(p.shape[0], bool)
        keep[3 * 8 + 3] = False
    out = np.zeros(len(ys))
    for k, y in enumerate(ys):
        tau, _ = plane_delays(y)
        idx = tau * FS                    # fractional sample index
        i0 = np.floor(idx).astype(int)
        fr = idx - i0
        v = np.zeros(p.shape[0], complex)
        for i in range(p.shape[0]):
            a = i0[i] % nps; b = (i0[i] + 1) % nps
            v[i] = p[i, a] * (1 - fr[i]) + p[i, b] * fr[i]
        if coherent:
            v = v * np.exp(1j * 2 * np.pi * FC * tau)
            out[k] = np.abs(v[keep].sum())
        else:
            out[k] = np.abs(v[keep]).sum()
    return out


def range_plane(X, ys=None, coherent=True):
    if ys is None:
        ys = np.arange(0.20, 1.35, 0.005)
    p, z = compressed(X)
    out = depth_profile(p, ys, coherent)
    return ys, out


def peak(ys, s, lo=0.15, hi=1.4):
    m = (ys >= lo) & (ys <= hi)
    i = int(np.argmax(s[m]))
    yy = ys[m]
    if 0 < i < len(yy) - 1:
        a, b, c = s[m][i - 1], s[m][i], s[m][i + 1]
        d = 0.5 * (a - c) / (a - 2 * b + c) if (a - 2 * b + c) != 0 else 0
        return yy[i] + d * (yy[1] - yy[0])
    return yy[i]
