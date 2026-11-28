"""Produce every Q1 number quoted in the paper, and the diagnostic figures."""
import os, re, json, glob
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

from gload import load_group, groups, ref_lfm, FS, NPS, ROOT
from q1suppress import normalised, empty_baseline
from ranging import plane_delays
from q1delay import xcorr_delay
from geometry import direct_delay, antenna_positions, tx_position

C0 = 2.998e8
OUT = 'figures'
YS = np.arange(0.20, 1.35, 0.005)


def dist_of(name):
    m = re.search(r'(\d+)cm', name)
    return int(m.group(1)) if m else None


def profile(r, keep, ys=YS):
    out = np.zeros(len(ys))
    k = np.arange(64)
    for i, y in enumerate(ys):
        tau, _ = plane_delays(y)
        idx = np.clip((tau * FS).astype(int), 0, 3998)
        fr = tau * FS - idx
        v = np.abs(r[k, idx] * (1 - fr) + r[k, idx + 1] * fr)
        out[i] = v[keep].sum()
    return out


def peak_of(s, ys=YS, lo=0.2, hi=1.32):
    m = (ys >= lo) & (ys <= hi)
    i = int(np.argmax(s[m])); yy = ys[m]
    if 0 < i < len(yy) - 1:
        a, b, c = s[m][i - 1], s[m][i], s[m][i + 1]
        den = a - 2 * b + c
        return yy[i] + (0.5 * (a - c) / den if den else 0) * (yy[1] - yy[0])
    return yy[i]


