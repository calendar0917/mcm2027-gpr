"""Synthetic-injection self-check of the whole chain (W17 item 1).

Base: a real empty-field record -> keeps the real direct wave, the real room
reflection and the real 4.25 ns ripple.  We ADD a synthetic plane-wall echo built
from the SAME digital LFM the task specifies (0.3-1.7 GHz, Tp = 1 us, Hamming, real;
at fs = 4 GHz the 2nd-Nyquist RF 3.7 -> 2.3 GHz aliases exactly onto that waveform)
and the real 8x16 geometry:

    tau_i(d) = sqrt(dx_i^2 + dz_i^2 + 4 d^2) / c ,   dx_i = x_i - x_Tx , dz_i = z_i - z_Tx

the exact specular delay of a plane parallel to xOz at perpendicular distance d.
The transmit is 100 % duty cycle (Tp = 1 us = 4000 samples = the record period), so
the echo is written into every period.

The level is swept in the *raw* domain and reported as the measured compressed level
relative to each channel's direct-wave compressed peak (that is the only physically
meaningful ratio).  Chain variants:
  V0  sum |z|                                         (current estimator, no suppression)
  V1  normalise + empty-baseline subtraction
  V2  normalise + time gate (blank lag < 10 samples = y < 0.375 m), no baseline
  V3  gate + baseline subtraction
"""
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
import att3_pipe as ap, geo_att3 as G
from gload import load_group, groups, ref_lfm, NPS
from q1suppress import normalised, empty_baseline

C0, FS = 3e8, 4e9
dxA = G.LOC_X - G.LOC_X[G.TX_CH]
dzA = G.LOC_Z - G.LOC_Z[G.TX_CH]
NG = 10
KEEP = np.nonzero(G.KEEP)[0]


def shifted_lfm(tau_ns):
    s = ref_lfm(NPS)
    f = np.fft.rfftfreq(NPS, 1 / FS)
    return np.fft.irfft(np.fft.rfft(s) * np.exp(-2j * np.pi * f * tau_ns * 1e-9), NPS)


def echo_unit(d, nper=3):
    """raw-domain (64, nper*NPS) plane echo at amplitude A=30000 (no scaling)."""
    tau_ns = np.sqrt(dxA ** 2 + dzA ** 2 + 4 * d ** 2) / C0 * 1e9
    L = np.zeros((64, NPS))
    for i in range(64):
        L[i] = shifted_lfm(tau_ns[i])
    return np.tile(L, (1, nper)), tau_ns


def dpeak(z):
    return np.argmax(np.abs(z[:, :20]), axis=1)


def norm_gate(z, base=None, gate=True):
    pk = z[np.arange(64), dpeak(z)]
    pk = np.where(np.abs(pk) > 0, pk, 1)
    q = z / pk[:, None]
    if base is not None:
        q = q - base
    if gate:
        q = q.copy()
        q[:, :NG] = 0
    return q


def plane_profile(q, ys):
    out = np.zeros(len(ys))
    for k, y in enumerate(ys):
        tau = np.sqrt(dxA ** 2 + dzA ** 2 + (2 * y) ** 2) / C0
        idx = tau * FS
        i0 = np.floor(idx).astype(int) % NPS
        fr = idx - np.floor(idx)
        v = q[np.arange(64), i0] * (1 - fr) + q[np.arange(64), (i0 + 1) % NPS] * fr
        out[k] = np.abs(v[G.KEEP]).sum()
    return out


def find_peaks(ys, r, thr=0.15, minsep=0.04):
    r = r / r.max()
    idx = [i for i in range(2, len(r) - 2)
           if r[i] >= r[i - 1] and r[i] >= r[i + 1] and r[i] > thr]
    out = sorted([[float(ys[i]), float(r[i])] for i in idx], key=lambda q: -q[1])
    keep = []
    for q in out:
        if all(abs(q[0] - p[0]) > minsep for p in keep):
            keep.append(q)
    return sorted(keep)


def width(ys, r, y0, frac=0.5):
    r = r / r.max()
    i = int(np.argmin(np.abs(ys - y0)))
    h = r[i] * frac
    L = i
    while L > 0 and r[L] > h:
        L -= 1
    R = i
    while R < len(r) - 1 and r[R] > h:
        R += 1
    return float(ys[R] - ys[L])


