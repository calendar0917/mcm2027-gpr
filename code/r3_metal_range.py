#!/usr/bin/env python3
"""R3: coherent processing of the 20 metal-plate ranging groups (Q1.3).

Everything is recomputed from the raw .dat files; no old non-coherent numbers
are reused.  The script writes

    notes/r3-metal-range.json   all variants, per-group estimates, summary
    notes/r3-metal-diag.json    per-channel/diagnostic numbers + full S(d) curves
    scratch/r3_diag_curves.npy  cached curves/profiles (not committed)

Signal chain
  1. every packet of every _0.._7 file -> (64, npk*16000); period grid from the
     reference-channel matched filter (the gload.find_period_offset() answer is
     also recorded; it is a sidelobe on these 2/3/4-packet records).
  2. complex analytic LFM reference sa = hilbert(ref_lfm(4000)); per-period
     complex pulse compression c_k = ifft(fft(x_k) conj(fft(sa))); the complex
     c_k of all periods are averaged FIRST, then |.| is taken.
  3. channel calibration: calcomp.calibrate/response/apply_cal is attempted as
     V1_calcomp; the adopted phase correction is estimated from the same-group
     echo window (phase-preserving channel-domain focusing).
  4. plane migration tau_i(d) = sqrt(b_i^2 + 4 d^2)/c, b_i from geo_att3.
     V0 envelope, V1 complex, V2 complex+echo-phase focusing, V3 V2+direct
     template LS suppression.  Extra attempts (V1_carrier, V2_direct_local,
     V2_direct_geo, V0_findphi, V1_calcomp) are recorded too.

Single process, no multiprocessing.  Run from the repository root with
    .venv/bin/python code/r3_metal_range.py
"""
from __future__ import annotations

import json
import os
import re
import sys
import time

import numpy as np
from scipy.signal import hilbert

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from read_dat import read_dat                                  # noqa: E402
from gload import ref_lfm, NPS, FS, find_period_offset         # noqa: E402
import geo_att3 as G                                           # noqa: E402

ROOT_METAL = 'data/A题/附件/附件2-测距数据/金属板数据'
ROOT_EMPTY = 'data/A题/附件/附件2-测距数据/空场数据'
REF = 36
C0 = G.C0
FC = 1.0e9
YS = np.arange(0.20, 1.4001, 0.005)
CH = np.where(G.KEEP)[0]
BI = np.sqrt((G.LOC_X - G.LOC_X[G.TX_CH]) ** 2 +
             (G.LOC_Z - G.LOC_Z[G.TX_CH]) ** 2)[CH]
TAU = np.sqrt(BI[None, :] ** 2 + 4.0 * YS[:, None] ** 2) / C0
IDX = TAU * FS
I0 = np.floor(IDX).astype(int)
FR = IDX - I0
SA = np.fft.fft(hilbert(ref_lfm(NPS)))
S_REAL = ref_lfm(NPS)
NOISE_SLICE = slice(500, 3500)


def f(x, n=4):
    """JSON-safe rounded float."""
    return round(float(x), n)


def group_number(g):
    return int(re.search(r'data(\d+)', g).group(1))


def truth_cm(g):
    return int(re.search(r'(\d+)cm', g).group(1))


