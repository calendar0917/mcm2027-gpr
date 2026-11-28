"""Frequency-domain delay estimator (works for noise-like / broadband records).

For a channel pair we form the cross-spectrum on the analysis band and find the
delay that maximises |sum_f C(f) e^{j2 pi f tau}| (a delay-domain "beamformer"),
then refine by parabolic interpolation.  No waveform template is needed, which is
the point: the records show no reproducible transmitted chirp.
"""
import numpy as np

FS = 4e9
NPS = 4000


def band_fft(x, fs=FS, nps=NPS, fl=(0.3e9, 1.7e9), nfft=None):
    """Windowed FFT restricted to band; returns (freqs, spectra) with optional padding."""
    nfft = nfft or nps
    w = np.hanning(nps)
    if x.ndim == 1:
        X = np.fft.rfft(x * w, nfft)
        f = np.fft.rfftfreq(nfft, 1 / fs)
        m = (f >= fl[0]) & (f <= fl[1])
        return f[m], X[m]
    X = np.fft.rfft(x * w, nfft, axis=-1)
    f = np.fft.rfftfreq(nfft, 1 / fs)
    m = (f >= fl[0]) & (f <= fl[1])
    return f[m], X[..., m]


def delay_pair(x, y, fs=FS, nps=NPS, fl=(0.3e9, 1.7e9), nfft=None, taus=None):
    """Delay of y relative to x (tau>0 => y arrives later)."""
    f, X = band_fft(x, fs, nps, fl, nfft)
    _, Y = band_fft(y, fs, nps, fl, nfft)
    C = X * np.conj(Y)
    if taus is None:
        taus = np.linspace(-200e-9, 200e-9, 20001)
    grid = np.exp(1j * 2 * np.pi * f[None, :] * taus[:, None])
    s = np.abs(grid @ C)
    i = int(np.argmax(s))
    if 0 < i < len(taus) - 1:
        a, b, c = s[i - 1], s[i], s[i + 1]
        d = 0.5 * (a - c) / (a - 2 * b + c)
        tau = taus[i] + d * (taus[1] - taus[0])
    else:
        tau = taus[i]
    return tau, s[i] / np.sqrt(np.vdot(X, X).real * np.vdot(Y, Y).real)
