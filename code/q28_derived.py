"""Derived numbers that the paper quotes but no single earlier script stores:
means over groups, the ripple-comb teeth, and the two-parameter counter-model."""
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np

C0 = 3e8
out = {}

S = json.load(open('notes/q1-selfcheck.json'))['per_group']
out['coherence_mean_raw'] = round(float(np.mean([s['coh_raw'] for s in S])), 4)
out['coherence_mean_cal'] = round(float(np.mean([s['coh_cal'] for s in S])), 4)
out['gain_mean_raw_db'] = round(float(np.mean([s['gain_raw'] for s in S])), 2)
out['gain_mean_cal_db'] = round(float(np.mean([s['gain_cal'] for s in S])), 2)

# ripple comb: 4.25 ns period of the compressed-envelope autocorrelation
DT = 4.25e-9
out['ripple_period_ns'] = 4.25
out['ripple_teeth_m'] = [round(k * DT * C0 / 2, 4) for k in (1, 2, 3, 4)]

# two-parameter counter-model P_wall = g * P_metal + Q_A
P = np.load('scratch/q25_profs.npz')
ys = P['ys']; w = P['wall'].mean(0); m = P['metal'].mean(0)
band = (ys >= 1.10) & (ys <= 1.40)
g = float((w[band] * m[band]).sum() / (m[band] ** 2).sum())
i = lambda v: int(np.argmin(np.abs(ys - v)))
QA = float(w[i(0.30)] - g * m[i(0.30)])
out['counter_model'] = dict(
    g=round(g, 3),
    g_at_ridge=round(float(w[i(1.23)] / m[i(1.23)]), 3),
    Q_A_at_0p30=round(QA, 2),
    pred_ridge_height=round(float(g * m[i(1.23)]), 2),
    obs_ridge_height=round(float(w[i(1.27)]), 2),
    ridge_resid_db=round(float(20 * np.log10(w[i(1.27)] / (g * m[i(1.23)]))), 2),
    resid_0p25=round(float(w[i(0.25)] - (g * m[i(0.25)] + QA)), 2),
    resid_0p30=round(float(w[i(0.30)] - (g * m[i(0.30)] + QA)), 2),
    resid_0p35=round(float(w[i(0.35)] - (g * m[i(0.35)] + QA)), 2),
    resid_0p40=round(float(w[i(0.40)] - (g * m[i(0.40)] + QA)), 2))
# distance of each candidate from the nearest tooth
for tag, y in (('A', 0.36), ('B', 1.27)):
    d = min(abs(y - t) for t in out['ripple_teeth_m'])
    out.setdefault('off_comb_m', {})[tag] = round(d, 3)
json.dump(out, open('notes/paper-derived.json', 'w'), indent=1)
print(json.dumps(out, indent=1))
