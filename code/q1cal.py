"""Q1.1 calibration: estimate per-channel delay, gain and residual phase against
a reference channel, using the measured direct wave as the probe.

Because every channel receives the same transmitted chirp (only delayed,
attenuated, filtered), the cross-spectrum ratio of channel i to the reference is

    H_i(f) = G_i(f) * exp(-j 2 pi f dtau_i)

so dtau_i is a straight line in the unwrapped phase and G_i(f) is the amplitude
ratio.  No template and no assumption beyond "same illumination" is needed.
"""
import numpy as np

FS = 4e9
NPS = 4000
BAND = (0.3e9, 1.7e9)
C0 = 2.998e8


def spectrum(x, nps=NPS, band=BAND):
    w = np.hamming(nps)
    x = np.asarray(x)
    if x.ndim == 1:
        X = np.fft.rfft(x * w, nps)
    else:                                  # (nch, nps)
        X = np.fft.rfft(x * w, nps, axis=-1)
    f = np.fft.rfftfreq(nps, 1 / FS)
    m = (f >= band[0]) & (f <= band[1])
    if x.ndim == 1:
        return f[m], X[m]
    return f[m], X[:, m]


def channel_spectra(X, nps=NPS, band=BAND):
    """Coherently average the spectra of the complete periods (same waveform)."""
    nper = X.shape[1] // nps
    P = X[:, :nper * nps].reshape(X.shape[0], nper, nps)
    f, S0 = spectrum(P[:, 0], nps, band)      # S0: (nch, K)
    S = np.zeros((X.shape[0], len(f)), complex)
    for i in range(X.shape[0]):
        acc = S0[i].copy()
        for k in range(1, nper):
            _, Sk = spectrum(P[i, k], nps, band)
            ph = np.vdot(S0[i], Sk)
            acc = acc + Sk * np.exp(-1j * np.angle(ph))
        S[i] = acc / nper
    return f, S


def estimate_cal(S, f, ref, amp_floor=0.02):
    """Return dtau (s), gain curve (nch,K), mean gain (nch,), phase residual rms."""
    nch = S.shape[0]
    Sr = S[ref]
    a = np.abs(Sr); a = a / a.max()
    m = a > amp_floor * a.max()
    dtau = np.zeros(nch); gmean = np.ones(nch); gripple = np.zeros(nch)
    phres = np.zeros(nch); gcurve = np.ones((nch, len(f)))
    good = np.zeros(nch, bool)
    for i in range(nch):
        if i == ref or np.abs(S[i]).max() < 1e-9:
            gcurve[i] = 1; continue
        R = S[i] / (Sr + 1e-30)
        ph = np.unwrap(np.angle(R))
        wgt = np.abs(S[i]) * a
        A = np.column_stack([np.ones(m.sum()), f[m]])
        sol, *_ = np.linalg.lstsq(A * wgt[m, None], ph[m] * wgt[m], rcond=None)
        slope = sol[1]
        dtau[i] = -slope / (2 * np.pi)
        g = np.abs(R)
        gcurve[i] = g
        gmean[i] = np.exp(np.mean(np.log(np.maximum(g[m], 1e-9))))
        gripple[i] = np.std(20 * np.log10(np.maximum(g[m], 1e-9)))
        phres[i] = np.sqrt(np.mean((ph[m] - A @ sol) ** 2))
        good[i] = True
    return dtau, gmean, gripple, phres, gcurve


def apply_cal(S, f, ref, dtau, gcurve=None, use_gain=False):
    """Apply delay (and optional amplitude) correction in the frequency domain."""
    S2 = S.copy()
    for i in range(S.shape[0]):
        ph = np.exp(1j * 2 * np.pi * f * dtau[i])
        S2[i] = S[i] * ph
        if use_gain and gcurve is not None:
            S2[i] = S2[i] / np.maximum(gcurve[i], 1e-6)
    return S2
