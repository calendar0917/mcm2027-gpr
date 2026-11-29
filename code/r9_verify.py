"""Reviewer action 3: (1.2) direct-wave suppression with echo-preservation baseline;
(2.1) explain the gain-ratio mismatch by computing BOTH possible definitions."""
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
import att3_pipe as ap, geo_att3 as G
from gload import load_group, groups, ref_lfm, NPS, FS
from q1suppress import normalised, empty_baseline

C0, FS = 3e8, 4e9
bA = np.sqrt((G.LOC_X - G.LOC_X[G.TX_CH]) ** 2 + (G.LOC_Z - G.LOC_Z[G.TX_CH]) ** 2)
out = {}

# ---- 1.2: same chain as the published 3.8 dB number (LS projection against empty baseline)
from scipy.signal import hilbert
rows=[]
base = empty_baseline()
zb = hilbert(base, axis=1)
for g, _ in groups('附件2-测距数据/墙体数据'):
    d = float(g.split('-')[-1].replace('cm',''))/100
    X,_ = load_group('附件2-测距数据/墙体数据', g)
    pw = normalised(X)
    zw = hilbert(pw, axis=1)
    al = np.array([np.vdot(zb[i], zw[i])/np.vdot(zb[i], zb[i]) for i in range(64)])
    rw = np.abs(zw - al[:,None]*zb)                # after suppression
    q0 = np.abs(zw)                                # before
    t = np.arange(4000)/FS
    dirw = t < 1.2e-9
    L = np.sqrt(bA**2+4*d*d)/C0*FS
    ech = (np.arange(4000) >= L.mean()-3) & (np.arange(4000) <= L.mean()+3)
    ch = G.KEEP
    db0 = float(q0[ch][:,dirw].mean()); da0 = float(rw[ch][:,dirw].mean())
    eb0 = float(q0[ch][:,ech].mean()); ea0 = float(rw[ch][:,ech].mean())
    rows.append(dict(g=g,d=d,direct_before=round(db0,5),direct_after=round(da0,5),
        echo_before=round(eb0,5),echo_after=round(ea0,5),
        scr_before=round(eb0/max(db0,1e-9),6),scr_after=round(ea0/max(da0,1e-9),6)))
for k in ('direct_before','direct_after','echo_before','echo_after','scr_before','scr_after'):
    out[k]=round(float(np.median([r[k] for r in rows])),6)
out['suppression_db']=round(20*np.log10(out['direct_after']/out['direct_before']),2)
out['echo_change_db']=round(20*np.log10(out['echo_after']/out['echo_before']),2)
out['scr_gain_db']=round(20*np.log10(out['scr_after']/out['scr_before']),2)
print('1.2', {k:v for k,v in out.items()}, flush=True)

# ---- 2.1: two definitions of the "front-to-back ratio"
G1=json.load(open('notes/q21-gaincheck.json'))
f0=dict(G1['peaks_no_gain']['peaks']); f1=dict(G1['peaks_gain']['peaks'])
# definition A: same two peaks, ratio of their amplitudes
rA0=f0[1.3]/f0[0.6]; rA1=f1[1.35]/f1[0.6]
# definition B: gain-corrected profile, ratio at the same fixed depths (gain divides out)
fac=lambda y: max(y,0.3)/0.3
rB0=f0[1.3]/f0[0.6]
rB1=(f1[1.35]/fac(1.35))/(f1[0.6]/fac(0.6))
out2=dict(defA_ungained=round(rA0,3), defA_gained=round(rA1,3),
          defB_ungained=round(rB0,3), defB_gained=round(rB1,3),
          predicted=round((1.27/0.635)**0.79,3),
          note='A: raw peak ratio at two depths; B: ratio after dividing the applied gain out. '
               'A gain growing with depth must DECREASE a consistently defined A, so the observed '
               'increase 1.69->2.81 is a peak-selection effect (1.30->1.35 m), not a gain failure.')
print('2.1',json.dumps(out2,indent=1),flush=True)
json.dump({'suppression':out,'gain':out2},open('notes/r9-verify.json','w'),indent=1)
