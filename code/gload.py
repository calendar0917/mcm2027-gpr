"""Group loader (v2, correct layout).

Packet layout: time-major, 8 int16 per time index -> data.reshape(-1,8).T = (8, Nt).
File name _n = array row n+1.  Column k in the file = k-th antenna of that row,
left to right.  So channel index = 8*row_index + antenna_index_in_row.

The record contains 4 transmit periods of Np=4000 samples, but the acquisition
usually starts inside a period: 3 complete periods plus partial head/tail.
We locate the period grid by matched filtering with the reference LFM and then
cut NPER full periods.
"""
import glob, os
import numpy as np
from read_dat import read_dat

ROOT = 'data/A题/附件'
TOP2 = '附件2-测距数据'
TOP3 = '附件3-成像数据'
FS = 4e9
NPS = 4000
NPOK = 3            # complete periods kept


def ref_lfm(nps=NPS, fs=FS, f0=0.3e9, f1=1.7e9, A=30000.):
    n = np.arange(nps); t = n / fs
    K = (f1 - f0) / (nps / fs)
    return A * np.cos(2 * np.pi * (f0 * t + 0.5 * K * t * t)) * np.hamming(nps)


def list_group(top, g):
    fs_ = [f for f in glob.glob(f'{ROOT}/{top}/{g}/*.dat') if os.path.getsize(f) > 64]
    return sorted(fs_, key=lambda s: int(s.split('_')[-1].split('.')[0]))


def load_group_raw(top, g, packet=-1):
    """(64, Nt) raw record, syncs (8,)."""
    files = list_group(top, g)
    Nt = None; X = None; sync = np.zeros(8, int)
    if not files:
        return None, sync
    for f in files:
        suf = int(f.split('_')[-1].split('.')[0])
        pk, sy = read_dat(f)
        if not pk or suf > 7:
            continue
        k = packet if packet >= 0 else len(pk) - 1
        x = np.asarray(pk[k])            # (8, Nt)
        if X is None:
            Nt = x.shape[1]; X = np.zeros((64, Nt))
        X[suf * 8:(suf + 1) * 8, :x.shape[1]] = x
        sync[suf] = sy[k]
    return X, sync


def find_period_offset(X, nps=NPS):
    """Global offset phi such that record[phi + n*nps] starts a transmit period."""
    s = ref_lfm(nps)
    n = nps
    ref4 = np.tile(s, 4)
    best = None
    for ch in range(0, 64, 7):
        x = X[ch]
        if np.sqrt((x ** 2).mean()) < 100:
            continue
        c = np.correlate(x, s, 'full') / np.sqrt(np.dot(s, s) * np.dot(x, x))
        i = int(np.argmax(np.abs(c)))
        lag = i - (nps - 1)
        if best is None or np.abs(c[i]) > best[0]:
            best = (np.abs(c)[i], lag, ch)
    return int(best[1]), best


def load_group(top, g, packet=-1, nper=NPOK):
    """(64, nper*nps) aligned to the transmit period grid; also returns meta."""
    Xr, sync = load_group_raw(top, g, packet)
    if Xr is None:
        raise FileNotFoundError(f'no readable .dat in {ROOT}/{top}/{g}')
    phi, best = find_period_offset(Xr)
    phi = phi % NPS                      # period grid is 4000 samples
    if phi + nper * NPS > Xr.shape[1]:
        phi = 0
    X = np.zeros((64, nper * NPS))
    # keep nper complete periods starting at phi
    seg = Xr[:, phi:phi + nper * NPS]
    X[:, :seg.shape[1]] = seg
    return X, dict(sync=sync, phi=phi, mf=best)


def periods(X, nps=NPS):
    """(64, nper, nps) view of aligned periods."""
    nper = X.shape[1] // nps
    return X.reshape(X.shape[0], nper, nps)


def groups(top):
    p = f'{ROOT}/{top}'
    out = []
    for d in sorted(os.listdir(p)):
        if os.path.isdir(f'{p}/{d}'):
            out.append((d, len(glob.glob(f'{p}/{d}/*.dat'))))
    return out
