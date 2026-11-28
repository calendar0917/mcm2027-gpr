"""Figure for the W20 checks: (a) stage-x control vs real per-shot peaks,
(b) profile autocorrelation of the three scenes with the 0.91 m / 0.6375 m lags marked."""
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

d = np.load('scratch/q25_profs.npz')
ys = d['ys']
dy = ys[1] - ys[0]
ctl = json.load(open('notes/t1-control.json'))
real = json.load(open('notes/t1-xmap.json'))


def detr(p, n=4):
    return p - np.polyval(np.polyfit(ys, p, n), ys)


def acf(r, maxlag):
    r = r - r.mean()
    den = np.dot(r, r)
    return np.array([np.dot(r[:len(r) - L], r[L:]) / den for L in range(maxlag + 1)])


fig, ax = plt.subplots(1, 2, figsize=(11.0, 4.0))
a = ax[0]
r = ctl['pos_control']['rows']
xj = np.array([q['x_j'] for q in r]) / 100
a.plot(xj * 100, [q['x_cm'] for q in r], 'o', ms=4.5, color='#1f77b4',
       label='injected point target (x$_t$ = 60 cm): slope 0.06, spread 8.1 cm')
rr = real['metal_real']
a.plot([q['stage_x_cm'] for q in rr], [q['mid']['x_cm'] for q in rr], 's', ms=4.0,
       color='#d62728', label='real metal, mid band: slope 1.04 (aperture-tracking)')
a.axhline(60, color='#1f77b4', lw=0.8, ls='--')
a.set_xlabel('stage position $x_j$ (cm)')
a.set_ylabel('per-shot back-projected peak $x$ (cm)')
a.set_title('(a) stage-$x$ mapping, 27 metal shots')
a.legend(fontsize=7, loc='lower right')
a.grid(alpha=.25)

b = ax[1]
maxlag = min(int(0.20 / dy) * 0 + int(2.0 / dy), len(ys) - 2)
lags = np.arange(maxlag + 1) * dy
for k, c in (('wall', '#1f77b4'), ('metal', '#d62728'), ('empty', '#2ca02c')):
    b.plot(lags, acf(detr(d[k].mean(axis=0)), maxlag), color=c, lw=1.2, label=k)
for x, lab in ((0.6375, '4.25 ns ripple\n0.6375 m'), (0.91, 'two-wall comb predicted\n0.91 m = 6.07 ns')):
    b.axvline(x, color='0.35', lw=0.8, ls=':')
    b.text(x + 0.02, 0.52 if x < 0.8 else 0.30, lab, fontsize=7, color='0.25', va='top')
b.set_xlabel('lag (m, one-way apparent depth)')
b.set_ylabel('autocorrelation of the depth profile')
b.set_title('(b) comb test: no 0.91 m tooth')
b.legend(fontsize=7, loc='upper right')
b.grid(alpha=.25)
plt.tight_layout()
plt.savefig('figures/fig9_xmap_comb.png', dpi=170)
print('wrote figures/fig9_xmap_comb.png')
