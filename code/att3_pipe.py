"""附件3 pipeline: calibrated profiles + per-shot phase alignment.

DEPRECATED (2026-11-28): the narrowband single-carrier delay-and-sum in `depth_profile`
and `migrate_row` below is RETRACTED.  It applies exp(+j*2*pi*FC*tau) with one carrier,
which is invalid across this aperture (per-channel delay spread 1-1.6 ns >> 1/B), and it
produces a scene-independent ridge at ~1.3 m that also appears in the empty field.  Use
`envmig.py` (incoherent envelope back-projection, validated on 20 ranging groups:
-11.15 +- 1.24 cm, bias = c/(2B) = 10.7 cm) instead.  Kept only for reproducibility.
"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
from gload3 import tags, load_shot
from gload import ref_lfm, NPS
from scipy.signal import hilbert
from calcomp import calibrate, response, apply_cal, trace
import geo_att3 as G

C0 = G.C0
FC = 1.0e9
_CAL = None


def init():
    global _CAL
    if _CAL is None:
        _CAL = response(calibrate())
    return _CAL


def profiles(X):
    C = init()
    x = trace(X)
    xc = apply_cal(x, C)
    s = ref_lfm(NPS)
    p = np.fft.irfft(np.fft.rfft(xc, NPS, axis=-1) * np.conj(np.fft.rfft(s, NPS))[None, :], NPS, axis=-1)
    return hilbert(p, axis=-1)


def shot_phase(z):
    c = z[36]; s = int(np.argmax(np.abs(c)))
    return np.angle(np.roll(c, -s)[0])


def load_shot_z(scene, t):
    X = load_shot(scene, t)
    if X is None:
        return None
    z = profiles(X)
    return z * np.exp(-1j * shot_phase(z))


def depth_profile(zs, ys, gate_y=0.35):  # DEPRECATED: see module docstring
    """Coherent sum over the 63 channels for a plane at depth y (per shot).
    zs: list of (64,NPS) per-shot profiles.  Returns |sum| over channels AND shots."""
    from ranging import plane_delays
    keep = G.KEEP
    out = np.zeros(len(ys), complex)
    P = np.column_stack([G.LOC_X, G.LOC_Z]); T = np.array(G.tx_local())
    dx = P[:, 0] - T[0]; dz = P[:, 1] - T[1]
    for k, y in enumerate(ys):
        tau = np.sqrt(dx ** 2 + dz ** 2 + (2 * y) ** 2) / C0
        acc = 0
        for z in zs:
            idx = tau * G.FS
            i0 = np.floor(idx).astype(int) % z.shape[1]
            fr = idx - np.floor(idx)
            v = z[np.arange(64), i0] * (1 - fr) + z[np.arange(64), (i0 + 1) % z.shape[1]] * fr
            acc = acc + (v[keep] * np.exp(1j * 2 * np.pi * FC * tau[keep])).sum()
        out[k] = acc
    return np.abs(out)


def migrate_row(zs, j0, row, xs, ys, alpha=0.0, tau0=2e-9):  # DEPRECATED
    """Bistatic migration for one receiver row across all shots.
    xs: scene-x grid (includes the 5 cm stage translation through x_j)."""
    r = row - 1
    rx_local = G.LOC_X[8 * r:8 * r + 8]; rz = G.ROW_Z[r]
    tx_local = G.tx_local()
    img = np.zeros((len(ys), len(xs)), complex)
    XX, YY = np.meshgrid(xs, ys)
    for j, z in enumerate(zs):
        sx = G.stage_x(j0 + j, 33 if j0 == 0 else 27, 'wall' if j0 == 0 else 'metal')
        tx = np.array([tx_local[0] + sx, tx_local[1]])
        for c in np.nonzero(G.KEEP[8 * r:8 * r + 8])[0]:
            rx = np.array([rx_local[c] + sx, rz])
            d = (np.sqrt((XX - tx[0]) ** 2 + YY ** 2 + (rz - tx[1]) ** 2)
                 + np.sqrt((XX - rx[0]) ** 2 + YY ** 2 + (rz - rz) ** 2)) / C0
            idx = d * G.FS
            i0 = np.floor(idx).astype(int) % z.shape[1]
            fr = idx - np.floor(idx)
            v = z[8 * r + c]
            s = v[i0] * (1 - fr) + v[(i0 + 1) % z.shape[1]] * fr
            if alpha:
                s = s * (np.maximum(d, tau0) / tau0) ** alpha
            img += s * np.exp(1j * 2 * np.pi * FC * d)
    return np.abs(img)
