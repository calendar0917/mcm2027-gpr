"""Q1 end-to-end: calibration -> pulse compression -> direct-wave suppression
-> ranging, with ground-truth (folder distance) checks.

Signal chain
  1. cut the 3 complete transmit periods (gload)
  2. channel calibration vs reference channel: delay dtau_i, gain G_i(f),
     residual phase phi_i(f)  (q1cal / q1delay)
  3. pulse compression with the reference LFM  -> 64 x Nt range profiles
  4. direct-wave suppression (across-channel mean removal, optional empty-field
     subtraction), applied to the compressed profiles
  5. echo peak -> range, compared with the distance in the folder name
"""
import numpy as np
from gload import load_group, ref_lfm, FS, NPS
from q1delay import xcorr_delay, bandpass
from q1cal import channel_spectra

C0 = 2.998e8
NPER = 3


def compress(X, nps=NPS):
    """Matched filter with the reference LFM, per channel, on the period-averaged
    trace. Returns (t_s, PC) with PC (64, nps) complex-free envelope, t=0 at the
    start of the period window."""
    s = ref_lfm(nps)
    x = X.reshape(X.shape[0], -1, nps).mean(axis=1)
    n = nps
    nfft = 2 * n
    S = np.fft.rfft(s, nfft)
    Xf = np.fft.rfft(x, nfft, axis=-1)
    pc = np.fft.irfft(Xf * np.conj(S)[None, :], nfft, axis=-1)
    t = (np.arange(nfft) - n) / FS
    # keep a window around the correlation peak (t in [-0.5us, 0.5us))
    return t, pc


def calibrate_traces(X, ref=None, bandpass_it=True):
    """Return Xc (64, nper*nps) calibrated in the time domain: integer+frac delay
    removed by FFT phase shift, amplitude equalised by the broad-band gain."""
    nch = X.shape[0]
    nper = X.shape[1] // NPS
    x = X.reshape(nch, nper, NPS).mean(axis=1)
    rms = np.sqrt((x ** 2).mean(axis=1))
    if ref is None:
        ref = int(np.argmax(rms))
    tau = np.zeros(nch); amp = np.zeros(nch)
    for i in range(nch):
        if i == ref:
            tau[i] = 0; amp[i] = 1; continue
        tau[i], amp[i] = xcorr_delay(x[i], x[ref])
    # amplitude gain: rms ratio, guarded
    g = rms[ref] / np.maximum(rms, 1e-9)
    g[ref] = 1.0
    # band-limited fractional delay via FFT
    f = np.fft.rfftfreq(NPS, 1 / FS)
    m = (f >= 0.3e9) & (f <= 1.7e9)
    Xf = np.fft.rfft(x, axis=-1)
    Xf[:, ~m] = 0
    Xc = np.fft.irfft(Xf * np.exp(1j * 2 * np.pi * f * tau[:, None]), NPS, axis=-1) * g[:, None]
    return Xc, dict(ref=ref, tau=tau, amp=amp, gain=g, rms=rms)


def direct_wave_suppress(PC, t, gate=None):
    """Remove the across-channel mean profile (the direct wave is common after
    calibration).  gate: optional time window used to define the common part."""
    if gate is None:
        mt = PC.mean(axis=0)
    else:
        m = (t >= gate[0]) & (t <= gate[1])
        mt = PC[:, m].mean(axis=0)
    R = PC - PC.mean(axis=0)[None, :]
    return R, PC.mean(axis=0)


def echo_peak(t, prof, lo=1.5e-9, hi=40e-9, smooth=1):
    m = (t >= lo) & (t <= hi)
    tt, pp = t[m], np.abs(prof[m])
    if smooth > 1:
        pp = np.convolve(pp, np.ones(smooth) / smooth, 'same')
    i = int(np.argmax(pp))
    if 0 < i < len(pp) - 1:
        a, b, c = pp[i - 1], pp[i], pp[i + 1]
        d = 0.5 * (a - c) / (a - 2 * b + c) if (a - 2 * b + c) != 0 else 0
        return tt[i] + d * (tt[1] - tt[0]), pp[i]
    return tt[i], pp[i]
