"""Q2.1 + Q2.2 end-to-end: calibrated complex chain, direct-wave suppression,
2-D bistatic migration with and without the range gain g(tau)=(tau/tau0)^alpha.

Per wall record (附件2, 20 records, distance y_true from the folder):
  1. complex pulse compression of the 3-period average (calibrated branch:
     delay/gain/phase corrections of Q1.1 are NOT applied per group -- they are
     applied to the *reference* only, see calcomp.py; here we use the LS direct
     wave cancellation of Q1.2, which subsumes per-channel gain and phase),
  2. direct-wave cancellation r_i = z_i - alpha_i b_i with b_i the empty-field
     complex profile (10 groups, median) and alpha_i = <b_i,z_i>/<b_i,b_i>,
  3. residual near-field gate  W(t) over [3.0, 4.5] ns (raised-cosine),
  4. bistatic migration through row r:  I(x,y) = |sum_i g(tau_i) e^{j2 pi fc tau_i} r_i(tau_i)|
  5. metrics: front-wall position, rear-wall position, rear/front contrast,
     profile SNR, lateral main-lobe width.
"""
import sys, os, re, json, pickle
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
from gload import load_group, groups, FS, NPS
from mig2d import compress
from q2_mig import migrate

C0 = 2.998e8
FC = 1.0e9
XAX = np.arange(-0.20, 1.401, 0.01)
YAX = np.arange(0.0, 2.501, 0.01)
ROWS = [1, 3, 5]


def gate(t0=3.0e-9, t1=4.5e-9):
    t = np.arange(NPS) / FS
    w = np.clip((t - t0) / (t1 - t0), 0, 1)
    return 0.5 - 0.5 * np.cos(np.pi * w)


def peak_near(prof, y, half=0.10):
    m = (YAX > y - half) & (YAX < y + half)
    i = np.argmax(prof[m])
    yy = YAX[m]
    if 0 < i < len(yy) - 1:
        a, b, c = prof[m][i - 1], prof[m][i], prof[m][i + 1]
        d = 0.5 * (a - c) / (a - 2 * b + c) if (a - 2 * b + c) != 0 else 0
        return yy[i] + d * (yy[1] - yy[0])
    return yy[i]


def metrics(M, ytrue, alpha):
    xs_ok = (XAX > 0.02) & (XAX < 1.15)
    prof = M[:, xs_ok].max(1)
    prof = prof / prof.max()
    yf = peak_near(prof, ytrue)
    # rear wall: strongest peak beyond ytrue+0.35 m
    m = YAX > ytrue + 0.35
    if m.sum() == 0:
        return dict(front=yf, rear=np.nan, contrast=np.nan)
    yr = YAX[m][np.argmax(prof[m])]
    front_v = prof[np.argmin(abs(YAX - yf))]
    rear_v = prof[np.argmin(abs(YAX - yr))]
    # clutter floor: median of profile outside +-12 cm of both walls
    cl = np.median(prof[(np.abs(YAX - yf) > 0.12) & (np.abs(YAX - yr) > 0.12)])
    return dict(front=float(yf), rear=float(yr), contrast=float(rear_v / max(cl, 1e-9)),
                front_contrast=float(front_v / max(cl, 1e-9)))


def main(out='notes/q2-numbers.json', alpha=0.79, rows=ROWS):
    base = pickle.load(open('scratch/empty_base.pkl', 'rb'))
    W = gate()
    recs = []
    for g, _ in groups('附件2-测距数据/墙体数据'):
        y = float(re.search(r'(\d+)cm', g).group(1)) / 100
        z = compress(load_group('附件2-测距数据/墙体数据', g)[0]).astype(complex)
        al = np.array([np.vdot(base[i], z[i]) / np.vdot(base[i], base[i]) for i in range(64)])
        r = (z - al[:, None] * base) * W[None, :]
        rec = dict(group=g, y_true=y)
        for row in rows:
            for a in (0.0, alpha):
                M = migrate(r, row, XAX, YAX, alpha=a)
                rec[f'r{row+1}_a{a}'] = metrics(M, y, a)
        recs.append(rec)
        print(g, {k: (round(v['front']*100,1), round(v['rear']*100,1), round(v['contrast'],1))
                  for k, v in rec.items() if k.startswith('r')}, flush=True)
    json.dump(dict(alpha=alpha, records=recs), open(out, 'w'), indent=1)
    print('saved', out)


if __name__ == '__main__':
    main()
