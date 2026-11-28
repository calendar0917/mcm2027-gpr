"""Robust sub-sample channel delay by band-limited cross-correlation."""
import numpy as np

FS = 4e9
NPS = 4000
BAND = (0.3e9, 1.7e9)


def bandpass(x, band=BAND, fs=FS):
    n = x.shape[-1]
    X = np.fft.rfft(x, axis=-1)
    f = np.fft.rfftfreq(n, 1 / fs)
    m = (f >= band[0]) & (f <= band[1])
    X = X * m
    return np.fft.irfft(X, n, axis=-1)


def xcorr_delay(xi, xr, band=BAND, max_lag=40):
    """Delay of xi relative to xr (s), xi later -> positive. Sub-sample by
    parabolic interpolation on the correlation peak."""
    a = bandpass(np.asarray(xi)); b = bandpass(np.asarray(xr))
    n = len(a)
    nfft = 2 * n
    A = np.fft.rfft(a, nfft); B = np.fft.rfft(b, nfft)
    c = np.fft.irfft(A * np.conj(B), nfft)
    c = np.fft.fftshift(c)
    lags = np.arange(nfft) - nfft // 2
    m = np.abs(lags) <= max_lag
    cc = c[m]; ll = lags[m]
    i = int(np.argmax(np.abs(cc)))
    if 0 < i < len(cc) - 1:
        y0, y1, y2 = np.abs(cc[i - 1]), np.abs(cc[i]), np.abs(cc[i + 1])
        den = (y0 - 2 * y1 + y2)
        d = 0.5 * (y0 - y2) / den if den != 0 else 0.0
        lag = ll[i] + d
    else:
        lag = ll[i]
    peak = cc[i] / (np.sqrt(np.vdot(a, a).real * np.vdot(b, b).real) + 1e-30)
    return lag / FS, np.abs(peak)


def all_delays(X, ref):
    """Delay of every channel relative to channel ref (record-level input)."""
    n = X.shape[0]
    tau = np.zeros(n); amp = np.zeros(n)
    for i in range(n):
        if i == ref:
            tau[i] = 0; amp[i] = 1; continue
        tau[i], amp[i] = xcorr_delay(X[i], X[ref])
    return tau, amp
