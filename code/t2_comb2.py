"""Test 2 (W20), quantitative: comb matched filter on the wall / metal / empty profiles.

If A sits at 0.47 m and B at 1.38 m (range) the air gap is 0.91 m and the layer
resonance should put repeated echoes every 2*0.91/c = 6.07 ns, i.e. apparent one-way
teeth every 0.91 m starting at A: 0.36, 1.27, 2.18 m.

Statistic: for a trial spacing L and phase y0, score(y0, L) = mean of the detrended
profile at y0 + nL (n = 0,1,2,...).  The best y0 is taken and the score is normalised
by its value for spacings where no comb is expected (reported as a z-score over L).
"""
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np

C0 = 3e8
d = np.load('scratch/q25_profs.npz')
ys, dy = d['ys'], d['ys'][1] - d['ys'][0]


def detr(p, n=4):
    return p - np.polyval(np.polyfit(ys, p, n), ys)


def interp(p, y):
    return float(np.interp(y, ys, p))


def comb_score(r, L, y0):
    v, y = [], y0
    while y <= ys[-1]:
        if y >= ys[0]:
            v.append(interp(r, y))
        y += L
    return float(np.mean(v)) if len(v) >= 2 else np.nan


def best_phase(r, L, step=0.01):
    y0s = np.arange(ys[0], ys[0] + L, step)
    vals = np.array([comb_score(r, L, y0) for y0 in y0s])
    i = int(np.nanargmax(vals))
    return float(y0s[i]), float(vals[i])


def main():
    out = {}
    prof = {k: d[k].mean(axis=0) for k in ('wall', 'metal', 'empty')}
    # local contrast at the three predicted teeth (peak minus the local floor)
    print('local contrast (value - median of +-0.25 m) at predicted teeth')
    ct = {}
    for k, P in prof.items():
        row = {}
        for y in (0.36, 1.27, 2.18):
            i = int(round((y - ys[0]) / dy))
            lo, hi = max(0, i - 25), min(len(P), i + 26)
            win = np.r_[P[lo:i - 3], P[i + 4:hi]]
            row[f'{y:.2f}'] = dict(val=round(float(P[i]), 2), floor=round(float(np.median(win)), 2),
                                   contrast=round(float(P[i] - np.median(win)), 2))
        ct[k] = row
        print(' ', k, row)
    out['teeth'] = ct

    print('\ncomb matched filter over spacing L (detrended, poly4)')
    tab = {}
    for k, P in prof.items():
        r = detr(P)
        Ls = np.arange(0.30, 1.61, 0.01)
        sc = np.array([best_phase(r, L)[1] for L in Ls])
        z = (sc - sc.mean()) / sc.std()
        i = int(np.argmax(z))
        i091 = int(round((0.91 - 0.30) / 0.01))
        i0637 = int(round((0.6375 - 0.30) / 0.01))
        tab[k] = dict(best_L=round(float(Ls[i]), 2), best_z=round(float(z[i]), 2),
                      z_at_091=round(float(z[i091]), 2), tmp_at_0637=round(float(z[i0637]), 2),
                      z_at_0637=round(float(z[i0637]), 2),
                      mean_score=round(float(sc.mean()), 3), std_score=round(float(sc.std()), 3))
        print(' ', k, tab[k])
        top = np.argsort(-z)[:5]
        print('    top spacings:', [(round(float(Ls[j]), 2), round(float(z[j]), 2)) for j in top])
    out['comb'] = tab
    json.dump(out, open('notes/t2-comb.json', 'w'), indent=1)


if __name__ == '__main__':
    main()


def injection_limit():
    """What comb-tooth amplitude would this statistic have detected?

    Inject teeth of amplitude a (profile units, = 63-channel envelope sums) at
    1.27 + n*0.91 m into the wall profile and re-run the z(0.91) statistic.
    """
    P = d['wall'].mean(axis=0)
    r0 = detr(P)
    Ls = np.arange(0.30, 1.61, 0.01)
    i091 = int(round((0.91 - 0.30) / 0.01))
    res = {}
    for a in (0.0, 0.5, 1.0, 1.5, 2.0, 3.0, 4.0):
        add = np.zeros_like(ys)
        for y0 in (0.36, 1.27, 2.18):
            add += a * np.exp(-0.5 * ((ys - y0) / 0.12) ** 2)
        sc = np.array([best_phase(r0 + add * 0.0 + (add - add.mean()), L)[1] for L in Ls])
        z = (sc - sc.mean()) / sc.std()
        res[a] = round(float(z[i091]), 2)
        print('  tooth amplitude %.1f -> z(0.91 m) = %.2f' % (a, z[i091]), flush=True)
    json.dump(res, open('notes/t2-comb-limit.json', 'w'), indent=1)
