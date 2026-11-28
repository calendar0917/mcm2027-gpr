"""Calibrated complex chain (Q1.1 -> Q1.2), as requested by the GPT review.

Reference-channel route (row 1, channel 0 -> index 0; chosen as the strongest
direct wave) instead of per-channel LS, so the calibrated data are the raw data
multiplied by an explicit frequency-domain correction:

    K_i(f) = S_i(f) / S_r(f)  =  G_i(f) e^{-j 2 pi f dtau_i} e^{j psi_i(f)}
    C_i(f) = conj(K_i) / (|K_i|^2 + lambda)        (regularised inverse)
    S_i^cal(f) = S_i(f) * C_i(f) / sqrt(|H_i|^2 ... )   -> amplitude equalised,
                 delay removed, phase equalised.

S_i(f) is the band-limited spectrum of the period-averaged trace, estimated on
the ten empty-field groups (median over groups so a single bad group cannot
bias the table).

After calibration every channel sees the direct wave with the same delay and
unity gain, so the compressed profiles of all 63 receive channels must line up
sample by sample.  That is the self-check: coherence in the direct-wave window
before/after, and the coherent-vs-incoherent integration gain over 63 channels
(528 channels are used later in the SAR case).
"""
import numpy as np
from gload import load_group, groups, ref_lfm, FS, NPS
from scipy.signal import hilbert

BAND = (0.30e9, 1.70e9)
FC = 1.0e9
REF = 36          # row 5, first antenna: strongest direct wave in 附件2
TXCH = 27


def band_mask(nps=NPS):
    f = np.fft.rfftfreq(nps, 1 / FS)
    m = (f >= BAND[0]) & (f <= BAND[1])
    return f, m


def trace(X):
    """(64, 3*NPS) -> period-averaged trace (64, NPS)."""
    return X.reshape(X.shape[0], -1, NPS).mean(axis=1)


def spectra(x, band_m=None):
    f, m = band_mask()
    S = np.fft.rfft(x, NPS, axis=-1)
    if band_m is not None:
        m = band_m
    return f[m], S[..., m]


def calibrate(groups_=None, ref=REF):
    """Estimate K_i(f) and C_i(f) on the empty-field groups.
    Returns dict(f, Sv (64,K) reference spectrum, med spectrogram etc.)"""
    if groups_ is None:
        groups_ = [g for g, _ in groups('附件2-测距数据/空场数据')]
    accum = []
    for g in groups_:
        x = trace(load_group('附件2-测距数据/空场数据', g)[0])
        f, S = spectra(x)
        accum.append(S)
    Sv = np.median(np.stack(accum), axis=0)            # (64, K) complex
    return dict(f=f, S=Sv, ref=ref)


def response(tab, lam=0.02):
    """K_i(f) and C_i(f) = conj K / (|K|^2+lam), normalised to unit median gain."""
    f = tab['f']; Sv = tab['S']; ref = tab['ref']
    K = Sv / Sv[ref][None, :]
    K = np.where(np.abs(K) < 1e-12, 1e-12, K)
    C = np.conj(K) / (np.abs(K) ** 2 + lam)
    # restore unit mean gain so the reference channel is unchanged
    C = C / np.median(np.abs(C))
    return C


def apply_cal(x, C, f=None):
    """x: (64, NPS) or (64, nper*NPS) trace -> calibrated analytic-shape spectrum back."""
    f_all, m = band_mask()
    X = np.fft.rfft(x, NPS, axis=-1)
    Xc = X.copy()
    Xc[..., m] = X[..., m] * C
    return np.fft.irfft(Xc, NPS, axis=-1)


def compressed_cal(x, C):
    """compressed profile from calibrated traces with matched filter."""
    xc = apply_cal(x, C)
    Xf = np.fft.rfft(xc, NPS, axis=-1)
    s = ref_lfm(NPS)
    p = np.fft.irfft(Xf * np.conj(np.fft.rfft(s, NPS))[None, :], NPS, axis=-1)
    return hilbert(p, axis=-1)