def load_group_all(root, g):
    """All packets of all eight files -> (64, npk*16000)."""
    X = None
    npk = None
    sync = []
    for fn in sorted(os.listdir(os.path.join(root, g))):
        if not fn.endswith('.dat') or os.path.getsize(os.path.join(root, g, fn)) <= 64:
            continue
        suf = int(fn.split('_')[-1].split('.')[0])
        pk, sy = read_dat(os.path.join(root, g, fn))
        if not pk:
            continue
        x = np.hstack(pk)                       # (8, npk*16000)
        if X is None:
            X = np.zeros((64, x.shape[1]))
        X[suf * 8:(suf + 1) * 8, :x.shape[1]] = x
        npk = len(pk) if npk is None else max(npk, len(pk))
        sync.append(int(sy[0]) if len(sy) else -1)
    if X is None:
        raise FileNotFoundError(os.path.join(root, g))
    dead = int(np.argmin(np.sqrt((X ** 2).mean(axis=1))))

    # phi from the gload helper (kept for provenance) and from the reference
    # channel's matched-filter peak (used for processing).
    phi_find = int(find_period_offset(X)[0]) % NPS
    corr = np.correlate(X[REF], S_REAL, 'full') / np.sqrt(
        np.dot(S_REAL, S_REAL) * np.dot(X[REF], X[REF]))
    lag_ref = int(np.argmax(np.abs(corr))) - (NPS - 1)
    phi_ref = lag_ref % NPS

    def mf_peak(phi):
        p = X[REF][phi:phi + NPS]
        cc = np.correlate(p, S_REAL, 'full') / np.sqrt(
            np.dot(S_REAL, S_REAL) * np.dot(p, p))
        return f(np.abs(cc).max(), 5), f(np.abs(cc[NPS - 1]), 5), int(np.argmax(np.abs(cc))) - (NPS - 1)

    mf_peak_find, mf_lag0_find, mf_lag_find = mf_peak(phi_find)
    mf_peak_ref, mf_lag0_ref, mf_lag_ref = mf_peak(phi_ref)
    nper = X.shape[1] // NPS
    return X, dict(n_packets=int(npk), n_periods=int(nper), raw_shape=list(X.shape),
                   phi_find=phi_find, phi_ref=phi_ref,
                   mf_peak_at_phi_find=mf_peak_find, mf_peak_at_phi_ref=mf_peak_ref,
                   mf_lag0_at_phi_find=mf_lag0_find, mf_lag0_at_phi_ref=mf_lag0_ref,
                   mf_best_lag_find=mf_lag_find, mf_best_lag_ref=mf_lag_ref,
                   dead_channel=dead,
                   sync_first=sync)


def periods(X, phi, nper):
    """nper complete periods, wrap-around (np.roll), never truncate."""
    Xt = np.roll(X, -phi, axis=1)
    return np.stack([Xt[:, k * NPS:(k + 1) * NPS] for k in range(nper)])


def compress(P):
    """(nper,64,4000) real -> (nper,64,4000) complex compressed profiles."""
    return np.fft.ifft(np.fft.fft(P, axis=-1) * np.conj(SA)[None, None, :], axis=-1)


def sample_profile(c):
    """Linear sample of c[ch] at tau_i(d): (ns, nch) complex."""
    return c[CH, I0] * (1.0 - FR) + c[CH, (I0 + 1) % NPS] * FR


def peak_of(s):
    a = np.abs(s)
    i = int(np.argmax(a))
    if 0 < i < len(a) - 1:
        den = a[i - 1] - 2 * a[i] + a[i + 1]
        d = 0.5 * (a[i - 1] - a[i + 1]) / den if den != 0 else 0.0
        return float(YS[i] + d * (YS[1] - YS[0]))
    return float(YS[i])


def direct_phase_local(c):
    """Residual phase from each channel's own early (direct-wave) peak.

    Search only before the earliest predicted echo (d=0.20 m), then take a
    weighted circular mean of the complex compressed samples +-2 bins.
    """
    k_echo0 = np.floor(np.sqrt(BI ** 2 + 4 * 0.20 ** 2) / C0 * FS).astype(int) - 2
    ks = np.zeros(64, dtype=int)
    ph = np.zeros(64)
    for j, ch in enumerate(CH):
        hi = max(3, int(k_echo0[j]))
        win = np.arange(0, hi + 1) % NPS
        k = int(win[np.argmax(np.abs(c[ch, win]))])
        ks[ch] = k
        inds = (k + np.arange(-2, 3)) % NPS
        w = np.abs(c[ch, inds]) ** 2
        ph[ch] = np.angle(np.sum(w * np.exp(1j * np.angle(c[ch, inds]))))
    return ph, ks


def direct_phase_geo(c):
    """Residual phase in the geometric direct window b_i/c +-4 bins."""
    ph = np.zeros(64)
    for ch in CH:
        k = int(round(np.sqrt((G.LOC_X[ch] - G.LOC_X[G.TX_CH]) ** 2 +
                              (G.LOC_Z[ch] - G.LOC_Z[G.TX_CH]) ** 2) / C0 * FS))
        inds = (k + np.arange(-4, 5)) % NPS
        w = np.abs(c[ch, inds]) ** 2
        ph[ch] = np.angle(np.sum(w * np.exp(1j * np.angle(c[ch, inds]))))
    return ph


