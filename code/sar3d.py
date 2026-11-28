"""3-D / SAR imaging of 附件3 with the calibrated complex chain.

Geometry (problem 3.2): shot j (j=1..27) puts the Tx at (x_j, 0) with
x_j = 5(j-1) cm; array rows at heights 26.5..75.5 cm on the array plane.
Wall shots (33) share the same stage scan (array translated along +x by 5 cm
per shot), so the Tx x-coordinate is x_j = -20 + 5(j-1) cm in the problem frame.

An imager contains 16 sub-positions x 6 rows x 8 antennas = 768 channels; two
imagers per shot -> 1536 channels; 27 shots -> 41 472 channels (Q3.2).
"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
from gload import FS, NPS
from scipy.signal import hilbert
from calcomp import calibrate, response, apply_cal, trace

C0 = 2.998e8
FC = 1.0e9
ROWS_Z = np.array([75.5, 68.5, 61.5, 54.5, 47.5, 40.5, 33.5, 26.5]) / 100.0
COL_X = np.arange(16) * 0.035
SUB_X = np.arange(16) * 0.005                 # 16 sub-positions of the stage
K_IMG = {0: 4, 1: 3, 2: 2, 4: 1, 5: 0}        # file k -> imager row (0-based, top=0)


def antenna_xy(row):
    """(8, 2) x,z of the 8 antennas of schematic row `row` (0-based)."""
    cols = np.arange(0 if row % 2 == 0 else 1, 16, 2)
    return np.column_stack([COL_X[cols], np.full(8, ROWS_Z[row])])


def subarray_geometry(kfile, x0):
    """x,z of the imager's 16 sub-positions x 6 rows (row-major), x offset x0."""
    out = []
    for r in range(6):
        for s in range(16):
            out.append((x0 + s * 0.005, ROWS_Z[r]))
    return np.array(out)


def cal_profiles(X):
    """(64, 3*NPS) -> calibrated compressed complex profiles (64, NPS)."""
    tab = CAL
    x = trace(X)
    xc = apply_cal(x, C_TAB)
    from gload import ref_lfm
    s = ref_lfm(NPS)
    p = np.fft.irfft(np.fft.rfft(xc, NPS, axis=-1) * np.conj(np.fft.rfft(s, NPS))[None, :], NPS, axis=-1)
    return hilbert(p, axis=-1)


CAL = None; C_TAB = None
def init_cal():
    global CAL, C_TAB
    CAL = calibrate(); C_TAB = response(CAL)


def shot_channels(z, shot_index, x_first=-0.20, x_step=0.05):
    """Channel table for one shot.

    Every file k is one imager placed at 3 or 4 stage positions; files 0,1,2
    are the unambiguous observations of their imager.  Pairing rule: sub index
    s of file k belongs to global stage position p = 4*s + (k mod 3), so Tx and
    Rx move together (Tx at the corner of the 4x2 block, Rx = 8 antennas of the
    imager row that sits at the same stage position).

    Returns Tx (M,3), Rx (M,3), rows idx (M,) into z, and profile (M, NPS).
    """
    xs0 = x_first + x_step * shot_index
    Tx, Rx, Ri = [], [], []
    for kfile in (0, 1, 2, 4, 5):
        row = K_IMG[kfile]
        part = antenna_xy(row)                       # (8,2) local x,z of that row
        for s in range(16):
            p = 4 * s + (kfile % 3)
            xpos = xs0 + p * 0.005
            for a in range(8):
                Tx.append([xpos, 0.0, 0.0])
                Rx.append([xpos + part[a, 0], 0.0, part[a, 1]])
                Ri.append(kfile * 8 + a)
    return np.array(Tx), np.array(Rx), np.array(Ri), z[Ri]


def migrate3d(prof, Tx, Rx, X, Y, Z, alpha=0.0, tau0=2e-9):
    """prof (M,NPS); X,Y,Z: pixel arrays (ny,nx).  Image on the centre plane z=Z."""
    import numpy as _np
    out = _np.zeros(len(Y) * len(X), complex)
    XX, YY = _np.meshgrid(X, Y)
    XX = XX.ravel(); YY = YY.ravel()
    nps = prof.shape[1]
    acc = _np.zeros(XX.size, complex)
    for m in range(prof.shape[0]):
        t = Tx[m]; r = Rx[m]
        d = (_np.sqrt((XX - t[0]) ** 2 + YY ** 2 + t[2] ** 2)
             + _np.sqrt((XX - r[0]) ** 2 + YY ** 2 + (Z - r[2]) ** 2)) / C0
        g = (t[2] + r[2]) / 2.0                      # mean sensor height for gain
        if alpha:
            dg = _np.sqrt(XX ** 2 + (YY - (t[2] + r[2]) / 2) ** 2)
            acc += 0
        idx = (d * FS)
        i0 = _np.floor(idx).astype(int) % nps
        fr = idx - _np.floor(idx)
        v = prof[m][i0] * (1 - fr) + prof[m][(i0 + 1) % nps] * fr
        if alpha:
            v = v * (_np.maximum(d, tau0) / tau0) ** alpha
        acc += v * _np.exp(1j * 2 * _np.pi * FC * d)
    return _np.abs(acc).reshape(len(Y), len(X))
