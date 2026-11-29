"""Amplitude-swept injection into the registered differential: what target strength could
this pipeline have detected?  Level is expressed as a fraction of each channel's own
direct wave, which is the only absolute reference these records carry."""
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
from scipy.signal import hilbert
from gload import ref_lfm, NPS, FS
import geo_att3 as G
import r4_metal_image as R
import r12_diff as D12

C0 = G.C0
XS = np.arange(0.30, 1.31, 0.04)
YS = np.arange(0.60, 2.30, 0.04)
ZS = np.arange(0.20, 0.81, 0.05)
PT = [(0.90, 1.90, 0.50), (0.60, 1.20, 0.50)]
LEVELS = [0.0, 0.01, 0.02, 0.05, 0.10, 0.20]
S = ref_lfm(NPS)
SA = np.fft.fft(hilbert(S))
fv = np.fft.rfftfreq(NPS, 1/FS)

M, Lm, Mp, _ = D12.load_scene('metal')
W, Lw, _, _ = D12.load_scene('wall')
n = min(M.shape[0], W.shape[0] - 4)
Muse, Wuse = M[:n], W[4:4+n]
Wreg = D12.register(Wuse, Lw[4:4+n], Muse, Lm[:n])
base = Muse - Wreg
sx, tx, rx, td = R.geometry(n)
Ld = np.stack([Lm[j] for j in range(n)])

# null reference from the even/odd split
nulls = []
for CP in Mp:
    if CP.shape[1] < 2:
        continue
    a = CP[:, 0:2, :].mean(axis=1); b = CP[:, 2:4, :].mean(axis=1) if CP.shape[1] >= 4 else CP[:, 1:2, :].mean(axis=1)
    ia = R.signed_direct_lag(a)[1]; ib = R.signed_direct_lag(b)[1]
    g = ib / np.where(np.abs(ia) > 0, ia, 1)
    nulls.append(a - b * g[:, None])
Vn, _ = R.migrate(np.stack(nulls[:n]), Ld, tx, rx, td, xs=XS, ys=YS, zs=ZS)
an = np.abs(Vn)
null_p999 = float(np.percentile(20*np.log10(an/an.max()+1e-12), 99.9))
def box_contrast(av, p, hx=0.10, hy=0.16, hz=0.10):
    mx = (np.abs(XS-p[0])<=hx); my = (np.abs(YS-p[1])<=hy); mz = (np.abs(ZS-p[2])<=hz)
    sub = av[np.ix_(mz, my, mx)]
    pk = float(sub.max())
    nb = np.ones_like(av, bool); nb[np.ix_(np.nonzero(mz)[0], np.nonzero(my)[0], np.nonzero(mx)[0])] = False
    return float(20*np.log10(pk/max(float(np.median(av[nb])),1e-30)))
null_box_db = float(np.mean([box_contrast(an, p) for p in PT]))
print('null p999 dB', round(null_p999,2), 'null box contrast dB', round(null_box_db,2), flush=True)

out = {'null_p999_db': round(null_p999,2), 'null_box_contrast_db': round(null_box_db,2), 'levels': LEVELS, 'points': PT,
       'xs': [R.f(XS[0]), R.f(XS[-1])], 'ys': [R.f(YS[0]), R.f(YS[-1])], 'rows': []}
for p in PT:
    row = dict(point=[R.f(v) for v in p], levels=[])
    for A in LEVELS:
        D = base.copy()
        if A > 0:
            # synthetic point echo written directly into the complex MF profiles:
            # a compressed pulse at the per-channel bistatic lag, amplitude A x direct wave
            pv = np.array(p)
            for j in range(n):
                tau = (np.sqrt((pv[0]-tx[j][0])**2 + pv[1]**2 + (pv[2]-tx[j][1])**2) +
                       np.sqrt((pv[0]-rx[j][:,0])**2 + pv[1]**2 + (pv[2]-rx[j][:,1])**2)) / C0
                k = int(round(tau.max()*FS)) + 1
                amp = A * np.abs(R.signed_direct_lag(Muse[j])[1])
                for ch in range(64):
                    ii = int(round(tau[ch]*FS)) % NPS
                    D[j, ch, ii] += amp[ch]
                    D[j, ch, (ii-1) % NPS] += 0.5*amp[ch]
                    D[j, ch, (ii+1) % NPS] += 0.5*amp[ch]
        V, _ = R.migrate(D, Ld, tx, rx, td, xs=XS, ys=YS, zs=ZS)
        av = np.abs(V)
        # peak inside the search box around the injected point
        mx = (np.abs(XS-p[0])<=0.10); my = (np.abs(YS-p[1])<=0.16); mz = (np.abs(ZS-p[2])<=0.10)
        sub = av[np.ix_(mz, my, mx)]
        k = np.unravel_index(sub.argmax(), sub.shape)
        pk = float(sub[k])
        # background: same z slice, the whole depth range outside the box
        nb = np.ones_like(av, bool)
        ix, iy, iz = np.nonzero(mx)[0], np.nonzero(my)[0], np.nonzero(mz)[0]
        nb[np.ix_(iz, iy, ix)] = False
        bg = float(np.median(av[nb]))
        con = float(20*np.log10(pk/max(bg,1e-30)))
        row['levels'].append(dict(A=A, contrast_db=round(con,2),
                                  x=round(float(XS[mx][k[2]]),3), y=round(float(YS[my][k[1]]),3),
                                  z=round(float(ZS[mz][k[0]]),3),
                                  ratio_vs_null=round(con - null_box_db, 2),
                                  detected=bool(con > null_box_db + 3.0)))
    out['rows'].append(row)
    print(p, [(r['A'], r['contrast_db'], r['detected']) for r in row['levels']], flush=True)

# smallest detected level per point
out['threshold'] = {}
for row in out['rows']:
    hit = [r['A'] for r in row['levels'] if r['detected']]
    out['threshold'][str(row['point'])] = min(hit) if hit else None
# direct wave reference per channel, for interpreting A
out['direct_wave_mean'] = float(np.abs(R.signed_direct_lag(Muse[0])[1]).mean())
json.dump(out, open('notes/r13-limit.json','w'), indent=1)
print('thresholds', out['threshold'])
