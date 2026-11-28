"""Q1 pipeline (data-driven): transfer-function calibration, direct-wave removal,
echo-delay extraction.  Works on one 1-us, 4000-sample record per channel.

Model consistent with the measurements:
    X_i(f) = H_i(f) [ S(f) + E(f) e^{-j2 pi f tau_i} ] + N_i(f)
S : illumination seen by every antenna (direct wave, strong, common)
E : target echo (weak, delayed by tau = round-trip time)
H_i : channel response, estimated against a reference channel by a
      frequency-smoothed cross-spectrum (no unwrapping, no pure-delay assumption).

Band spectra live on a 1 MHz grid (4000-point FFT), so a delay profile is an
inverse DFT over the 1400 in-band bins: resolution 1/B = 0.714 ns.
"""
import numpy as np

FS = 4e9
NPS = 4000
BAND = (0.3e9, 1.7e9)
C0 = 2.998e8
DF = FS / NPS          # 1 MHz


def spec(X, nps=NPS, band=BAND, win=None):
    w = np.hanning(nps) if win is None else win
    S = np.fft.rfft(X * w, nps, axis=-1)
    f = np.fft.rfftfreq(nps, 1 / FS)
    m = (f >= band[0]) & (f <= band[1])
    return f[m], S[..., m]


def smooth(v, k=31):
    if k <= 1:
        return v
    ker = np.ones(k) / k
    if v.ndim == 1:
        return np.convolve(v, ker, 'same')
    out = np.empty_like(v)
    for i in range(v.shape[0]):
        out[i] = np.convolve(v[i], ker, 'same')
    return out


def estimate_H(Si, Sr, k=31, eps=1e-6):
    num = smooth(Si * np.conj(Sr), k)
    den = smooth(np.abs(Sr) ** 2, k)
    dmax = den.max()
    if not np.isfinite(dmax) or dmax <= 0:
        return np.ones_like(Si)
    return num / (den + eps * dmax)


def apply_H(Si, H, eps=0.05):
    d = (np.abs(H) ** 2 + eps * (np.abs(H) ** 2).max())
    return Si * np.conj(H) / d


def delay_profile(C, K, nfft=None):
    """C: cross-spectrum on K uniform bins starting at BAND[0], spacing DF.
    Returns (taus_s, |p|) with p the delay-domain matched filter output."""
    C = np.asarray(C, complex)
    p = np.fft.ifft(C)
    n = np.arange(K)
    tau = n / (K * DF)
    f0 = BAND[0]
    p = p * np.exp(2j * np.pi * f0 * tau)
    return tau, np.abs(p)


def peak_delay(C, K, lo=1e-9, hi=60e-9):
    tau, p = delay_profile(C, K)
    m = (tau >= lo) & (tau <= hi)
    tt, pp = tau[m], p[m]
    i = int(np.argmax(pp))
    if 0 < i < len(pp) - 1:
        a, b, c = pp[i - 1], pp[i], pp[i + 1]
        d = 0.5 * (a - c) / (a - 2 * b + c) if (a - 2 * b + c) != 0 else 0
        return tt[i] + d * (tt[1] - tt[0]), pp[i]
    return tt[i], pp[i]


def coherence(Si, Sj, k=31):
    num = np.abs(smooth(Si * np.conj(Sj), k).sum())
    den = np.sqrt(np.abs(smooth(np.abs(Si) ** 2, k).sum()) * np.abs(smooth(np.abs(Sj) ** 2, k).sum()))
    return num / (den + 1e-30)


def process_group(X, ref=None, k=31, eps=0.05, verbose=False):
    f, S = spec(X)
    K = S.shape[1]
    if ref is None:
        n = S.shape[0]
        Cm = np.zeros(n)
        for i in range(n):
            Cm[i] = np.median([coherence(S[i], S[j], k) for j in range(n) if j != i])
        ref = int(np.argmax(Cm))
    H = np.array([estimate_H(S[i], S[ref], k) for i in range(S.shape[0])])
    Sc = np.array([apply_H(S[i], H[i], eps) for i in range(S.shape[0])])
    mt = Sc.mean(axis=0)
    Rc = Sc - mt[None, :]
    return dict(f=f, K=K, S=S, H=H, Sc=Sc, Rc=Rc, ref=ref, mt=mt)


def echo_delays(d, lo=0.7e-9, hi=40e-9):
    """Per-channel echo delay (vs direct-wave template) and normalised amplitude."""
    K, Rc, mt = d['K'], d['Rc'], d['mt']
    out_t = np.zeros(Rc.shape[0]); out_a = np.zeros(Rc.shape[0])
    mtp = np.vdot(mt, mt).real
    for i in range(Rc.shape[0]):
        C = Rc[i] * np.conj(mt)
        t, p = peak_delay(C, K, lo, hi)
        out_t[i] = t
        out_a[i] = p / (np.sqrt(np.vdot(Rc[i], Rc[i]).real * mtp) + 1e-30)
    return out_t, out_a
