"""Channel calibration helpers for Problem A (SIMO GPR).

Waveform model: s[n] = A*w[n]*cos(2*pi*(f0*t + K t^2/2)), fs=4GHz, Np=4000.
Each 16000-sample packet holds 4 periods of a *cyclic* transmit; the recorded
waveform is not a fresh chirp each period but a phase-shifted copy (the chirp does
not restart), so the delay is a frequency-domain phase slope, not a time shift.
"""
import numpy as np

fs = 4e9
Np = 4000
PK = 16000                       # samples per packet (=4 periods)
Tp = Np / fs
f0 = 0.3e9
B = 1.4e9
K = B / Tp
A = 30000.0
C0 = 2.998e8

_n = np.arange(Np)
_t = _n / fs
s_ref = A * np.cos(2 * np.pi * (f0 * _t + 0.5 * K * _t ** 2)) * np.hamming(Np)


def lossless_fft(x):
    """Hann-windowed FFT with amplitude normalised so a sinusoid peak = its amplitude."""
    w = np.hanning(x.shape[-1])
    Xf = np.fft.rfft(x * w, axis=-1)
    return Xf * (2 / w.sum())


def analytic_fft(x, nfft):
    """Linear (zero-padded) FFT of real x along last axis, nfft >= len(x)."""
    return np.fft.rfft(x, n=nfft, axis=-1)
