"""Q1.1 channel calibration from the measured direct wave (data-driven).

No assumption on the transmit waveform is made: the direct wave itself is used as
the common reference.  For every channel i we estimate, against a reference
channel r, a frequency-domain transfer

    H_i(f) = |H_i(f)| * exp(-j 2 pi f tau_i) * exp(j phi_i(f))

by weighted least squares on the cross-spectrum phase (weights |C_i(f)|), with
tau_i a pure delay and phi_i a low-order polynomial capturing residual phase.

Calibration then divides the channel spectrum by H_i(f).
"""
import numpy as np

FS = 4e9
NPS = 4000
BAND = (0.3e9, 1.7e9)


def spectra(X, nps=NPS, nfft=None, band=BAND, win=None):
    nfft = nfft or nps
    w = np.hanning(nps) if win is None else win
    Sp = np.fft.rfft(X * w, nfft, axis=-1)
    f = np.fft.rfftfreq(nfft, 1 / FS)
    m = (f >= band[0]) & (f <= band[1])
    return f[m], Sp[..., m]


def xspec_phase(Xi, Xr):
    """Cross spectrum Xi * conj(Xr) and its phase."""
    C = Xi * np.conj(Xr)
    return C, np.angle(C)


def fit_transfer(C, f, npoly=2, tau_grid=None):
    """Fit delay + polynomial phase to cross-spectrum C (weights |C|).
    Returns (tau, poly_coeffs, gain, fit_quality)."""
    ph = np.unwrap(np.angle(C))
    wgt = np.abs(C)
    wgt = wgt / wgt.max()
    if tau_grid is None:
        tau_grid = np.linspace(-60e-9, 60e-9, 24001)
    # coarse delay by delay-domain matched filter (weighted)
    grid = np.exp(-1j * 2 * np.pi * f[None, :] * tau_grid[:, None])
    amp = np.abs(grid @ C) * 0  # placeholder for shape
    amp = np.abs(grid @ C)
    i = int(np.argmax(amp))
    tau0 = tau_grid[i]
    # refine delay + poly phase by weighted LS on unwrapped phase
    # phase model: -2pi f tau + sum_{k<=npoly} a_k (f-fc)^k
    fc = f.mean()
    A = np.column_stack([-2 * np.pi * f] + [((f - fc) / 1e9) ** k for k in range(1, npoly + 1)])
    Aw = A * wgt[:, None]
    pw = ph * wgt
    sol, *_ = np.linalg.lstsq(Aw, pw, rcond=None)
    tau = sol[0]
    if abs(tau - tau0) > 1e-9:      # unwrap失败时退回粗估
        tau = tau0
        A0 = np.column_stack([((f - fc) / 1e9) ** k for k in range(1, npoly + 1)])
        solr, *_ = np.linalg.lstsq(A0 * wgt[:, None], (ph + 2 * np.pi * f * tau0) * wgt, rcond=None)
        sol = np.r_[tau0, solr]
    resid = ph - A @ sol
    q = 1 - np.sum((resid * wgt) ** 2) / np.sum((ph * wgt) ** 2) if np.sum((ph * wgt) ** 2) > 0 else 0
    gain = np.abs(C) / np.abs(C).max()
    return tau, sol, gain, q


def choose_reference(X, band=BAND):
    """Reference = channel with the largest median coherence to the others."""
    f, S = spectra(X, band=band)
    n = S.shape[0]
    Cm = np.zeros((n, n))
    for i in range(n):
        for j in range(i + 1, n):
            C = S[i] * np.conj(S[j])
            coh = np.abs(C.sum()) / np.sqrt(np.vdot(S[i], S[i]).real * np.vdot(S[j], S[j]).real)
            Cm[i, j] = Cm[j, i] = coh
    return int(np.argmax(np.median(Cm, axis=1))), Cm


def calibrate(X, ref=None, band=BAND, npoly=2):
    """Return (Xcal, info) where info has tau, gain, phase coeffs per channel."""
    f, S = spectra(X, band=band)
    if ref is None:
        ref, Cm = choose_reference(X, band)
    taus = np.zeros(64); gains = np.zeros(64); polys = np.zeros((64, npoly)); qual = np.zeros(64)
    for i in range(64):
        if i == ref:
            taus[i] = 0; gains[i] = 1; polys[i] = 0; qual[i] = 1; continue
        C = S[i] * np.conj(S[ref])
        tau, sol, g, q = fit_transfer(C, f, npoly=npoly)
        taus[i] = tau
        gains[i] = np.sqrt(np.mean(g ** 2))
        polys[i] = sol[1:]
        qual[i] = q
    # apply: shift by -tau_i, scale by gain, remove poly phase
    nps = X.shape[-1]
    ffull = np.fft.rfftfreq(nps, 1 / FS)
    fc = f.mean()
    Xf = np.fft.rfft(X, axis=-1)
    H = np.zeros_like(Xf)
    for i in range(64):
        ph = -2 * np.pi * ffull * taus[i] + sum(polys[i, k] * ((ffull - fc) / 1e9) ** (k + 1) for k in range(polys.shape[1]))
        H[i] = np.exp(1j * ph) / gains[i]
    Xc = np.fft.irfft(Xf * H, nps, axis=-1)
    return Xc, dict(ref=ref, tau=taus, gain=gains, poly=polys, qual=qual, freq=f)


def common_mode_energy(X):
    """Fraction of total energy in PC1 (how 'common' the 64 traces are)."""
    Xc = X - X.mean(axis=1, keepdims=True)
    s = np.linalg.svd(Xc, compute_uv=False)
    return (s[0] ** 2) / np.sum(s ** 2)


def direct_wave_removal(X, r=1):
    """Remove the first r principal components (direct wave / common background)."""
    mu = X.mean(axis=1, keepdims=True)
    Xc = X - mu
    U, s, Vt = np.linalg.svd(Xc, full_matrices=False)
    R = Xc - U[:, :r] @ (s[:r, None] * Vt[:r])
    return R, (s ** 2) / np.sum(s ** 2)