def main():
    out = {}
    ys = np.arange(0.30, 2.501, 0.01)
    base = empty_baseline()
    gs = [g for g, _ in groups('附件2-测距数据/空场数据')]
    Xb, _ = load_group('附件2-测距数据/空场数据', gs[0])
    z0 = ap.profiles(Xb)
    bacc = []
    for g in gs[1:]:
        X, _ = load_group('附件2-测距数据/空场数据', g)
        bacc.append(normalised(X))
    base_loo = np.median(np.stack(bacc), axis=0)
    dpk = np.median(np.abs(z0[np.arange(64), dpeak(z0)]))
    out['n_base_groups'] = len(gs)

    def variants(z):
        return dict(V0=plane_profile(z, ys),
                    V1=plane_profile(norm_gate(z, base_loo, False), ys),
                    V2=plane_profile(norm_gate(z, None, True), ys),
                    V3=plane_profile(norm_gate(z, base_loo, True), ys))

    # ---- real wall echo level, measured on the 20 known-distance groups -------
    rhos = []
    for g, _ in groups('附件2-测距数据/墙体数据'):
        d = float(g.split('-')[-1].replace('cm', '')) / 100
        X, _ = load_group('附件2-测距数据/墙体数据', g)
        q = norm_gate(normalised(X), base, False)
        tau = np.sqrt(dxA ** 2 + dzA ** 2 + (2 * d) ** 2) / C0 * FS
        i0 = np.floor(tau).astype(int)
        rhos.append(float(np.median(np.abs(q)[KEEP, i0[KEEP]])))
    out['real_wall_rho_db'] = round(20 * np.log10(float(np.median(rhos))), 1)
    print('measured REAL wall echo level vs direct: %.1f dB' % out['real_wall_rho_db'], flush=True)

    zE = {}
    for d in (0.50, 1.90):
        e, tau_ns = echo_unit(d)
        zE[d] = (ap.profiles(e), tau_ns)
        out[f'tau_ns_{d}'] = [round(float(t), 2) for t in tau_ns[[24, 25, 26, 28, 29, 30, 31]]]

    # raw level sweep: A x spec amplitude 30000
    sweep = {'+0dB': 1.0, '-6dB': 0.5, '-12dB': 0.25, '-18dB': 0.126,
             '-24dB': 0.063, '-30dB': 0.032, '-36dB': 0.016}
    cases = {}
    for d in (0.50, 1.90):
        zs, tau_ns = zE[d]
        i0 = np.round(tau_ns / 1e9 * FS).astype(int) % NPS
        for tag, A in sweep.items():
            ze = A * zs
            rho = float(np.median(np.abs(ze[np.arange(64), i0])) / dpk)
            z = z0 + ze
            prof = variants(z)
            rec = dict(d=d, A=A, rho_db=round(20 * np.log10(rho), 1))
            for v, r in prof.items():
                pk = find_peaks(ys, r)
                near = min(pk, key=lambda q: abs(q[0] - d))
                jt = int(np.argmin(np.abs(ys - d)))
                loc = float(r[max(0, jt - 6):jt + 7].max() / np.median(r))
                rec[v] = dict(peak=round(near[0], 2), err_cm=round((near[0] - d) * 100, 1),
                              w_cm=round(width(ys, r, near[0]) * 100), snr_db=round(20 * np.log10(loc), 1),
                              is_global=bool(abs(r.max() - r[int(np.argmin(abs(ys - near[0])))]) < 1e-9))
            cases[f'{d:.2f}_{tag}'] = rec
            print(f'{d:.2f} {tag:>5s} rho={rec["rho_db"]:6.1f}dB  ' +
                  '  '.join(f'{v}:{rec[v]["peak"]:.2f}/{rec[v]["err_cm"]:+.0f}cm/{rec[v]["w_cm"]:.0f}cm'
                            for v in ('V0', 'V1', 'V2', 'V3')), flush=True)
    out['cases'] = cases

    # ---- both walls at once --------------------------------------------------
    e1, _ = echo_unit(0.50); e2, _ = echo_unit(1.90)
    z = z0 + ap.profiles(e1) * 0.126 + ap.profiles(e2) * 0.063
    prof = variants(z)
    both = {}
    for v, r in prof.items():
        pk = find_peaks(ys, r)
        both[v] = dict(peaks=[[round(q[0], 2), round(q[1], 2)] for q in pk[:6]],
                       nearest50=round(min(pk, key=lambda q: abs(q[0] - .5))[0], 2),
                       nearest190=round(min(pk, key=lambda q: abs(q[0] - 1.9))[0], 2),
                       w50=round(width(ys, r, .5) * 100), w190=round(width(ys, r, 1.9) * 100))
        print('BOTH', v, json.dumps(both[v]), flush=True)
    out['both'] = both
    json.dump(out, open('notes/q25-inject.json', 'w'), indent=1)


main()
