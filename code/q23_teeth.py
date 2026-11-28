"""Chase the 0.635 m comb.  (a) do the teeth exist in the 20 known-distance groups, is the
spacing constant, do they move with the true distance?  (b) same for the empty field.
(c) the ripple period in the spectrum -> equivalent extra path length."""
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
import att3_pipe as ap, geo_att3 as G
from gload import load_group, groups

C0, FS = 3e8, 4e9


def teeth(zc, lo=1.5e-9, hi=14e-9, rel=0.12):
    a = np.abs(zc)
    n0, n1 = int(lo * FS), int(hi * FS)
    seg = a[n0:n1]
    idx = [i for i in range(1, len(seg) - 1)
           if seg[i] >= seg[i - 1] and seg[i] >= seg[i + 1] and seg[i] > rel * seg.max()]
    idx = sorted(idx, key=lambda i: seg[i], reverse=True)[:8]
    idx = sorted(idx)
    return [(n0 + i) / FS * 1e9 for i in idx], seg.max()


def comb_stats(peaks_ns):
    d = np.diff(peaks_ns)
    d = d[(d > 1.0) & (d < 6.0)]
    if len(d) == 0:
        return None, None
    return float(np.median(d)), float(np.std(d))


def spectrum_ripple(zc, lo=0.35e9, hi=1.65e9):
    S = np.abs(np.fft.rfft(np.abs(zc), 4000))
    f = np.fft.rfftfreq(4000, 1 / FS)
    m = (f > lo) & (f < hi)
    s = S[m]
    s = s - s.mean()
    sp = np.abs(np.fft.rfft(s, 8192))
    fr = np.fft.rfftfreq(8192, (f[1] - f[0]))
    k = int(np.argmax(sp[1:])) + 1
    return float(fr[k]), float(fr[k]) and float(C0 / fr[k])


def main():
    out = {}
    for label, top in (('range', '附件2-测距数据/墙体数据'), ('empty', '附件2-测距数据/空场数据')):
        rows = []
        for g, t in groups(top):
            X, _ = load_group(top, g)
            z = ap.profiles(X)
            ch = 24
            pk, _ = teeth(z[ch])
            sp, _ = comb_stats(pk)
            rows.append(dict(g=g, true_cm=(float(g.split('data')[-1].split('cm')[0].split('-')[-1])
                                            if label == 'range' else None),
                             peaks_ns=[round(v, 2) for v in pk], spacing_ns=None if sp is None else round(sp, 2)))
            print(label, g, rows[-1]['peaks_ns'], rows[-1]['spacing_ns'], flush=True)
        out[label] = rows
    # spectrum ripple on one strong channel
    X, _ = load_group('附件2-测距数据/空场数据', groups('附件2-测距数据/空场数据')[0][0])
    z = ap.profiles(X)
    dpath, dfr = spectrum_ripple(z[24])
    out['ripple'] = dict(period_hz=round(dfr, 1), extra_path_m=None if not dfr else round(dpath, 3))
    print('ripple', out['ripple'])
    # spacing summary
    for label in ('range', 'empty'):
        sp = [r['spacing_ns'] for r in out[label] if r['spacing_ns']]
        if sp:
            out[label + '_spacing_ns_median'] = round(float(np.median(sp)), 2)
            out[label + '_spacing_m_two_way'] = round(float(np.median(sp)) * 1e-9 * C0 / 2, 4)
    print({k: v for k, v in out.items() if k.endswith(('median', 'two_way'))})
    json.dump(out, open('notes/q23-teeth.json', 'w'), indent=1)


main()