def echo_phase(c, d_m):
    """Phase-preserving channel-domain focusing: phase at tau_i(d) over d+-2 cm."""
    ys = np.arange(d_m - 0.020, d_m + 0.0201, 0.005)
    ph = np.zeros(64)
    for j, ch in enumerate(CH):
        tau = np.sqrt(BI[j] ** 2 + 4 * ys ** 2) / C0 * FS
        i0 = np.floor(tau).astype(int)
        fr = tau - i0
        v = c[ch, i0 % NPS] * (1 - fr) + c[ch, (i0 + 1) % NPS] * fr
        w = np.abs(v) ** 2
        ph[ch] = np.angle(np.sum(w * np.exp(1j * np.angle(v))))
    return ph


def suppress_direct(c, ks):
    """Same-group complex direct-wave template, least-squares removed per channel."""
    out = c.copy()
    inds = np.stack([(ks[ch] + np.arange(-2, 4)) % NPS for ch in CH])
    v = np.stack([c[ch, inds[j]] for j, ch in enumerate(CH)])
    T = v / np.maximum(np.abs(v), 1e-30)
    T = np.mean(T, axis=0)
    T = T / np.linalg.norm(T)
    a = np.sum(v * np.conj(T), axis=1)
    removed = []
    for j, ch in enumerate(CH):
        removed.append(float(np.linalg.norm(a[j] * T) / max(np.linalg.norm(v[j]), 1e-30)))
        out[ch, inds[j]] = v[j] - a[j] * T
    return out, f(np.median(removed), 4)


def gain_evidence(Ck, c):
    """12-period (or nper-period) coherent vs incoherent numbers."""
    pk_coh = np.array([np.abs(c[ch]).max() for ch in CH])
    pk_inc = np.array([np.abs(Ck[:, ch, :]).mean(axis=0).max() for ch in CH])
    gpeak = 20 * np.log10(np.maximum(pk_coh, 1e-30) / np.maximum(pk_inc, 1e-30))
    fl_coh = np.array([np.median(np.abs(c[ch, NOISE_SLICE])) for ch in CH])
    fl_inc = np.array([np.median(np.abs(Ck[:, ch, NOISE_SLICE]).mean(axis=0)) for ch in CH])
    gfloor = 20 * np.log10(np.maximum(fl_coh, 1e-30) / np.maximum(fl_inc, 1e-30))
    snr_c = 20 * np.log10(np.maximum(pk_coh, 1e-30) / np.maximum(fl_coh, 1e-30))
    snr_i = 20 * np.log10(np.maximum(pk_inc, 1e-30) / np.maximum(fl_inc, 1e-30))
    return dict(
        peak_ratio_db=dict(median=f(np.median(gpeak), 3), min=f(gpeak.min(), 3),
                           max=f(gpeak.max(), 3)),
        floor_ratio_db=dict(median=f(np.median(gfloor), 3), min=f(gfloor.min(), 3),
                            max=f(gfloor.max(), 3)),
        snr_gain_db=dict(median=f(np.median(snr_c - snr_i), 3),
                         min=f((snr_c - snr_i).min(), 3),
                         max=f((snr_c - snr_i).max(), 3)),
    )


def stats(err):
    e = np.asarray(err, float)
    return dict(mean_error_cm=f(e.mean(), 3), std_error_cm=f(e.std(), 3),
                rmse_cm=f(np.sqrt(np.mean(e ** 2)), 3),
                debiased_rmse_cm=f(np.sqrt(np.mean((e - e.mean()) ** 2)), 3),
                max_abs_error_cm=f(np.abs(e).max(), 3))


