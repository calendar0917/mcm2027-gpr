"""Calibrated 2D migration (bistatic, problem 2).

Geometry (附件3): 16 stage positions along x (5 cm step) x 6 array rows
(50.5..80.5 cm) x 8 antennas per row.  Every stage position sees 2688
Tx-Rx pairs; 16 positions -> 43008 pairs (one shot).

Data pipeline per shot:
  raw -> 3-period average -> matched filter with the problem LFM -> complex
  profile z(t).  Direct wave removed with the empty-field baseline
  (empty images the array itself, so all fixed-path echoes appear at their
  true delay and can be subtracted in the profile domain).
  Imaging: for a pixel p=(xc, y), tau = (|T-p| + |R-p|)/c, z sampled at tau,
  phase-rotated by 2*pi*fc*tau, summed.
"""
import numpy as np
from gload import ref_lfm, FS, NPS
from scipy.signal import hilbert
from geo3 import positions, C0, DX

FC = 1.0e9


def compress(X):
    """(nch, 3*NPS) real -> (nch, NPS) complex profile (analytic)."""
    s = ref_lfm(NPS)
    x = X.reshape(X.shape[0], -1, NPS).mean(axis=1)
    S = np.fft.rfft(s, NPS)
    p = np.fft.irfft(np.fft.rfft(x, NPS, axis=-1) * np.conj(S)[None, :], NPS, axis=-1)
    return hilbert(p, axis=-1)


def stage_profiles(X):
    """(64, 3*NPS) -> dict sub -> list of 64 complex profiles (16 x 64 x NPS).
    X rows: 8*k + ch ; sub position s uses files k=0,1,2,4,5,6,7 column s%8."""
    Z = compress(X)                       # (64, NPS)
    out = np.zeros((16, 64, NPS), complex)
    for kfile in range(8):
        for col in range(8):
            ch = kfile * 8 + col
            if kfile == 3:
                continue
            s = 4 * col + (kfile % 3)   # sub-position index
            out[s, ch] = Z[ch]
    return out


def image2d(Zs, xs, ys, Zb=None, ibeat=16, keep_tx=False):
    """Zs: (16, 64, NPS) per-stage profiles.  Returns complex image (nx, ny)."""
    if Zb is not None:
        Zs = Zs - Zb[None, :, :]
    P = positions()                       # 2688 pairs per stage (same for all)
    nps = Zs.shape[-1]
    nx, ny = len(xs), len(ys)
    img = np.zeros((nx, ny), complex)
    for isub in range(16):
        z = Zs[isub]                      # (64, nps)
        for i, (xt, yt, xr, yr) in enumerate(P):
            zc = z[i % 64]
            d = np.zeros((nx, ny))
            d = np.sqrt((xs - xt) ** 2 + (ys - yt) ** 2) + np.sqrt((xs - xr) ** 2 + (ys - yr) ** 2)
            i0 = np.floor(d / C0 * FS).astype(int)
            fr = d / C0 * FS - i0
            ok = (i0 >= 0) & (i0 < nps - 1)
            v = zc[np.clip(i0, 0, nps - 1)] * (1 - fr) + zc[np.clip(i0 + 1, 0, nps - 1)] * fr
            img += np.where(ok, v, 0) * np.exp(1j * 2 * np.pi * FC * d / C0) / len(P)
    return img
