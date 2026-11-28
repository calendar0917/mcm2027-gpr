"""Test 2 (W20): is there a multiple-reflection comb between walls A and B?

Prediction if A is at 0.47 m and B at 1.38 m (range), i.e. 0.91 m of air between them:
the layer resonance puts echoes at two-way delays 2*0.47/c + n*2*0.91/c, i.e.
apparent one-way depth teeth every 0.91 m starting at the A echo: 0.36, 1.27, 2.18 m.
Tooth spacing in time 6.07 ns.

The measurement is an autocorrelation of the depth profile, but the profile also carries
the known 4.25 ns system ripple (apparent 0.6375 m), so both lags must be reported.
Scenes: wall (33 shots), metal (27, same room), empty (10, attachment 2 = other session).
"""
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np

C0 = 3e8
PROF = 'scratch/q25_profs.npz'


def detr(y, p, kind='poly4'):
    if kind.startswith('poly'):
        n = int(kind[4:])
        c = np.polyfit(y, p, n)
        return p - np.polyval(c, y)
    if kind.startswith('mov'):
        w = float(kind[3:])
        k = int(round(w / (y[1] - y[0])))
        k += 1 if k % 2 == 0 else 0
        ker = np.ones(k) / k
        sm = np.convolve(np.pad(p, k // 2, mode='edge'), ker, mode='valid')
        return p - sm
    raise ValueError(kind)


def acf(r, maxlag):
    r = r - r.mean()
    n = len(r)
    den = np.dot(r, r)
    out = []
    for L in range(0, maxlag + 1):
        out.append(float(np.dot(r[:n - L], r[L:]) / den))
    return np.array(out)


def peaks(lags_m, a, lo=0.25, hi=2.30, thr=0.02):
    m = (lags_m >= lo) & (lags_m <= hi)
    idx = [i for i in range(1, len(a) - 1) if a[i] >= a[i - 1] and a[i] >= a[i + 1] and a[i] > thr]
    return sorted([[round(float(lags_m[i]), 3), round(float(a[i]), 3)] for i in m.nonzero()[0] if i in idx],
                  key=lambda q: -q[1])


def main():
    d = np.load(PROF)
    ys = d['ys']
    dy = ys[1] - ys[0]
    maxlag = min(int(round(2.30 / dy)), len(ys) - 2)
    lags = np.arange(maxlag + 1) * dy
    out = {}
    for scen, key in (('wall', 'wall'), ('metal', 'metal'), ('empty', 'empty')):
        P = d[key].mean(axis=0)
        for kind in ('poly4', 'poly6', 'mov0.4'):
            r = detr(ys, P, kind)
            a = acf(r, maxlag)
            pk = peaks(lags, a)
            # nearest lag to the two candidate spacings
            i091 = int(round(0.91 / dy)); i0637 = int(round(0.6375 / dy))
            loc = a[max(0, i091 - 4):i091 + 5]
            j = int(np.argmax(np.abs(loc)))
            out[f'{scen}/{kind}'] = dict(
                peaks=pk[:6],
                acf_at_091=round(float(a[i091]), 3),
                acf_at_0637=round(float(a[i0637]), 3),
                best_near_091_m=round(float(lags[max(0, i091 - 4) + j]), 3),
                best_near_091_val=round(float(loc[j]), 3),
                acf_max_m=round(float(lags[1 + int(np.argmax(a[1:]))]), 3),
                acf_max=round(float(a[1:].max()), 3))
            print(f'{scen:5s} {kind:7s} acf(0.91)={a[i091]:+.3f} acf(0.6375)={a[i0637]:+.3f} '
                  f'max@{lags[1 + int(np.argmax(a[1:]))]:.2f}m={a[1:].max():.3f} peaks={pk[:4]}')
    # where are the local bumps in the wall profile near 2.18 m?
    P = d['wall'].mean(axis=0)
    i = int(round(2.18 / dy))
    print('\nwall profile near 2.18 m apparent:')
    for k in range(i - 8, i + 9, 2):
        print('  y=%.2f  %.2f' % (ys[k], P[k]))
    json.dump(out, open('notes/t2-comb.json', 'w'), indent=1)


if __name__ == '__main__':
    main()
