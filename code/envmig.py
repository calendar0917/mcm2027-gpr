"""Envelope (incoherent) bistatic back-projection on the corrected 8x16 staggered
geometry.  Phase-insensitive, so it is immune to the residual per-channel phase error
that invalidated the narrowband coherent migration.

Model: point-target bistatic delay  tau = (|Tx-P| + |P-Rx|)/c  on the *apparent* depth
grid; OFFSET is an EMPIRICAL zero point (not c/(2B), which happens to be 10.7 cm):
the injection self-test proves the operator itself is +1 cm, so the -11.4 cm on the 20
ranging groups is a hardware/ reference-plane delay zero (0.74-0.76 ns).
"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
import geo_att3 as G

C0, FS, NP = 3e8, 4e9, 4000
OFFSET = 0.114           # empirical zero point: 20 ranging groups give -11.38 +- 1.64 cm (V0)
                         # and -11.22 +- 1.89 cm (V2); injection test adds +1 cm; = 0.76 ns = 3.0 samples


def _stage(n, scene='wall'):
    return np.array([G.stage_x(j, n, scene) for j in range(n)])


def shot_section(z, xs, ys, row=4, sx=0.0):
    """|.| summed over the receiver channels of one row for one shot. (ny, nx) float."""
    r = row - 1
    chans = [8 * r + c for c in range(8) if G.KEEP[8 * r + c]]
    rxl = G.LOC_X[8 * r:8 * r + 8]
    rz = G.ROW_Z[r]
    tx = np.array([G.tx_local()[0] + sx, G.tx_local()[1]])
    XX, YY = np.meshgrid(xs, ys)
    acc = np.zeros(XX.shape)
    dt = np.sqrt((XX - tx[0]) ** 2 + YY ** 2 + (rz - tx[1]) ** 2)
    for ch in chans:
        c = ch - 8 * r
        dr = np.sqrt((XX - (rxl[c] + sx)) ** 2 + YY ** 2)
        tau = (dt + dr) / C0
        idx = tau * FS
        i0 = np.floor(idx).astype(int) % NP
        fr = idx - np.floor(idx)
        v = z[ch][i0] * (1 - fr) + z[ch][(i0 + 1) % NP] * fr
        acc += np.abs(v)
    return acc


def section(zs, xs, ys, row=4, nshot=33, scene='wall'):
    """Sum of per-shot envelope sections (incoherent across shots)."""
    sx = _stage(nshot, scene)
    acc = np.zeros((len(ys), len(xs)))
    for j, z in enumerate(zs):
        acc += shot_section(z, xs, ys, row=row, sx=sx[j])
    return acc


def depth_from_section(img, ys, xs, lo, hi, min_rel=0.0):
    """Per-column peak depth inside [lo,hi] (apparent metres) plus its amplitude."""
    m = (ys >= lo) & (ys <= hi)
    sub = img[m]
    i = np.argmax(sub, axis=0)
    a = sub.max(axis=0)
    return ys[m][i], a


def local_maxima(y, r, thr=0.05, minsep=0.05):
    idx = [i for i in range(2, len(r) - 2)
           if r[i] >= r[i - 1] and r[i] >= r[i + 1] and r[i] > thr]
    out = sorted([[float(y[i]), float(r[i])] for i in idx], key=lambda q: -q[1])
    keep = []
    for q in out:
        if all(abs(q[0] - p[0]) > minsep for p in keep):
            keep.append(q)
    return sorted(keep)


def width_at(y, r, y0):
    i = int(np.argmin(np.abs(y - y0)))
    h = r[i] / 2
    L = i
    while L > 0 and r[L] > h:
        L -= 1
    R = i
    while R < len(r) - 1 and r[R] > h:
        R += 1
    return float(y[R] - y[L])
