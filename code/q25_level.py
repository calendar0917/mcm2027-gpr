"""How strong is a REAL wall echo (known distance) after compression+normalisation?
Gives the injection amplitude we must use, and checks the estimator on 3 groups."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
import att3_pipe as ap, geo_att3 as G, envmig as E
from gload import load_group
from q1suppress import normalised, empty_baseline

base = empty_baseline()
ys = np.arange(0.20, 1.60, 0.005)
dx = G.LOC_X - G.LOC_X[27]; dz = G.LOC_Z - G.LOC_Z[27]
keep = G.KEEP
for g in ['data1-42cm','data4-62cm','data9-91cm','data6-121cm']:
    d = float(g.split('-')[-1].replace('cm',''))/100
    X, _ = load_group('附件2-测距数据/墙体数据', g)
    z = normalised(X)              # /direct peak, unit direct
    dz_ = z - base
    # plane migration (incoherent, all 63 ch)
    r = np.zeros(len(ys))
    for k,y in enumerate(ys):
        tau = np.sqrt(dx**2+dz**2+(2*y)**2)/G.C0
        idx = tau*4e9; i0=np.floor(idx).astype(int)%4000; fr=idx-np.floor(idx)
        v = dz_[np.arange(64), i0]*(1-fr)+dz_[np.arange(64),(i0+1)%4000]*fr
        r[k] = np.abs(v[keep]).sum()
    j = int(np.argmax(r))
    peak_lag = 2*ys[j]/3e8*4e9
    print(g,'true %.2f'%d,'est %.3f'%ys[j],'err_cm %.1f'%((ys[j]-d)*100),
          'rel amp %.3f'%(r[j]/r.max()), 'floor %.3f'%(np.median(r)/r.max()),
          'lag samples %.1f'%peak_lag, 'width_m %.2f'%E.width_at(ys, r, ys[j]))
    # depth of the peak in samples and the raw envelope level there