def main():
    os.makedirs(OUT, exist_ok=True)
    rep = {}
    # ---------- 1. data facts ----------
    Xe, meta = load_group('附件2-测距数据', '空场数据/data1')
    P = Xe.reshape(64, 3, NPS)
    rep['data'] = dict(
        phi_sample=int(meta['phi']),
        period_corr_median=float(np.median([np.corrcoef(P[i])[0, 1] for i in range(64)])),
        rms_min=float(np.sqrt((Xe ** 2).mean(1)).min()),
        rms_max=float(np.sqrt((Xe ** 2).mean(1)).max()),
        dead_channel=int(np.argmin(np.sqrt((Xe ** 2).mean(1)))),
    )
    s = ref_lfm()
    from scipy.signal import hilbert
    amp = []
    for ch in range(64):
        x = P[ch].mean(0)
        c = np.fft.irfft(np.fft.rfft(x, 8000) * np.conj(np.fft.rfft(s, 8000)), 8000)
        amp.append(np.abs(c).max() / np.sqrt(np.dot(x, x) * np.dot(s, s)))
    amp = np.array(amp)
    rep['data']['mf_peak_min'] = float(amp.min()); rep['data']['mf_peak_max'] = float(amp.max())
    rep['data']['mf_peak_median'] = float(np.median(amp))

    # ---------- 2. calibration (repeatability over 10 empty groups) ----------
    dmat = []; gains = []; refs = []
    for g, _ in groups('附件2-测距数据/空场数据'):
        X, _ = load_group('附件2-测距数据/空场数据', g)
        Pg = X.reshape(64, 3, NPS).mean(1)
        rms = np.sqrt((Pg ** 2).mean(1))
        ref = int(np.argmax(rms)); refs.append(ref)
        tau = np.array([0 if i == ref else xcorr_delay(Pg[i], Pg[ref])[0] for i in range(64)])
        dmat.append(tau - tau[ref])
        gains.append(20 * np.log10(np.median(rms) / np.maximum(rms, 1e-9)))
    dmat = np.array(dmat); gains = np.array(gains)
    dstd = dmat.std(0)
    rep['cal'] = dict(ref=int(np.bincount(refs).argmax()),
                      tau_med_ns=(np.median(dmat, 0) * 1e9).round(3).tolist(),
                      tau_std_ps=float(np.median(dstd) * 1e12),
                      gain_db=(np.median(gains, 0)).round(2).tolist(),
                      gain_std_db=float(np.median(gains.std(0))))
    # geometry comparison
    dgeo = direct_delay(); txt = int(3 * 8 + 3)
    keep = np.ones(64, bool); keep[txt] = False
    m = keep & (np.abs(dmat).max(0) < 6e-9)
    pred = dgeo - dgeo[rep['cal']['ref']]
    tmed = np.median(dmat, 0)
    A = np.column_stack([np.ones(m.sum()), pred[m]])
    sol, *_ = np.linalg.lstsq(A, tmed[m], rcond=None)
    rr = tmed[m] - A @ sol
    rep['cal']['geo_slope'] = float(sol[1]); rep['cal']['geo_corr'] = float(np.corrcoef(pred[m], tmed[m])[0, 1])
    rep['cal']['geo_rmse_ns'] = float(np.sqrt(np.mean(rr ** 2)) * 1e9)

    # ---------- 3. direct-wave suppression ratio ----------
    base = empty_baseline()
    Xw, _ = load_group('附件2-测距数据', '墙体数据/data14-48cm')
    pw = normalised(Xw); zb = hilbert(base, axis=1); zw = hilbert(pw, axis=1)
    al = np.array([np.vdot(zb[i], zw[i]) / np.vdot(zb[i], zb[i]) for i in range(64)])
    rw = np.abs(zw - al[:, None] * zb)
    t = np.arange(4000) / FS
    dirw = (t < 1.2e-9)
    rep['suppress'] = dict(
        direct_before=float(np.mean(np.abs(pw)[:, dirw])),
        direct_after=float(np.mean(rw[:, dirw])),
    )
    rep['suppress']['ratio_db'] = float(20 * np.log10(rep['suppress']['direct_before'] / rep['suppress']['direct_after']))

    # ---------- 4. ranging over the wall and metal-plate sets ----------
    keepm = keep
    out = {'墙体数据': [], '金属板数据': []}
    for sub in out:
        for g, _ in groups('附件2-测距数据/' + sub):
            d = dist_of(g)
            if d is None: continue
            X, _ = load_group('附件2-测距数据/' + sub, g)
            p = normalised(X); z = hilbert(p, axis=1)
            al = np.array([np.vdot(zb[i], z[i]) / np.vdot(zb[i], zb[i]) for i in range(64)])
            r = np.abs(z - al[:, None] * zb)
            sp = profile(r, keepm)
            out[sub].append(dict(group=g, d_cm=d, y_cm=float(peak_of(sp) * 100), prof=sp))
    for sub in out:
        dd = np.array([o['d_cm'] / 100 for o in out[sub]])
        yy = np.array([o['y_cm'] / 100 for o in out[sub]])
        A = np.column_stack([np.ones(len(dd)), dd]); sol, *_ = np.linalg.lstsq(A, yy, rcond=None)
        res = yy - A @ sol
        rep['range_' + sub] = dict(n=len(dd), slope=float(sol[1]), offset_cm=float(sol[0] * 100),
                                   corr=float(np.corrcoef(dd, yy)[0, 1]),
                                   rmse_cm=float(np.sqrt(np.mean(res ** 2)) * 100),
                                   maxerr_cm=float(np.max(np.abs(res)) * 100))

    # ---------- figures ----------
    plt.rcParams.update({'font.size': 9, 'axes.grid': True, 'grid.alpha': .3})
    # fig 1: chirp + compression
    fig, ax = plt.subplots(2, 1, figsize=(7, 5))
    ax[0].plot(np.arange(600), P[36, 0, :600], lw=.7)
    ax[0].set_xlabel('sample (fs = 4 GHz)'); ax[0].set_ylabel('ADC counts')
    ax[0].set_title('(a) received record, one transmit period (row 5, antenna 5)')
    c = np.fft.irfft(np.fft.rfft(P[36].mean(0), 8000) * np.conj(np.fft.rfft(s, 8000)), 8000)
    tt = (np.arange(8000) - 4000) / FS * 1e9
    m1 = (tt > -3) & (tt < 3)
    ax[1].plot(tt[m1], np.abs(c[m1]), lw=.9)
    ax[1].set_xlabel('delay (ns)'); ax[1].set_ylabel('|matched filter|')
    ax[1].set_title('(b) pulse compression with the reference LFM: single 0.7 ns peak')
    fig.tight_layout(); fig.savefig(f'{OUT}/fig1_lfm.png', dpi=170); plt.close(fig)

    # fig 2: calibration
    fig, ax = plt.subplots(1, 2, figsize=(8, 3.2))
    ax[0].scatter(pred[m] * 1e9, tmed[m] * 1e9, s=14, c='C0')
    xx = np.linspace(pred[m].min(), pred[m].max(), 10)
    ax[0].plot(xx * 1e9, (sol[0] + sol[1] * xx) * 1e9, 'r-', lw=1)
    ax[0].set_xlabel('geometric direct-wave delay (ns)'); ax[0].set_ylabel('measured $\\Delta\\tau_i$ (ns)')
    ax[0].set_title('(a) delay calibration vs geometry\ncorr %.2f, rms %.2f ns' % (rep['cal']['geo_corr'], rep['cal']['geo_rmse_ns']))
    ax[1].hist(gains[:, keep].ravel(), bins=30, color='C1')
    ax[1].set_xlabel('channel gain (dB)'); ax[1].set_ylabel('count')
    ax[1].set_title('(b) gain dispersion')
    fig.tight_layout(); fig.savefig(f'{OUT}/fig2_calibration.png', dpi=170); plt.close(fig)

    # fig 3: ranging
    fig, ax = plt.subplots(1, 2, figsize=(8, 3.4))
    for sub, col in [('墙体数据', 'C0'), ('金属板数据', 'C3')]:
        dd = np.array([o['d_cm'] for o in out[sub]]); yy = np.array([o['y_cm'] for o in out[sub]])
        ax[0].scatter(dd, yy, s=16, c=col, label=sub)
    ax[0].plot([40, 125], [40, 125], 'k--', lw=.8)
    ax[0].set_xlabel('true distance (cm)'); ax[0].set_ylabel('estimated depth (cm)')
    ax[0].legend(fontsize=7); ax[0].set_title('(a) estimated vs true distance')
    for g in ['data1-42cm', 'data6-121cm']:
        o = [x for x in out['墙体数据'] if x['group'] == g][0]
        ax[1].plot(YS * 100, o['prof'] / o['prof'].max(), lw=1, label=g)
    ax[1].set_xlabel('depth y (cm)'); ax[1].set_ylabel('normalised |residual|')
    ax[1].legend(fontsize=7); ax[1].set_title('(b) depth profiles, walls')
    fig.tight_layout(); fig.savefig(f'{OUT}/fig3_ranging.png', dpi=170); plt.close(fig)

    drop = [{k: v for k, v in o.items() if k != 'prof'} for sub in out for o in out[sub]]
    json.dump(dict(report=rep, ranging=drop), open('notes/q1-numbers.json', 'w'), indent=1)
    print(json.dumps(rep, indent=1))


if __name__ == '__main__':
    main()
