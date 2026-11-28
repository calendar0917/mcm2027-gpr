"""(1) Lateral extent of the 1.23-1.31 m ridge in the empty field (real wall = flat across all
x; ripple/sidelobe = short or column-dependent).
(2) Envelope-domain empty-baseline subtraction applied to the 33-shot wall scene.
(3) Reverberation period from the autocorrelation of the compressed trace."""
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
import envmig, geo_att3 as G
import att3_pipe as ap
from gload import load_group, groups
from gload3 import tags, load_shot

C0, FS = 3e8, 4e9
XS = np.arange(-20, 141, 1) / 100.0
YS = np.arange(10, 261, 1) / 100.0


def depth_profile(zs, ys=YS):
    P = np.column_stack([G.LOC_X, G.LOC_Z])
    T0 = np.array(G.tx_local())
    DX, DZ = P[:, 0] - T0[0], P[:, 1] - T0[1]
    out = np.zeros(len(ys))
    for k, y in enumerate(ys):
        tau = np.sqrt(DX ** 2 + DZ ** 2 + (2 * y) ** 2) / C0
        idx = tau * FS
        i0 = np.floor(idx).astype(int) % 4000
        fr = idx - np.floor(idx)
        acc = 0.0
        for z in zs:
            v = z[np.arange(64), i0] * (1 - fr) + z[np.arange(64), (i0 + 1) % 4000] * fr
            acc = acc + np.abs(v[G.KEEP]).sum()
        out[k] = acc
    return out


def ripple(zc):
    a = np.abs(zc)
    a = a - a.mean()
    ac = np.correlate(a, a, 'full')[len(a) - 1:]
    ac /= ac[0]
    n = int(12e-9 * FS)
    idx = [i for i in range(8, n) if ac[i] > ac[i - 1] and ac[i] > ac[i + 1]]
    idx = sorted(idx, key=lambda i: -ac[i])[:5]
    return [[round(i / FS * 1e9, 2), round(float(ac[i]), 3)] for i in sorted(idx)]


def main():
    out = {}
    # (1) empty field 2-D section
    empt = []
    for g, t in groups('附件2-测距数据/空场数据'):
        X, _ = load_group('附件2-测距数据/空场数据', g)
        z = ap.profiles(X)
        empt.append(envmig.shot_section(z, XS, YS, row=4, sx=0.0))
    E = np.mean(empt, axis=0)
    np.save('scratch/q23_empty_section.npy', E)
    R = E / E.max()
    band = (YS >= 1.15) & (YS <= 1.40)
    amp = R[band].max(axis=0)                      # per-column band amplitude
    yy = YS[band][np.argmax(R[band], axis=0)]      # per-column peak depth
    strong = amp > 0.5 * amp.max()
    out['empty_ridge'] = dict(
        band_cm=[115, 140], n_cols=len(XS), n_cols_above_half=int(strong.sum()),
        frac_cols=round(float(strong.mean()), 3),
        depth_median_cm=round(float(np.median(yy[strong]) * 100), 1),
        depth_std_cm=round(float(np.std(yy[strong]) * 100), 1),
        depth_range_cm=[round(float(yy[strong].min() * 100), 1), round(float(yy[strong].max() * 100), 1)],
        amp_rel_median=round(float(np.median(amp)), 3),
        amp_rel_min=round(float(amp.min()), 3), amp_rel_max=round(float(amp.max()), 3))
    print('empty ridge', out['empty_ridge'], flush=True)
    # (3) ripple on an empty-field channel
    X, _ = load_group('附件2-测距数据/空场数据', groups('附件2-测距数据/空场数据')[0][0])
    z = ap.profiles(X)
    out['ripple_ch24'] = ripple(z[24])
    out['ripple_ch8'] = ripple(z[8])
    print('ripple', out['ripple_ch24'], out['ripple_ch8'], flush=True)
    # (2) wall scene minus empty baseline
    T = tags('wall')
    zs = [ap.load_shot_z('wall', t) for t in T]
    w = depth_profile(zs)
    np.save('scratch/q23_wall_env_prof.npy', w)
    np.save('scratch/q23_ys_prof.npy', YS)
    e = depth_profile([ap.profiles(load_group('附件2-测距数据/空场数据', g)[0])
                       for g, _ in groups('附件2-测距数据/空场数据')])
    np.save('scratch/q23_empty_env_prof.npy', e)
    rw, re_ = w / w.max(), e / e.max()
    d = rw - re_
    pk = envmig.local_maxima(YS, d / d.max(), thr=0.15)
    out['wall_minus_empty_peaks'] = [[round(float(p[0] * 100), 1), round(float(p[1]), 3),
                                      round(float(envmig.width_at(YS, d / d.max(), p[0]) * 100), 1)]
                                     for p in pk[:10]]
    out['wall_peaks'] = [[round(float(p[0] * 100), 1), round(float(p[1]), 3)] for p in
                         envmig.local_maxima(YS, rw, thr=0.25)[:10]]
    out['empty_peaks'] = [[round(float(p[0] * 100), 1), round(float(p[1]), 3)] for p in
                          envmig.local_maxima(YS, re_, thr=0.25)[:10]]
    print('wall', out['wall_peaks'], flush=True)
    print('empty', out['empty_peaks'], flush=True)
    print('diff', out['wall_minus_empty_peaks'], flush=True)
    json.dump(out, open('notes/q23-ridge.json', 'w'), indent=1)


main()
