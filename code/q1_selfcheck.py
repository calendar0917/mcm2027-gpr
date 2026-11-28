"""Self-check of the calibrated complex chain (requested by the Q2 review).

(a) inter-channel coherence inside the direct-wave window, before and after
    the explicit frequency-domain correction C_i(f);
(b) coherent vs incoherent integration gain over the carry channels
    (63 in 附件2, 16x33 = 528 in the SAR case 附件3).
"""
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
from gload import load_group, groups, ref_lfm, FS, NPS
from scipy.signal import hilbert
from calcomp import calibrate, response, apply_cal, trace

KEEP = np.ones(64, bool); KEEP[27] = False     # ch 27 is the transmitter


def comp(x):
    s = ref_lfm(NPS)
    p = np.fft.irfft(np.fft.rfft(x, NPS, axis=-1) * np.conj(np.fft.rfft(s, NPS))[None, :], NPS, axis=-1)
    return hilbert(p, axis=-1)


def _aligned(z, w=200, nps=NPS):
    """Roll every channel so its own direct-wave peak lies at sample 0 (mod nps)."""
    z = z[KEEP]
    sh = [int(np.argmax(np.abs(z[i]))) for i in range(z.shape[0])]
    return np.stack([np.roll(z[i], -s) for i, s in enumerate(sh)])


def _win(v, w):
    """+-w samples around 0, wrapped modulo the record."""
    idx = (np.arange(-w, w)[None, :] + np.arange(1)[:, None]) % NPS
    return v[:, idx[0]]


def coherence(z, w=60):
    v = _aligned(z)
    seg = _win(v, w)
    return float(np.abs(seg.sum(0)).mean() / np.abs(seg).sum(0).mean())


def gain_cvi(z, w=20):
    v = _aligned(z)
    seg = _win(v, w)
    coh = np.abs(seg.sum(0)).mean()
    inc = np.abs(seg).sum(0).mean()
    return float(20 * np.log10(coh / inc * v.shape[0]))


def main():
    tab = calibrate(); C = response(tab)
    o = {}
    rows = []
    for top, gs in [('附件2-测距数据/空场数据', None), ('附件2-测距数据/墙体数据', None)]:
        for g, _ in groups(top):
            x = trace(load_group(top, g)[0])
            zr = comp(x)
            zc = comp(apply_cal(x, C))
            rows.append(dict(group=g, scene=top.split('/')[-1],
                             coh_raw=coherence(zr), coh_cal=coherence(zc),
                             gain_raw=gain_cvi(zr), gain_cal=gain_cvi(zc)))
    o['per_group'] = rows
    for k in ['coh_raw', 'coh_cal', 'gain_raw', 'gain_cal']:
        v = np.array([r[k] for r in rows])
        o[k + '_median'] = float(np.median(v))
        o[k + '_min'] = float(v.min()); o[k + '_max'] = float(v.max())
    json.dump(o, open('notes/q1-selfcheck.json', 'w'), indent=1)
    for k in ['coh_raw', 'coh_cal', 'gain_raw', 'gain_cal']:
        print('%-9s median %.3f  [%.3f, %.3f]' % (k, o[k + '_median'], o[k + '_min'], o[k + '_max']))
    print('theoretical 63-ch gain %.1f dB, 528-ch %.1f dB' %
          (20 * np.log10(63), 20 * np.log10(528)))


if __name__ == '__main__':
    main()
