"""Wideband spectral back-projection (range migration) replacing the single-carrier
delay-and-sum.  For every pixel the exact band-limited phase exp(+j2*pi*f*tau) is applied
per frequency, so no narrowband approximation and no carrier-phase convention is needed.

Z_ch(f) is the matched-filtered, calibration-corrected spectrum of one echo channel.
"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
import geo_att3 as G
from gload import ref_lfm, NPS, FS

C0 = 3e8
F0, F1 = 0.30e9, 1.70e9


def band_idx(nps=NPS, fs=FS):
    f = np.fft.rfftfreq(nps, 1 / fs)
    m = (f >= F0) & (f <= F1)
    return f[m], np.nonzero(m)[0]


def echo_spectrum(x, nps=NPS):
    """(68, F) matched-filtered spectrum of a (64, nps) trace block, band limited."""
    s = ref_lfm(nps)
    S = np.fft.rfft(x, nps, axis=-1) * np.conj(np.fft.rfft(s, nps))[None, :]
    f, ii = band_idx(nps)
    return S[:, ii], f


class Geo:
    """Pre-computed per-channel (dx^2, dz^2) so tau(y) is one sqrt away."""

    def __init__(self, sx=0.0, row=None):
        P = np.column_stack([G.LOC_X, G.LOC_Z])
        T = np.array(G.tx_local())
        dx = P[:, 0] - T[0]
        dz = P[:, 1] - T[1]
        keep = G.KEEP.copy()
        if row is not None:
            m = np.zeros(64, bool)
            m[8 * (row - 1):8 * row] = True
            keep = keep & m
        self.dx2 = dx[keep] ** 2
        self.dz2 = dz[keep] ** 2
        self.ch = np.nonzero(keep)[0]

    def tau(self, ys):
        """(D, C) two-way delay for a plane at depth ys (metres)."""
        return np.sqrt(self.dx2[None, :] + self.dz2[None, :] + (2 * ys[:, None]) ** 2) / C0


def migrate(S, f, geo, ys):
    """Coherent back-projection over depth only. S:(64,F) spectrum of one shot."""
    tau = geo.tau(ys)                     # (D, C)
    out = np.zeros(len(ys), complex)
    Sc = S[geo.ch]                        # (C, F)
    for c in range(tau.shape[1]):
        ph = np.exp(1j * 2 * np.pi * f[None, :] * tau[:, c:c + 1])
        out += ph @ Sc[c]
    return out


def migrate_xy(S, f, geo, xs, ys):
    """2-D back-projection over a grid; tau depends on x through the stage offset."""
    return None
