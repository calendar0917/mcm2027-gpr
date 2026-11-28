"""Positive/negative control for the cross-shot coherence metric.

Inject a synthetic plane at 1.90 m into the real 33 wall shots twice: once phase-stable
over shots, once with an independent random phase per shot.  A metric that deserves the
name must return ~+15 dB in the first case and ~0 dB in the second.
"""
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
import geo_att3 as G

C0, FS = 3e8, 4e9
bA = np.sqrt((G.LOC_X - G.LOC_X[G.TX_CH]) ** 2 + (G.LOC_Z - G.LOC_Z[G.TX_CH]) ** 2)
BAND = (1.80, 2.00)
YINJ = 1.90


def prof(Z, ys):
    N = Z.shape[0]
    P = np.zeros((N, len(ys)), complex)
    for i, y in enumerate(ys):
        tau = np.sqrt(bA ** 2 + 4 * y ** 2) / C0
        idx = tau * FS
        i0 = np.floor(idx).astype(int) % 4000
        fr = idx - np.floor(idx)
        v = Z[:, np.arange(64), i0] * (1 - fr) + Z[:, np.arange(64), (i0 + 1) % 4000] * fr
        P[:, i] = v[:, G.KEEP].sum(axis=1)
    return P


def metrics(P, ys, lo, hi):
    m = (ys >= lo) & (ys <= hi)
    S = P.mean(axis=0); single = np.abs(P[:, m])
    fs_, fc = float(np.median(single)), float(np.median(np.abs(S[m])))
    ps, pc = float(np.mean(single.max(axis=1))), float(np.max(np.abs(S[m])))
    return dict(gain_floor_db=round(20 * np.log10(fc / fs_), 2),
                gain_peak_db=round(20 * np.log10(pc / ps), 2),
                net_db=round(20 * np.log10(pc / ps) - 20 * np.log10(fc / fs_), 2),
                phasor=round(float(np.abs(P[:, m][:, int(np.argmax(np.abs(S[m])))].mean())
                                   / np.abs(P[:, m][:, int(np.argmax(np.abs(S[m])))].mean())), 3))


def main():
    Z = np.load('scratch/q25_z33.npy')
    N = Z.shape[0]
    pk = np.abs(Z[np.arange(N)[:, None], np.arange(64)[None, :],
                  np.argmax(np.abs(Z[:, :, :20]), axis=2)])
    Z = Z / np.where(pk > 0, pk, 1)[:, :, None]
    ys = np.arange(1.60, 2.20, 0.005)
    base = prof(Z, ys)
    out = {'band': BAND, 'y_inj': YINJ}
    i0 = int(np.argmin(np.abs(ys - YINJ)))
    lev = 0.20 * 63            # 20 % of one direct wave, summed over 63 channels
    rng = np.random.default_rng(7)
    for tag, ph in (('stable', np.zeros(N)), ('random', rng.uniform(0, 2 * np.pi, N))):
        P = base.copy()
        P[:, i0] += lev * np.exp(1j * ph)
        out[tag] = metrics(P, ys, *BAND)
        print(tag, out[tag], flush=True)
    out['base'] = metrics(base, ys, *BAND)
    print('base', out['base'], flush=True)
    json.dump(out, open('notes/q26-cohgain-ctrl.json', 'w'), indent=1)


main()
