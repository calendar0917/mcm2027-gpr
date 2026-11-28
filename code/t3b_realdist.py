"""Control for the fingerprint test: a REAL wall at a known standoff (attachment 2).
If a known-real plane echo also gives beta << 0, then beta is a systematic of the
estimator and carries no information about ripples."""
import sys, os, json
sys.path.insert(0,'code')
import numpy as np
import att3_pipe as ap, geo_att3 as G
from gload import load_group, groups
import t3_fingerprint as T

ys=np.arange(0.25,1.65,0.005)
out={}
G2=[g for g,_ in groups('附件2-测距数据/墙体数据')]
print('groups:', G2[:6], '...n=', len(G2), flush=True)
for g in G2:
    d=float(g.split('-')[-1].replace('cm',''))/100
    X,_=load_group('附件2-测距数据/墙体数据', g)
    z=ap.profiles(X)
    Z=z[None]
    P=T.chan_prof(Z, ys)
    lo, hi = d-0.06, d+0.06
    yi=np.array([T.peak_y(ys,P[k],lo,hi)[0] for k in range(len(T.KEEP))])
    amp=np.array([T.peak_y(ys,P[k],lo,hi)[1] for k in range(len(T.KEEP))])
    r=T.fit_beta(yi, amp)
    out[g]=dict(true=d, **r, err_cm=round(float(np.median(yi)-d)*100,1))
    print('%-16s true %.2f  median %.3f  err %+5.1f cm  spread %.2f  beta %+.3f (ripple %+.3f)'%(
        g,d,np.median(yi),r['c0_cm']-d*100, r['spread_cm'], r['beta'], r['pred_ripple_beta']), flush=True)
json.dump(out, open('notes/t3-realdist.json','w'), indent=1)
bs=[v['beta'] for v in out.values()]
print('beta: mean %.3f  std %.3f  n=%d'%(np.mean(bs),np.std(bs),len(bs)))
