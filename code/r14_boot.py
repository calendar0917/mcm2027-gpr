"""Localisation uncertainty of the near-lobe maximum, by block bootstrap over the 27
registered shot pairs (the estimator is the differential plane-migration profile)."""
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
import geo_att3 as G
import r12_diff as D12

C0 = G.C0
FS = 4e9
bA = np.sqrt((G.LOC_X - G.LOC_X[G.TX_CH])**2 + (G.LOC_Z - G.LOC_Z[G.TX_CH])**2)
YS = np.arange(0.12, 0.75, 0.005)
XL = (G.LOC_X[G.KEEP] - G.LOC_X[G.KEEP].min())
KEEP = G.KEEP


def prof(D):
    """D: (n,64,NPS) complex differential -> P(y) per shot, summed over channels."""
    n = D.shape[0]
    P = np.zeros((n, len(YS)))
    for i, y in enumerate(YS):
        tau = np.sqrt(bA**2 + 4*y**2)/C0
        idx = tau*FS
        i0 = np.floor(idx).astype(int) % 4000
        fr = idx - np.floor(idx)
        v = D[:, np.arange(64), i0]*(1-fr) + D[:, np.arange(64), (i0+1) % 4000]*fr
        P[:, i] = np.abs(v[:, KEEP]).sum(axis=1)
    return P


M, Lm, _, _ = D12.load_scene('metal')
W, Lw, _, _ = D12.load_scene('wall')
n = min(M.shape[0], W.shape[0]-4)
Muse, Wuse = M[:n], W[4:4+n]
Wreg = D12.register(Wuse, Lw[4:4+n], Muse, Lm[:n])
D = Muse - Wreg
P = prof(D)                      # (n, ny) per-shot differential profiles
nshot = P.shape[0]
Phat = P.sum(axis=0)             # the estimator
Phat = Phat/Phat.max()
jmax = int(np.argmax(Phat))
out = {'estimator_peak_m': round(float(YS[jmax]), 3),
       'corrected_m': round(float(YS[jmax]+0.114), 3), 'n_shots': int(nshot)}

# block bootstrap over shots (blocks of 3 consecutive shots, centred residuals)
rng = np.random.default_rng(11)
B = 2000
resid = P - P.mean(axis=0)[None, :]
nb = int(np.ceil(nshot/3))
Tb = np.empty(B)
for b in range(B):
    pick = []
    for _ in range(nb):
        s = rng.integers(0, nshot)
        pick += list(range(s, min(s+3, nshot)))
    pick = pick[:nshot]
    Pstar = Phat_scaled = None
    Ps = Phat.copy()*0  # accumulate
    Ps = P[pick].sum(axis=0) + resid.mean(axis=0)*0
    # centred: P* = sum(P) + sum(resid*) - sum(resid) ; resid has mean 0 per depth
    R = resid[pick].sum(axis=0)
    Pstar = Phat*Phat.max() if False else (P.sum(axis=0) + R)
    Pstar = Pstar/Pstar.max()
    Tb[b] = np.max(np.abs(Pstar - Phat))
q95 = float(np.percentile(Tb, 95))
cs = Phat >= (Phat.max() - 2*q95)
lo, hi = float(YS[cs].min()), float(YS[cs].max())
out['q95'] = round(q95, 4)
out['set_lower_m'] = round(lo, 3)
out['set_upper_m'] = round(hi+0.005, 3)
out['set_lower_corrected_m'] = round(lo+0.114, 3)
out['set_upper_corrected_m'] = round(hi+0.005+0.114, 3)
# disjoint components
idx = np.nonzero(cs)[0]
comps = []
if len(idx):
    start = idx[0]; prev = idx[0]
    for k in idx[1:]:
        if k-prev > 1:
            comps.append([round(float(YS[start]), 3), round(float(YS[prev]), 3)]); start = k
        prev = k
    comps.append([round(float(YS[start]), 3), round(float(YS[prev]), 3)])
out['components_m'] = comps
# leave-block-out sensitivity, as GPT suggested when repeats are limited
lbo = []
for s in range(0, nshot, 3):
    Pk = P.copy(); Pk[s:s+3] = 0
    Pk = Pk.sum(axis=0)
    lbo.append(float(YS[int(np.argmax(Pk))]))
out['leave_block_out_peak_range_m'] = [round(min(lbo), 3), round(max(lbo), 3)]
json.dump(out, open('notes/r14-boot.json', 'w'), indent=1)
print(json.dumps(out, indent=1))