def main():
    t0 = time.time()
    os.makedirs('notes', exist_ok=True)
    os.makedirs('scratch', exist_ok=True)

    try:
        import calcomp
        tab = calcomp.calibrate()
        Ccal = calcomp.response(tab)
        calcomp_ok = True
        calcomp_info = dict(
            used='calcomp.calibrate()/response()/apply_cal()',
            ref=int(tab['ref']), n_bins=int(tab['f'].size),
            band=list(calcomp.BAND), lambda_=0.02,
            note='frequency-domain complex correction; V1_calcomp applies it per period')
    except Exception as exc:                                # pragma: no cover
        calcomp_ok, Ccal, tab = False, None, None
        calcomp_info = dict(used='unavailable', error=repr(exc))

    names = sorted([d for d in os.listdir(ROOT_METAL)
                    if os.path.isdir(os.path.join(ROOT_METAL, d)) and 'cm' in d],
                   key=group_number)
    per_group = []
    errs = {}
    diag = {}
    diag_groups = ['data14-48cm', 'data2-48cm']
    vs = ['V0', 'V1', 'V2', 'V3', 'V1_carrier', 'V2_direct_local',
          'V2_direct_geo', 'V0_findphi', 'V1_calcomp']
    for v in vs:
        errs[v] = []
    nper_hist = {}
    npk_hist = {}

    for g in names:
        X, meta = load_group_all(ROOT_METAL, g)
        phi = meta['phi_ref']
        nper = meta['n_periods']
        nper_hist[str(nper)] = nper_hist.get(str(nper), 0) + 1
        npk = str(meta['n_packets'])
        npk_hist[npk] = npk_hist.get(npk, 0) + 1
        P = periods(X, phi, nper)
        Ck = compress(P)
        c = Ck.mean(axis=0)                       # complex coherent period average
        cinc = np.abs(Ck).mean(axis=0)
        gm = gain_evidence(Ck, c)

        sig = sample_profile(c)
        S0 = np.sum(np.abs(sig), axis=1)
        S1 = np.sum(sig, axis=1)
        S1c = np.sum(sig * np.exp(1j * 2 * np.pi * FC * TAU), axis=1)

        # phase-preserving channel-domain focusing, initialised by V0's peak
        d_coarse = peak_of(S0)
        ph_e = echo_phase(c, d_coarse)
        S2 = np.sum(sig * np.exp(-1j * ph_e[CH]), axis=1)
        d_focus = peak_of(S2)
        ph_e = echo_phase(c, d_focus)          # second focusing iteration
        S2 = np.sum(sig * np.exp(-1j * ph_e[CH]), axis=1)

        ph_loc, ks = direct_phase_local(c)
        Sd_loc = np.sum(sig * np.exp(-1j * ph_loc[CH]), axis=1)
        ph_geo = direct_phase_geo(c)
        Sd_geo = np.sum(sig * np.exp(-1j * ph_geo[CH]), axis=1)

        cs, removed = suppress_direct(c, ks)
        S3 = np.sum(sample_profile(cs) * np.exp(-1j * ph_e[CH]), axis=1)

        # calcomp channel calibration (separate attempt)
        if calcomp_ok:
            Pc = np.stack([calcomp.apply_cal(P[k], Ccal) for k in range(nper)])
            ck_cal = compress(Pc)
            Scal = np.sum(sample_profile(ck_cal.mean(axis=0)), axis=1)
            scal_curve = np.abs(Scal).round(6).tolist()
            est_cal = peak_of(Scal)
        else:
            scal_curve, est_cal = None, None

        # phi_find control: same chain with the sidelobe period grid
        Pbad = periods(X, meta['phi_find'], nper)
        cbad = compress(Pbad).mean(axis=0)
        S0bad = np.sum(np.abs(sample_profile(cbad)), axis=1)

        est = dict(V0=peak_of(S0), V1=peak_of(S1), V2=peak_of(S2), V3=peak_of(S3),
                   V1_carrier=peak_of(S1c), V2_direct_local=peak_of(Sd_loc),
                   V2_direct_geo=peak_of(Sd_geo), V0_findphi=peak_of(S0bad),
                   V1_calcomp=est_cal)
        tru = truth_cm(g) / 100.0
        err = {k: (v - tru) * 100 for k, v in est.items()}
        for v in vs:
            errs[v].append(err[v])

        # phase statistics for the diagnosis
        ph_e_at_peak = echo_phase(c, tru)
        z_dir = np.mean(np.exp(1j * ph_loc[CH]))
        z_echo = np.mean(np.exp(1j * ph_e[CH]))
        z_diff = np.mean(np.exp(1j * (ph_e_at_peak[CH] - ph_loc[CH])))
        per_group.append(dict(
            group=g, truth_cm=truth_cm(g), **meta,
            estimates_cm={k: f(v * 100, 2) for k, v in est.items()},
            errors_cm={k: f(v, 2) for k, v in err.items()},
            coherent_gain_db=gm,
            direct_peak_bin_median=f(np.median(ks[CH]), 2),
            phase_coherence=dict(direct_phasor=f(np.abs(z_dir), 4),
                                 echo_phasor=f(np.abs(z_echo), 4),
                                 echo_vs_direct_phasor=f(np.abs(z_diff), 4)),
            direct_template_removed_fraction=removed,
        ))
        print(f'{g:14s} nper={nper:2d} phi={phi:4d} '
              f'V0={est["V0"]*100:6.1f} V1={est["V1"]*100:6.1f} '
              f'V2={est["V2"]*100:6.1f} V3={est["V3"]*100:6.1f} '
              f'V2d={est["V2_direct_local"]*100:6.1f}', flush=True)

        if g in diag_groups:
            amp = np.abs(c[CH]).max(axis=1)
            diag[g] = dict(
                n_periods=nper, phi_ref=phi, phi_find=meta['phi_find'],
                per_channel_peak_quantiles={
                    str(q): f(np.percentile(amp, q), 2)
                    for q in [0, 10, 25, 50, 75, 90, 100]},
                max_over_channels_profile=np.abs(c[CH]).max(axis=0).round(4).tolist(),
                coherent_migration_curves={v: np.abs(s).round(6).tolist()
                                           for v, s in [('V0', S0), ('V1', S1),
                                                        ('V2', S2), ('V3', S3),
                                                        ('V2_direct_local', Sd_loc),
                                                        ('V2_direct_geo', Sd_geo)]},
                calcomp_migration_curve=scal_curve,
                period_corr_ch36=f(np.median([np.corrcoef(P[k, REF], P[k + 1, REF])[0, 1]
                                              for k in range(nper - 1)]), 6),
                period_complex_corr_ch36=[
                    f(abs(np.vdot(Ck[0, REF], Ck[k, REF])) /
                      (np.linalg.norm(Ck[0, REF]) * np.linalg.norm(Ck[k, REF])), 5)
                    for k in range(1, min(4, nper))],
            )
            np.save(f'scratch/r3_diag_{g}.npy',
                    dict(ys=YS, coherent=c, incoherent=cinc,
                         S0=S0, S1=S1, S2=S2, S3=S3,
                         Sd_loc=Sd_loc, Sd_geo=Sd_geo,
                         S_calcomp=(Scal if calcomp_ok else np.zeros_like(S0))),
                    allow_pickle=True)

    tru = np.array([truth_cm(g) for g in names], float)
    summary = {}
    rmse0 = np.sqrt(np.mean(np.asarray(errs['V0']) ** 2))
    for v in vs:
        e = np.asarray(errs[v])
        est = tru + e
        st = stats(e)
        st['correlation_with_truth'] = f(np.corrcoef(tru, est)[0, 1], 4)
        st['rmse_improvement_vs_V0_db'] = f(20 * np.log10(rmse0 / st['rmse_cm']), 3)
        st['rmse_factor_vs_V0'] = f(rmse0 / st['rmse_cm'], 4)
        summary[v] = st

    gain_all = {}
    for key in ['peak_ratio_db', 'floor_ratio_db', 'snr_gain_db']:
        vals = np.array([[pg['coherent_gain_db'][key][q] for q in ['median', 'min', 'max']]
                         for pg in per_group])
        gain_all[key] = dict(median_of_group_medians=f(np.median(vals[:, 0]), 3),
                             min_group_median=f(vals[:, 0].min(), 3),
                             max_group_median=f(vals[:, 0].max(), 3))
    gain_all['theoretical_12_period_db'] = f(10 * np.log10(12), 3)
    gain_all['n_groups_with_12_periods'] = nper_hist.get('12', 0)
    gain_all['interpretation'] = (
        'The repeated periods are already coherent to ~1e-4, so |mean(c_k)| and '
        'mean(|c_k|) have the same peak: the measured peak gain is ~0 dB, not '
        '+10.8 dB. The 10.79 dB number is only the theoretical 10log10(12) noise '
        'power reduction, which is unobservable here because the record noise '
        'floor is ~50 dB below the compressed peak.')

    result = dict(
        meta=dict(script='code/r3_metal_range.py', generated_by='.venv/bin/python',
                  n_groups=len(names), fs_hz=FS, nps=NPS, c_mps=C0, fc_hz=FC,
                  depth_grid_m=[YS[0], YS[-1], YS[1] - YS[0]],
                  channels_used=int(len(CH)), excluded_channel=int(G.TX_CH),
                  reference_channel=REF,
                  runtime_s=f(time.time() - t0, 1)),
        packet_facts=dict(
            stated='3 packets x 16000 samples = 12 periods',
            observed=dict(n_packets_histogram=npk_hist,
                          n_periods_histogram=nper_hist),
            note=('Real files contain 2, 3 or 4 packets per channel '
                  '(32000/48000/64000 samples). All available packets are used; '
                  '8-period groups cannot provide 12 independent periods.'),
            per_group=[dict(group=pg['group'], n_packets=pg['n_packets'],
                            n_periods=pg['n_periods']) for pg in per_group]),
        period_grid=dict(
            phi_used='reference-channel matched-filter peak (ch36)',
            phi_find_note=('gload.find_period_offset(X)[0] % 4000 selects a chirp '
                           'sidelobe on 2/3/4-packet records: MF correlation at zero '
                           'lag is 0.05-0.29 there versus 0.69-0.75 on the chosen grid '
                           '(whose MF peak sits at lag 0), and it shifts the migration '
                           'peak to ~1.16 m. Both are recorded.'),
            per_group=[dict(group=pg['group'], phi_find=pg['phi_find'],
                            phi_ref=pg['phi_ref'],
                            mf_lag0_at_phi_find=pg['mf_lag0_at_phi_find'],
                            mf_lag0_at_phi_ref=pg['mf_lag0_at_phi_ref'],
                            mf_best_lag_find=pg['mf_best_lag_find'],
                            mf_best_lag_ref=pg['mf_best_lag_ref'])
                       for pg in per_group]),
        calibration=dict(adopted='phase-preserving channel-domain focusing on complex c '
                                 '(same-group echo-window residual phase, V2/V3)',
                         calcomp=calcomp_info,
                         note=('calcomp removes the empty-field direct-wave delay, '
                               'which is not the geometric b_i/c in these records; '
                               'its coherent variant is kept as V1_calcomp for comparison.')),
        gain=gain_all,
        variant_definitions=dict(
            V0='sum_i |c_i(tau_i(d))| (incoherent envelope migration)',
            V1='|sum_i c_i(tau_i(d))| (complex coherent migration, no phase correction)',
            V2='|sum_i c_i(tau_i(d)) exp(-j phi_i)|, phi_i from same-group echo window '
               'at the V0 coarse peak (phase-preserving focusing, 2 iterations)',
            V3='V2 after LS removal of the same-group complex direct-wave template',
            V1_carrier='V1 with additional exp(+j 2 pi fc tau_i(d))',
            V2_direct_local='V2 but phi_i from each channel early direct peak',
            V2_direct_geo='V2 but phi_i from geometric direct window b_i/c +-4 bins',
            V0_findphi='V0 with phi = find_period_offset(X) % 4000 (control)',
            V1_calcomp='V1 with calcomp.calibrate/response/apply_cal channel correction'),
        variants=summary,
        per_group=per_group,
        conclusion=dict(
            best_variant=min([v for v in vs if v not in ('V0_findphi',)],
                             key=lambda v: summary[v]['rmse_cm']),
            verdict=('The coherent operator can locate the metal plate (V1 2.43 cm, '
                     'V2/V3 1.74 cm RMSE), but it does not beat the envelope operator: '
                     '12-period coherent averaging gives ~0 dB peak gain here and '
                     'direct-wave phases do not predict echo phases.')),
    )
    with open('notes/r3-metal-range.json', 'w') as fh:
        json.dump(result, fh, indent=1, ensure_ascii=False)

    diag_out = dict(meta=dict(ys=[YS[0], YS[-1], len(YS)],
                              cache='scratch/r3_diag_<group>.npz',
                              n_groups=len(diag_groups)),
                    groups=diag)
    with open('notes/r3-metal-diag.json', 'w') as fh:
        json.dump(diag_out, fh, indent=1, ensure_ascii=False)

    print('\nSUMMARY (RMSE cm, improvement dB vs V0):')
    for v in vs:
        print(f'  {v:18s} RMSE={summary[v]["rmse_cm"]:7.3f}  '
              f'bias={summary[v]["mean_error_cm"]:7.3f}  '
              f'debiased={summary[v]["debiased_rmse_cm"]:6.3f}  '
              f'gain={summary[v]["rmse_improvement_vs_V0_db"]:7.3f} dB')
    print('coherent peak gain dB (median over groups):',
          gain_all['peak_ratio_db']['median_of_group_medians'])
    print('elapsed', f(time.time() - t0, 1), 's')


if __name__ == '__main__':
    main()
