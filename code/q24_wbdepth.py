"""Wideband depth profile with a per-channel direct-wave gate.  Validate on the ranging
data (known true distance), then run on the 33-shot wall scene."""
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
import wbmig, geo_att3 as G
from gload import load_group, groups, NPS, FS
from calcomp import calibrate, response, apply_cal, trace

CAL = None
GATE_NS = 1.5


def cal():
    global CAL
    if CAL is None:
        CAL = response(calibrate())
    return CAL


def gate(xc, ns=GATE_NS):
    """zero every channel before (per-channel peak of |xc|) + ns, with a 0.4 ns ramp."""
    out = xc.copy()
    n = xc.shape[1]
    ramp = int(0.4e-9 * FS)
    for ch in range(xc.shape[0]):
        k = int(np.argmax(np.abs(xc[ch])))
        s = k + int(ns * 1e-9 * FS)
        w = np.zeros(n)
        if s < n:
            w[s:] = 1
            w[s:s + ramp] = np.linspace(0, 1, min(ramp, n - s))
        else:
            w[:] = 0
        out[ch] *= w
    return out


def shot_spec(X, gate_ns=GATE_NS):
    x = trace(X)
    xc = apply_cal(x, cal())
    xc = gate(xc, gate_ns)
    return wbmig.echo_spectrum(xc)


def peaks(ys, a, thr=0.08, minsep=0.04):
    r = a / a.max()
    idx = [i for i in range(2, len(r) - 2) if r[i] > r[i - 1] and r[i] > r[i + 1] and r[i] > thr]
    out = sorted([[round(float(ys[i]), 3), round(float(r[i]), 3)] for i in idx], key=lambda q: -q[1])
    keep = []
    for q in out:
        if all(abs(q[0] - p[0]) > minsep for p in keep):
            keep.append(q)
    return sorted(keep)


def main():
    which = sys.argv[1] if len(sys.argv) > 1 else 'range'
    ys = np.arange(0.10, 2.601, 0.01)
    geo = wbmig.Geo()
    res = {}
    if which == 'range':
        for g, t in groups('附件2-测距数据/墙体数据'):
            d = float(g.split('data')[-1].split('cm')[0].split('-')[-1]) / 100
            X, _ = load_group('附件2-测距数据/墙体数据', g)
            S, f = shot_spec(X)
            a = np.abs(wbmig.migrate(S, f, geo, ys))
            r = a / a.max()
            m = np.abs(ys - d) < 0.15
            jj = np.nonzero(m)[0][np.argmax(r[m])]
            res[g] = dict(true_cm=round(d * 100, 1), est_cm=round(float(ys[jj] * 100), 1),
                          err_cm=round(float((ys[jj] - d) * 100), 2))
            print(g, res[g], flush=True)
        errs = np.array([v['err_cm'] for v in res.values()])
        res['_summary'] = dict(mean_err_cm=round(float(errs.mean()), 2),
                               std_cm=round(float(errs.std()), 2),
                               max_abs_cm=round(float(np.abs(errs).max()), 2), n=len(errs))
        print(res['_summary'])
        json.dump(res, open('notes/q24-wb-range.json', 'w'), indent=1)
    else:
        from gload3 import tags, load_shot
        T = tags('wall')
        profs = []
        for i, t in enumerate(T):
            X = load_shot('wall', t)
            S, f = shot_spec(X)
            pr = wbmig.migrate(S, f, geo, ys)
            profs.append(pr)
            print('shot', i, 'peak %.2f m' % ys[np.argmax(np.abs(pr))], flush=True)
        P = np.array(profs)
        coh = np.abs(P.sum(0))
        np.save('scratch/q24_wb_coh.npy', coh)
        np.save('scratch/q24_wb_ys.npy', ys)
        res['peaks'] = peaks(ys, coh)
        res['single_shot_peaks'] = peaks(ys, np.abs(P[0]))
        print(json.dumps(res, indent=1))
        json.dump(res, open('notes/q24-wb-wall.json', 'w'), indent=1)


main()
